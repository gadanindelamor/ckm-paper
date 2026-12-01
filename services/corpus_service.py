"""
corpus_service.py — CorpusService  v2

Stateful. Acumula prompts, construye W desde co-activaciones.
Transición automática acumulación → evaluación al cruzar `min_texts`.

**El autor, al lado de cada texto (14 nov 2026, `TASK_w_author_v1`).** El corpus
guarda `authors` paralelo a `texts`, tal como lo declara quien ingesta, o
`AUTHOR_UNKNOWN` si no lo declara. **W no cambia por esto**: el autor no entra a
`_clave_de_las_circunstancias()`, así que no entra al cálculo. Lo único que se mide con él es
el presente vertical por autor, en el panel de Monitor, y **no regula nada**.

**Cuándo se reconstruye W, los tres regímenes.** El docstring decía sólo
"transición automática" y no decía lo que pasa **después** de la primera W; se
completa acá (regla del 10 oct: el docstring se actualiza con el código).

  1. `rebuild_suspendido=False` (**default**): `ingest` reconstruye W en **cada
     ingesta** una vez cruzado `min_texts`. delamor: *"la ingesta no debe
     implicar rebuilds continuos"* — este régimen es el que esa frase descarta,
     y queda como el de los tests y drivers que ya lo usaban.
  2. `rebuild_suspendido=True` (**el canal vivo**): W se construye **una vez** y
     la ingesta no la reconstruye más. **Desde el 27 oct el canal tampoco deja
     que la ingesta construya la primera** (le pasa `allow_first_W=False`): el
     origen lo instala `build_first_W()`, que llama el canal cuando se cumple su
     condición propia. Ver el punto 4.
  3. **Por decisión**: `rebuild_por_decision(causa)`, con la `causa`
     **obligatoria y sin default** — un rebuild sin causa declarada no es una
     decisión. **`rebuild_suspendido` no lo bloquea**: ese flag impide el
     rebuild automático por ingesta, no el salto decidido. La causa queda en el
     `causal_event` de `w_version`, y con el corpus en acumulación **no
     reconstruye y lo dice** (`rebuild: False`, `motivo_no_rebuild`).
  4. **El origen**: `build_first_W()` (27 oct 2026, D1 de
     `TASK_calibrate_en_el_build_v2`). **El nacimiento de W no es una decisión
     del régimen**: tiene su propia condición —no hay W y `no_rebuild_reason`
     devuelve `None`— y **no es un criterio de la jerarquía**. Instala con
     `_rebuild()`, así que el `causal_event` sigue siendo `"rebuild"` y no
     `rebuild_por_decision:*`. Quién lo llama y cuándo es del canal, no de acá.

Quién decide el salto no vive acá: lo decide `CKMMonitor` con la jerarquía
estructural > volumen > tiempo (`TASK_should_rebuild_conectado_v1`). `_rebuild`
acepta `causa=None` para que el rebuild por ingesta **no cambie de marca**.

**Nota sobre la traza:** `w_version.register` **deduplica por sha** ("si W es
idéntica, no crea marca duplicada"), así que un rebuild por decisión que no
mueve W **no deja versión**. Esa decisión queda en el `rebuild_decisions.jsonl`
de `CKMMonitor`, no acá.

v2: W mixta — pesos negativos por marcadores de oposición (elicitación sin sesgo).
  - Si un texto contiene un marcador de oposición → co-ocurrencias contribuyen
    negativamente: w_ij -= freq / norm.
  - Si no → contribuyen positivamente: w_ij += freq / norm.
  - W resultante ∈ [−1, +1]. Tensión estructural real.
  - Los marcadores son la señal — no se asume oposición; el texto la declara.
"""

from __future__ import annotations
import hashlib
import json
import re
import unicodedata
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
from node_extractor import (NodeExtractorService, DECLARACION_REF, MIN_DF,
                            hash_fuente, hash_lista)
from w_version import WVersionManager


# ---------------------------------------------------------------------------
# Marcadores de oposición — elicitación sin sesgo
# El texto declara la oposición; el diseñador no la asume.
# Cobertura: ES + EN, debate real, registro formal e informal.
# ---------------------------------------------------------------------------
_OPPOSITION_MARKERS: set[str] = {
    # español
    "no estoy de acuerdo", "en desacuerdo", "discrepo", "discrepa",
    "incorrecto", "es falso", "eso es falso", "es mentira",
    "al contrario", "por el contrario", "sin embargo", "pero",
    "aunque", "a pesar de", "no obstante", "contradice", "niega",
    "refuta", "rechaza", "se opone", "opuesto a", "contrario a",
    # english
    "i disagree", "disagree", "that's wrong", "that is wrong",
    "incorrect", "false", "not true", "on the contrary",
    "however", "but", "although", "despite", "contradicts",
    "refutes", "opposes", "opposite", "against", "unlike",
    "wrong", "misleading", "no evidence", "debunked",
}


# **Palabra completa, no subcadena** (declaración v2, 18 oct 2026,
# `TASK_iap_serie2_caso0_v1`). Hasta la v1 el operador 7 buscaba **subcadena**:
# `but` adentro de `distribution` marcaba oposición, y el review v28 (M4) lo
# señaló como la parte débil del signo. Ahora cada marcador tiene que estar
# rodeado de algo que no sea carácter de palabra.
#
# **Y el texto se normaliza a NFC antes de buscar**, igual que en el operador 1.
# Con los 44 marcadores ASCII de hoy el NFC no cambia ningún resultado; lo que
# cambia es que deja de haber **dos normalizaciones distintas** en la misma
# extracción, que era la incoherencia declarada en la v1.
#
# Los marcadores de varias palabras entran igual: el borde se exige en los dos
# extremos del marcador entero, no palabra por palabra.
_OPPOSITION_RE = re.compile(
    "|".join(
        f"(?<!\\w){re.escape(m)}(?!\\w)"
        for m in sorted(_OPPOSITION_MARKERS, key=len, reverse=True)
    )
)


# El autor de un texto cuando quien lo ingesta no lo declara. **No es un autor
# por defecto: es "no se sabe".** La ausencia de una marca no es la marca de
# alguien (`docs/opus/WORKFLOW_TRUST_v1.md` §5.1, 13 nov 2026). Es la misma
# regla que ya gobierna `declaracion_sha: null` en el estado persistido (`I2`):
# un hueco no se rellena con lo que parece probable.
AUTHOR_UNKNOWN = "UNKNOWN"


class CorpusService:

    def __init__(
        self,
        storage_path : str  = "corpus_state.json",
        min_texts    : int  = 3,    # umbral para pasar a modo evaluación
        top_k        : int  = 20,
        ngram_max    : int  = 2,
        min_df       : int  = MIN_DF,
        monitor_jsonl_path: Optional[str] = None,
        force_w_pos  : bool = False,
        rebuild_suspendido: bool = False,
    ):
        self.storage_path = Path(storage_path)
        self.min_texts    = min_texts
        self._extractor   = NodeExtractorService(
            top_k=top_k, ngram_max=ngram_max, min_df=min_df
        )
        self._monitor_jsonl_path = monitor_jsonl_path
        # FLAG DE DESARROLLO — no usar en operacion normal.
        # force_w_pos=True saltea el ruteo por marcadores de oposicion en
        # _rebuild(): todos los pares van a pos_counts, con lo cual
        # W = (pos + neg)/max en vez de (pos - neg)/max. Es el contrafactico
        # exacto "mismo corpus, sin codificar su tension": el corpus conserva
        # los marcadores, el servicio no los traduce a pesos negativos.
        # No es un estado alcanzable por el ciclo natural de servicios — solo
        # sirve para verificar comportamiento del instrumento.
        # La W resultante queda MARCADA en la traza (causal_event y
        # forced_w_pos en el estado persistido) para que no sea
        # indistinguible de una W natural.
        self._force_w_pos = force_w_pos
        # Rebuild suspendido (delamor, sep 2026 — también en vivo): W se
        # construye UNA vez, cuando el dato distingue (primer build con
        # nodos), y después los textos se acumulan sin reconstruir. Con la
        # regla de desempate ese primer build es el bootstrap: sin
        # precedente, empatados afuera. REG_seleccion_nodos_desempate_v1.
        self._rebuild_suspendido = rebuild_suspendido

        # estado
        self._texts     : List[str]            = []
        # El autor de cada texto, **paralelo a `_texts` y del mismo largo**
        # (TASK_w_author_v1, 14 nov 2026). No entra a W: es traza al lado.
        self._authors   : List[str]            = []
        self._nodes     : List[str]            = []
        self._W         : Optional[np.ndarray] = None
        self._w_versions: WVersionManager      = WVersionManager()
        # Las declaraciones de extraccion vistas, indexadas por su sha. Cada
        # marca de w_version apunta aca. Una sola copia por declaracion.
        self._declaraciones: Dict[str, Dict]   = {}
        # ── no repetir lo ya obtenido (texto 24, punto 4a) ──────────────────
        # `(clave de las circunstancias, resultado)` del último `_compute`.
        # `None` = todavía no se calculó nada. El resultado puede ser `None`:
        # "estas circunstancias no dan nodos" también es algo obtenido.
        #
        # **No se persiste**: el cálculo es determinista y barato de volver a
        # hacer una vez; lo que esto evita es hacerlo **dos veces seguidas**
        # con las mismas circunstancias, que es lo que pasaba entre
        # `candidate_W()` y `_rebuild()`. Un estado recargado recalcula una vez
        # y queda igual.
        self._compute_cache: Optional[tuple] = None
        # Cuántas veces se calculó y cuántas se reusó. Es la cuenta que hace
        # verificable que el reuso ocurre, y la que el panel puede mostrar.
        self._compute_calculos = 0
        self._compute_reusos   = 0

        if self.storage_path.exists() and self.storage_path.stat().st_size > 0:
            self._load()

    # ------------------------------------------------------------------
    # API pública
    # ------------------------------------------------------------------

    def ingest(self, texts: List[str], landscape_signal: Optional[list] = None,
               allow_first_W: bool = True,
               authors: Optional[List[str]] = None) -> dict:
        """
        Agrega textos al corpus. Reconstruye W si hay suficientes datos.
        Devuelve estado actual.

        ### `authors` — el autor al lado de cada texto (14 nov 2026)

        `TASK_w_author_v1`. Quien ingesta declara el autor de cada texto, **o no
        lo declara**:

        - `authors=None` → cada texto de este lote queda con `AUTHOR_UNKNOWN`.
          **Ningún autor por defecto, nunca.** Un texto sin autor declarado es
          "no se sabe", no "de quien venía ingestando";
        - `authors` tiene que tener **el mismo largo** que `texts`, o se levanta
          `ValueError` y **no se ingesta nada**. Las dos listas se leen por
          posición (el presente vertical por autor zipea `orbita_por_texto` con
          `get_authors()`), así que un desalineado no fallaría: mentiría;
        - **W no cambia por esto.** Lo que entra al cálculo es lo que declara
          `_clave_de_las_circunstancias()` —los textos, la declaración de extracción, la
          selección anterior y el ruteo— y el autor no está ahí. El autor es
          traza al lado, no un peso.

        `allow_first_W=False` **acumula y no construye la primera W**,
        aunque haya textos de sobra. Existe porque la condición del primer W
        de la Serie 2 no es sólo de cantidad: son **≥ 30 mensajes de ≥ 2
        devices**, y cuántos devices hay es algo que CorpusService no sabe ni
        tiene por qué saber — lo sabe el canal, que es quien pasa esto
        (`CKMMonitor`). Una vez que W existe, el parámetro **no la borra ni la
        congela**: sólo decide si *nace*.
        """
        if authors is not None and len(authors) != len(texts):
            raise ValueError(
                f"authors y texts tienen que ser paralelos: "
                f"{len(authors)} autores para {len(texts)} textos. "
                f"No se ingestó nada."
            )
        self._texts.extend(texts)
        self._authors.extend(
            list(authors) if authors is not None
            else [AUTHOR_UNKNOWN] * len(texts)
        )
        if landscape_signal is not None:
            self._last_landscape_signal = landscape_signal
        if len(self._texts) >= self.min_texts:
            if self._W is None and not allow_first_W:
                pass          # acumula; la primera W todavía no tiene permiso
            elif not (self._rebuild_suspendido and self._W is not None):
                self._rebuild()
        self.save()
        return self.status()

    @property
    def mode(self) -> str:
        return "evaluation" if self._W is not None else "accumulation"

    def get_W(self) -> Optional[np.ndarray]:
        return self._W.copy() if self._W is not None else None

    @property
    def coco(self):
        """
        **DEPRECADA (CP4, 8 oct 2026).** CorpusService **ya no crea** COCO, y
        por eso devuelve `None` en un servicio recién construido. Pero no
        devuelve `None` siempre: devuelve **lo que haya en `_coco`**
        (`getattr(self, '_coco', None)`), y los dos tests Armstrong de abajo
        lo asignan a mano — que es justamente por lo que esta property no se
        borró.

        *Corregido el 7 nov 2026 (texto 28): la primera línea decía "devuelve
        None" sin más, y se contradecía con la última de este mismo docstring.
        **Medido**: recién construido da `None`; tras asignar `_coco` devuelve
        ese objeto. Y verificado que los dos tests lo asignan
        (`test_armstrong_via_corpus_v3.py:37`,
        `test_armstrong_n_runs_sweep.py:67`).*

        COCO es de Monitor, que lo hace nacer y renacer con el ciclo vigente
        de la Config. Quien lo necesite, lo pide a `MonitorService.thermostat`.

        No se borra todavía porque la traza Armstrong
        (`iap_chatroom/tests/test_armstrong_via_corpus_v3.py`,
        `test_armstrong_n_runs_sweep.py`) la usa, y esos tests son traza
        registrada y no se modifican. Siguen pudiendo asignar `_coco` a mano,
        que es lo que ya hacen; lo que ya no pasa es que el rebuild lo cree.
        """
        return getattr(self, '_coco', None)

    def w_sha(self) -> Optional[str]:
        """sha256 de W en el momento actual. Para Firma_CKM."""
        return self._w_versions.current_sha()

    def w_changed_since(self, sha: str) -> bool:
        """True si W cambió desde la versión sha. Señal de invalidación beta_c_corpus."""
        return self._w_versions.changed_since(sha)

    def w_change_since(self, sha: str, nodes: List[str]) -> dict:
        """
        Cómo cambió W desde la versión con la que opera quien consulta.

        Quien consulta pasa su sha y los nodos con los que opera: los nodos
        por versión no se persisten. Notifica, no invalida — qué hacer con
        Δ_r, A0 o la config es D2. Ver
        docs/tasks/TASK_rebuild_consulta_w_version_v1.md.

        nodes_changed cubre conjunto u orden: con N fijo en top_k, cada
        rebuild puede re-extraer otros nodos en las mismas posiciones.
        """
        nodes_new = self.get_nodes()
        return {
            "changed"         : self.w_changed_since(sha),
            "w_version_id_old": sha,
            "w_version_id_new": self.w_sha(),
            "N_old"           : len(nodes),
            "N_new"           : len(nodes_new),
            "nodes_changed"   : list(nodes) != nodes_new,
        }

    @property
    def extractor(self) -> NodeExtractorService:
        """
        **El extractor de este corpus**, el que construyó W.

        Existe para que `MonitorService` evalúe σ **con el mismo objeto**, y
        no con uno propio armado con los defaults (CP1 (c) de la Serie 2:
        *"un solo extractor en el camino vivo"*). Hasta el 18 oct los dos
        coincidían **por default**: si alguien cambiaba `top_k`, `min_df`, el
        perfil o los n-gramas al construir el corpus, W salía de una
        tokenización y σ de otra, sin que nada lo dijera.

        Es lectura: el extractor no se reemplaza desde afuera.
        """
        return self._extractor

    def get_nodes(self) -> List[str]:
        return list(self._nodes)

    def should_rebuild(self, d_ckm_history: List[float], n: int = 3) -> bool:
        """
        Retorna True si el gradiente de D_ckm es positivo sostenido por n pasos.
        Señal estructural de rebuild — complementa el criterio de volumen.
        """
        if len(d_ckm_history) < n + 1:
            return False
        recent = d_ckm_history[-(n + 1):]
        gradients = [recent[i + 1] - recent[i] for i in range(n)]
        return all(g > 0 for g in gradients)

    def status(self) -> dict:
        W = self._W
        neg_frac = None
        if W is not None:
            total   = W.size - W.shape[0]
            n_neg   = int(np.sum(W < 0))
            n_pos   = int(np.sum(W > 0))
            neg_frac = round(n_neg / total, 3) if total > 0 else 0.0
        return {
            "mode"       : self.mode,
            "n_texts"    : len(self._texts),
            "n_nodes"    : len(self._nodes),
            "min_texts"  : self.min_texts,
            "W_shape"    : list(W.shape) if W is not None else None,
            "W_sparsity" : self._sparsity() if W is not None else None,
            "W_neg_frac" : neg_frac,
            "w_sha"      : self._w_versions.current_sha(),   # Firma_CKM
            "rebuild_suspendido": self._rebuild_suspendido,
        }

    # ------------------------------------------------------------------
    # La declaración
    # ------------------------------------------------------------------

    def extraction_counters(self) -> Dict:
        """
        Cuántas extracciones calculó y cuántas reusó **esta instancia**.

        `{"extraction_computed": int, "extraction_reused": int}`, los dos
        acumulados desde que se construyó el servicio. Son los contadores que
        hacen verificable que el cache de `_compute()` funciona: sin ellos,
        "no repite la extracción" sólo se puede afirmar leyendo el código.

        **Existe porque hasta el 7 nov 2026 no salían del proceso** (texto 27,
        punto 3). Vivían como atributos y los leía sólo
        `tests/test_no_repetir_la_extraccion.py`; cuando el vivo del intento 6
        quiso reportar cuántas extracciones había hecho cada rebuild, el
        server ya estaba apagado y la respuesta se perdió con él
        (`registers/REG_iap_serie2_caso0_intento6_v1.md` §8). Ahora
        `CKMMonitor._registrar_decision` los escribe en cada línea de
        `rebuild_decisions.jsonl`.

        **Se cuentan por instancia, no por corrida.** Un estado recargado
        construye un `CorpusService` nuevo y los dos arrancan en 0: un server
        reiniciado a mitad de un vivo deja una línea con valores más chicos
        que la anterior. Lo que se lee en la traza es la cuenta de ese
        proceso, y el salto hacia abajo es la marca de que hubo otro.

        Los nombres en inglés son los del archivo; los atributos de Python
        (`_compute_calculos`, `_compute_reusos`) se quedan como están, que es
        lo que los tests y el resto del código nombran.
        """
        return {"extraction_computed": self._compute_calculos,
                "extraction_reused": self._compute_reusos}

    def declaracion_extraccion(self) -> Dict:
        """
        **Los 8 operadores, como dato.** La del extractor (1–6) más el signo
        (7) y W (8), que son de acá.

        Canónica: `docs/defs/DECLARACION_extraccion_W_v2.md`. Hay un test que
        verifica que el código y el documento digan lo mismo; si no coinciden
        **se corrige el documento**, no el extractor (regla de delamor, 14 oct).

        Viaja atada al `sha256` de W: cada marca de `w_version` guarda el
        `declaracion_sha` de la declaración bajo la que se produjo **esa** W.
        Los dicts viven una sola vez, en `self._declaraciones`.
        """
        d = self._extractor.declaracion()
        d["productor"] = {
            "nombre"    : "CKM NodeExtractorService + CorpusService",
            "sha_fuente": {
                "node_extractor.py": d["productor"]["sha_fuente"],
                "corpus_service.py": hash_fuente(Path(__file__)),
            },
        }
        d["operadores"]["7_signo"] = {
            "que_hace": (
                "s(u) = -1 si u, normalizado a NFC y pasado a minusculas, contiene "
                "algun marcador de oposicion como PALABRA COMPLETA sobre el texto "
                "entero, +1 si no"
            ),
            "parametros": {
                "n_marcadores": len(_OPPOSITION_MARKERS),
                "hash"        : hash_lista(_OPPOSITION_MARKERS),
                "origen"      : ("ES + EN, debate real, registro formal e informal; "
                                 "embebidos en corpus_service.py"),
                "force_w_pos" : self._force_w_pos,
            },
            # La condicion (b) del CP0, DECLARADA por decision de delamor
            # (14 oct): no se toca el codigo, se escribe lo que hace.
            "condicion_declarada": (
                "v2 (18 oct 2026): palabra completa -- el marcador tiene que estar "
                "rodeado de algo que no sea caracter de palabra -- y el texto SI se "
                "normaliza a NFC, igual que en el operador 1. El NFC hoy no cambia "
                "ningun resultado (los 44 marcadores son ASCII); la palabra completa "
                "si. El signo sigue siendo del texto entero. force_w_pos lo anula."
            ),
            "referencia": "review v28 M4: este operador no tiene resultado nulo",
        }
        d["operadores"]["8_W"] = {
            "que_hace": ("W_ij = suma_u s(u)*chi_i(u)*chi_j(u) / max|.|, W_ii = 0; "
                         "cada par cuenta 1 POR UNIDAD, no por repeticion"),
            "parametros": {
                "conteo_por_unidad": 1,
                "normalizacion"    : "max|pos - neg|, o sin dividir si es 0",
                "diagonal"         : 0.0,
                "rango"            : [-1.0, 1.0],
            },
            "referencia": "Salton, Wong & Yang 1975",
        }
        return d

    @staticmethod
    def _sha_declaracion(d: Dict) -> str:
        """sha256 de la declaración, con las claves ordenadas: mismo contenido,
        mismo sha, para que dos W bajo la misma declaración la compartan."""
        crudo = json.dumps(d, sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(crudo.encode("utf-8")).hexdigest()

    # ------------------------------------------------------------------
    # Construcción de W  (v2 — mixta)
    # ------------------------------------------------------------------

    @staticmethod
    def _has_opposition(text: str) -> bool:
        """
        True si el texto contiene al menos un marcador de oposición, **como
        palabra completa** y sobre el texto **normalizado a NFC** (v2).

        Las dos cosas cambiaron el 18 oct y las dos vienen de la revisión de
        criterios del 15 oct (punto 4): la subcadena y la falta de NFC eran
        casuales, no declaradas por una razón. `but` adentro de `distribution`
        ya **no** marca oposición; `pero` adentro de `esperó`, tampoco.

        Lo que **no** cambia: la lista, el `lower()`, y que el signo es del
        **texto entero** — un marcador tiñe todos los pares de esa unidad.
        """
        t = unicodedata.normalize("NFC", text).lower()
        return _OPPOSITION_RE.search(t) is not None

    def get_texts(self) -> tuple:
        """
        Los textos del corpus, **de sólo lectura** (texto 24, punto 5a).

        Devuelve una **tupla**: inmutable, así que quien la recibe no puede
        agregar, quitar ni reordenar nada. Los `str` también son inmutables, de
        modo que la copia es profunda sin copiar caracteres.

        **El corpus sigue siendo el único escritor.** Esto existe porque el
        presente vertical necesita leer los textos —el σ de cada uno sale del
        extractor con los nodos de la W vigente— y hasta hoy el único camino
        era `self._texts`, que es privado y mutable: quien lo tomara podría
        modificar el corpus sin pasar por `ingest`.
        """
        return tuple(self._texts)

    def get_authors(self) -> tuple:
        """
        El autor de cada texto, **en el mismo orden que `get_texts()`** y del
        mismo largo (`TASK_w_author_v1`, 14 nov 2026).

        Tupla por la misma razón que `get_texts()`: de sólo lectura, para que el
        corpus siga siendo el único escritor.

        Un texto cuyo autor nadie declaró vale `AUTHOR_UNKNOWN`. **Eso no es un
        autor:** es "no se sabe", y no se rellena con nada.
        """
        return tuple(self._authors)

    def _accumulate_safe(self, texts: List[str], seleccion_anterior=None) -> Dict:
        """
        Wrapper de self._extractor.accumulate() que absorbe el ValueError de
        TfidfVectorizer cuando un texto (o el batch) no aporta vocabulario
        tras stopwords + token_pattern — p.ej. mensajes muy cortos como
        "ok", "[quiet]" o textos de una sola stopword. Sin este guard, un
        solo mensaje degenerado tumba _rebuild() y deja self._texts
        envenenado (el texto ya fue extend()-ido antes de rebuild), lo que
        rompe todo ingest() futuro hasta reiniciar el proceso.
        """
        try:
            return self._extractor.accumulate(texts, seleccion_anterior=seleccion_anterior)
        except ValueError:
            return {"nodes": [], "pairs": {}, "node_freq": {}}

    def no_rebuild_reason(self, allow_first_W: bool = True) -> Optional[str]:
        """
        Por qué un rebuild por decisión **no** ocurriría ahora, o `None` si
        ocurriría.

        Es la misma condición que aplica `rebuild_por_decision`, escrita una
        sola vez: desde el 19 oct el canal la necesita **antes** del salto,
        para saber si hay una W candidata que calibrar. Dos lugares con la
        misma regla escrita a mano se separan el día que uno cambie.
        """
        if len(self._texts) < self.min_texts:
            return "corpus_en_acumulacion"
        if self._W is None and not allow_first_W:
            return "primer_W_no_habilitado"
        return None

    def build_first_W(self, allow_first_W: bool = True) -> bool:
        """
        **Instala la PRIMERA W.** `True` si la construyó; `False` si no había
        nada que construir. (D1 de `TASK_calibrate_en_el_build_v2`, 27 oct 2026.)

        **"Nada que construir" son dos cosas distintas, y `no_rebuild_reason`
        sólo ve una** (precisado el 7 nov 2026, texto 28):

        1. **la condición no se cumple** — corpus en acumulación, o primera W
           no habilitada. Eso sí lo dice `no_rebuild_reason()`, con su causa;
        2. **la extracción no da nodos** (`_compute()` devuelve `None`), que
           puede pasar con la condición **cumplida**: textos cortos o pocos,
           con `min_df` y `top_k` filtrando todo.

        Así que `no_rebuild_reason() is None` **no implica** que
        `build_first_W()` vaya a devolver `True`. **Medido**: con cuatro
        textos cortos y `min_texts = 4`, la razón es `None` y `build_first_W`
        devuelve `False` porque `_compute` no da nodos; con cuatro textos más
        ricos, `_compute` da 6 nodos y devuelve `True` instalando W.

        **Por qué existe, y por qué no es `rebuild_por_decision`.** El
        nacimiento de W **no es una decisión del régimen**: `should_rebuild` y
        `rebuild_por_decision` son del flujo en régimen, y el origen ocurre una
        vez, antes de que haya algo contra qué medir un gradiente o un ciclo.
        Hasta el 27 oct lo construía `ingest`, y por eso **no pasaba por el
        punto de calibración**, que vivía en el bloque de la decisión: el cambio
        de sha ponía en cero los tres contadores en la misma vuelta, así que
        ningún criterio podía votar en el mensaje en que W nacía (candado doble,
        medido por Code en el V1 del texto 08).

        **Instala con `_rebuild()`**, no con `rebuild_por_decision`, así que el
        `causal_event` de `w_version` sigue siendo `"rebuild"`. **Divergencia
        declarada, sin corregir** (decisión de Opus, 27 oct): `w_version` marca
        el origen igual que un rebuild por ingesta; se revisa con el renombre
        general, no acá. Lo que sí distingue al origen es su línea en
        `rebuild_decisions.jsonl`, con causa `bootstrap`, que escribe el canal.

        **La condición es la misma que ya estaba escrita una sola vez**
        (`no_rebuild_reason`), así que acá no se repite a mano: con W ya
        construida devuelve `False` sin tocar nada —el origen ocurre una vez— y
        con el corpus en acumulación o sin el permiso de devices, también.

        **Puede devolver `False` habiendo pasado la condición:** si la
        extracción no da nodos, `_rebuild` vuelve sin instalar. Por eso lo que
        se devuelve es si W **existe** después, no si la condición se cumplió.
        """
        if self._W is not None:
            return False
        if self.no_rebuild_reason(allow_first_W) is not None:
            return False
        self._rebuild()
        self.save()
        return self._W is not None

    def rebuild_por_decision(self, causa: str,
                             allow_first_W: bool = True) -> dict:
        """
        Rebuild **por decisión**, no por ingesta. Devuelve `status()`.

        `causa` es **obligatoria y sin default** (misma forma que `n_agentes`
        esta mañana): un rebuild sin causa declarada no es una decisión, es un
        rebuild sin nombre. Queda en `causal_event` de `w_version`.

        **`rebuild_suspendido` no lo bloquea** (TASK, punto 1): ese flag impide
        el rebuild **automático por ingesta**, que es lo que delamor descartó
        —*"la ingesta no debe implicar rebuilds continuos"*—. El rebuild por
        decisión es lo contrario de eso: es el salto entre mesetas.

        Con el corpus en acumulación **no reconstruye y lo dice**: la primera W
        se construye al cruzar `min_texts`, como hoy. Devolver un status normal
        acá haría que un rebuild que no ocurrió se viera igual que uno que sí.

        `allow_first_W=False` **también frena acá**, y es el mismo permiso
        que en `ingest`. Sin esto la condición del primer W se podía saltear
        por la puerta de al lado: con 40 mensajes de **un solo** device el
        criterio de volumen disparaba, `rebuild_por_decision` sólo miraba la
        cantidad, y la primera W nacía igual. Lo encontró el test del CP1.
        """
        if not causa:
            raise ValueError(
                "rebuild_por_decision necesita una causa declarada: un rebuild "
                "sin causa no es una decisión"
            )
        motivo = self.no_rebuild_reason(allow_first_W)
        if motivo is not None:
            st = self.status()
            st["rebuild"] = False
            st["motivo_no_rebuild"] = motivo
            st["causa_pedida"] = causa
            return st
        self._rebuild(causa=causa)
        self.save()
        st = self.status()
        st["rebuild"] = True
        st["causa"] = causa
        return st

    def _clave_de_las_circunstancias(self) -> tuple:
        """
        Las circunstancias de las que depende `_compute`, **explícitas**
        (texto 24, punto 4a; delamor, 4 nov: *"no repetir lo ya obtenido en
        las mismas circunstancias"*).

        Son cuatro, y son todas las que entran al cálculo:

        - **los textos**, como tupla: `str` es inmutable, así que la igualdad
          por valor es exacta y no hace falta hashear nada;
        - **el sha de la declaración de extracción**, que resume los ocho
          operadores (perfil de idioma, `top_k`, `ngram_max`, `min_df`…): si
          alguno cambia, el sha cambia y esto deja de coincidir;
        - **la selección anterior** (`self._nodes`), que resuelve los empates
          del borde del `top_k` — dos corridas con la misma lista de textos y
          distinta selección anterior pueden dar nodos distintos
          (`TASK_desempate_seleccion_nodos_v1`);
        - **`force_w_pos`**, que cambia el ruteo por signo.

        Si alguna cambió, `_compute` recalcula. No hay nada más en el cálculo:
        lo que entra es `self._texts`, la declaración, `self._nodes` y el
        ruteo.
        """
        return (
            tuple(self._texts),
            self._sha_declaracion(self.declaracion_extraccion()),
            tuple(self._nodes or ()),
            bool(self._force_w_pos),
        )

    def _compute(self) -> Optional[Tuple[List[str], "np.ndarray", Dict]]:
        """
        **Calcula la W que el próximo rebuild instalaría, sin instalar nada.**

        **No repite lo ya obtenido en las mismas circunstancias** (texto 24,
        punto 4a). `candidate_W()` y `_rebuild()` llamaban acá uno detrás del
        otro —el canal calibra sobre la candidata y después instala— y la
        extracción entera se hacía **dos veces**, lo que este propio docstring
        venía declarando desde el 19 oct. Ahora el resultado se guarda con la
        **clave de sus circunstancias** (`_clave_de_las_circunstancias`) y la
        segunda llamada lo reusa.

        **El cálculo es determinista**: con las mismas circunstancias las dos
        llamadas daban el mismo resultado, y hay un test que compara la W y los
        nodos **bit a bit** con y sin reuso. Lo que se ahorra es hacerlo dos
        veces, no un resultado distinto.

        **Lo que se devuelve es una copia** de los nodos y de W: quien reciba
        esto puede instalarlo (`_rebuild` asigna `self._W`) y nadie tiene que
        quedar compartiendo el array con el cache. El `dict` de `accumulate` se
        comparte —sus consumidores sólo lo leen (`pairs_by_text`,
        `registro_borde`, `perfil`)— y queda declarado acá.

        Es la mitad pura de `_rebuild`: misma extracción, mismo ruteo por
        signo, misma normalización. No toca `self._nodes`, `self._W`, la
        declaración, el registro del borde ni `w_version`. `None` si la
        extracción no dio nodos.

        Existe desde el 19 oct porque **`calibrate` corre antes del rebuild**,
        sobre la W candidata (decisión de delamor: *"el punto es
        `should_rebuild`… antes del rebuild, digamos"*). Para calibrar la W que
        va a instalarse hay que poder tenerla **sin que esté viva**.

        Ruteo por texto:
          - sin marcador → pares suman a pos_counts
          - con marcador → pares suman a neg_counts
        W[i,j] = (pos[i,j] - neg[i,j]) / max(|pos - neg|)
        Rango resultante: [−1, +1].
        """
        clave = self._clave_de_las_circunstancias()
        if self._compute_cache is not None and self._compute_cache[0] == clave:
            guardado = self._compute_cache[1]
            self._compute_reusos += 1
            if guardado is None:
                return None
            nodes_g, W_g, result_g = guardado
            return list(nodes_g), W_g.copy(), result_g

        # la selección anterior resuelve los empates en el borde del top_k
        # (regla de la relajación: empate conserva). TASK_desempate_seleccion_nodos_v1.
        result = self._accumulate_safe(self._texts, seleccion_anterior=self._nodes or None)
        nodes  = result["nodes"]

        if not nodes:
            # "no dio nodos" también es un resultado de estas circunstancias:
            # se guarda, para no repetir una extracción que ya falló.
            self._compute_cache = (clave, None)
            return None

        N        = len(nodes)
        node_idx = {n: i for i, n in enumerate(nodes)}

        pos_counts = np.zeros((N, N))
        neg_counts = np.zeros((N, N))

        # pares por texto entre los NODOS GLOBALES, de la misma extracción
        # que eligió los nodos. Antes se re-extraía cada texto con
        # accumulate([texto]), que hace otro top_k dentro del texto y
        # perdía pares (46% en caso09 bootstrap 12; nodos aislados).
        # TASK_pares_por_texto_nodos_globales_v1.
        por_texto = result.get("pairs_by_text", [])
        for k, text in enumerate(self._texts):
            t_pairs     = por_texto[k] if k < len(por_texto) else {}
            is_opp      = False if self._force_w_pos else self._has_opposition(text)

            for (ni, nj), count in t_pairs.items():
                if ni in node_idx and nj in node_idx:
                    i, j = node_idx[ni], node_idx[nj]
                    if is_opp:
                        neg_counts[i, j] += count
                        neg_counts[j, i] += count
                    else:
                        pos_counts[i, j] += count
                        pos_counts[j, i] += count

        raw = pos_counts - neg_counts
        max_abs = np.abs(raw).max()

        if max_abs > 0:
            W = raw / max_abs
        else:
            W = raw   # todo ceros — corpus sin señal aún

        np.fill_diagonal(W, 0.0)
        self._compute_cache = (clave, (list(nodes), W.copy(), result))
        self._compute_calculos += 1
        return nodes, W, result

    def candidate_W(self) -> Optional["np.ndarray"]:
        """
        La W que el próximo rebuild instalaría. **Copia; la vigente no se
        toca.** `None` si la extracción no daría nodos.

        La usa el canal para calibrar **antes** del salto. Cuesta **una sola**
        extracción entre las dos llamadas: la de acá se calcula y la que hace
        después `_rebuild` **sale del cache** de `_compute`, porque las
        circunstancias no cambiaron entre una y otra
        (`_clave_de_las_circunstancias`). El cálculo es determinista, así que
        las dos dan la misma W.

        *Corregido el 7 nov 2026 (texto 28): acá decía "lo que se paga es
        hacerla **dos veces**", y lo decía bien **hasta el texto 24 (punto 4,
        4 nov)**, que es el que puso el cache para que no. **Medido** con los
        contadores de `extraction_counters()`: después de `candidate_W()`,
        `computed=1, reused=0`; después del rebuild, `computed=1, reused=1`.
        Una calculada, una reusada — y la W instalada es la candidata.*
        """
        calculada = self._compute()
        if calculada is None:
            return None
        return calculada[1].copy()

    def _rebuild(self, causa: Optional[str] = None) -> None:
        """
        Reconstruye nodos y W desde todos los textos acumulados y **las
        instala**.

        El cálculo vive en `_calcular`; acá pasa a ser lo vigente. `causa`
        llega sólo desde `rebuild_por_decision`. Sin ella el `causal_event` es
        el de siempre, así que el rebuild por ingesta no cambia de marca.
        """
        calculada = self._compute()
        if calculada is None:
            return
        nodes, W, result = calculada
        self._nodes = nodes
        self._W     = W
        # La declaracion y el registro del borde DESCRIBEN LA W QUE ESTÁ VIVA,
        # así que se escriben acá, con ella, y no apenas vuelve `accumulate`.
        #
        # Antes se asignaban arriba, antes del `return` por `nodes` vacío
        # (divergencia (a) del CP0, 14 oct). Una extracción que falla hace que
        # `_accumulate_safe` devuelva un dict **sin** `"perfil"`, así que la W
        # anterior quedaba viva y su declaración en `None`. El `None` de
        # `_load` dice "no se sabe bajo qué condición se extrajo" y es cierto;
        # aquél decía lo mismo y era falso. Es I2 al revés: no se completa de
        # más, se borra de menos. `tests/test_extraccion_fallida_no_borra.py`.
        #
        # CP1: la declaracion de los 8 operadores bajo la que se produjo esta
        # W. Se guarda UNA vez, indexada por su sha, y la marca de w_version
        # apunta a ella.
        declaracion = self.declaracion_extraccion()
        decl_sha    = self._sha_declaracion(declaracion)
        self._declaraciones[decl_sha] = declaracion
        self._declaracion_sha   = decl_sha
        self._registro_borde    = result.get("registro_borde", [])
        # El `causal_event`, con la causa de la decisión si hubo.
        #
        # El marcador `force_w_pos` **no se pierde** cuando hay causa: lo usan
        # dos tests como traza de que esa W fue forzada
        # (`test_wmixta_forzado_paso3`, `test_armstrong_wmixta_forced_wpos`), y
        # borrarlo al agregar la causa haría que una W forzada por decisión se
        # viera como una W normal.
        if causa:
            evento = f"rebuild_por_decision:{causa}"
            if self._force_w_pos:
                evento += "+debug_force_w_pos"
        else:
            evento = (
                "rebuild_debug_force_w_pos" if self._force_w_pos else "rebuild"
            )
        self._w_versions.register(W, len(self._texts), causal_event=evento,
                                  declaracion_sha=decl_sha)

        # CorpusService ya no crea COCO (CP4 de TASK_monitor_coco_ciclo_orbita_v2;
        # delamor: "Que deje en paz a COCO. COCO es con Monitor").
        # Construye W y la versiona; eso es todo. COCO vive dentro de Monitor,
        # que lo hace nacer y renacer con el ciclo vigente de la Config.
        #
        # Lo que esto arregla: antes quedaban dos COCO vivos —el de acá, con la
        # W nueva y que nunca observaba, y el que Monitor había recibido, con la
        # W congelada—. El CP1 lo midió rompiendo:
        # ValueError: shapes (31,31) (28,28) en coco.py:254.

    def _sparsity(self) -> float:
        if self._W is None:
            return 1.0
        total    = self._W.size - self._W.shape[0]   # excluye diagonal
        nonzero  = np.count_nonzero(self._W) - np.count_nonzero(np.diag(self._W))
        return round(1 - nonzero / total, 3) if total > 0 else 1.0

    # ------------------------------------------------------------------
    # Persistencia
    # ------------------------------------------------------------------

    def save(self) -> None:
        state = {
            "texts"           : self._texts,
            # El autor de cada texto, paralelo a `texts` (TASK_w_author_v1, 14
            # nov 2026). Un estado anterior a esta fecha no la tiene, y al
            # cargarlo se completa con AUTHOR_UNKNOWN: se escribe **lo que se
            # leyó**, que es "no se sabe", no un autor atribuido.
            "authors"         : self._authors,
            "nodes"           : self._nodes,
            "W"               : self._W.tolist() if self._W is not None else None,
            "w_version_history": self._w_versions.to_list(),
            "forced_w_pos"    : self._force_w_pos,
            # registro continuo del borde de la última selección de nodos
            "registro_borde"  : getattr(self, "_registro_borde", []),
            # CP1: las declaraciones de extraccion vistas, por sha. El perfil
            # de idioma (S0b) vive ADENTRO de cada una, no duplicado afuera.
            # Cada marca de `w_version_history` dice con cual se produjo su W;
            # `declaracion_sha: null` ahi quiere decir **no se sabe**, y NO se
            # rellena con la de hoy: poner la de hoy en una W de ayer
            # afirmaría una condición que nadie registró (I2).
            "declaraciones"    : getattr(self, "_declaraciones", {}),
            "declaracion_sha"  : getattr(self, "_declaracion_sha", None),
        }
        self.storage_path.write_text(json.dumps(state, ensure_ascii=False, indent=2))

    def _load(self) -> None:
        state       = json.loads(self.storage_path.read_text())
        self._texts = state.get("texts", [])
        # Los corpus guardados antes del 14 nov 2026 no tienen autores, y los
        # que tienen pueden haber quedado cortos si algo ingestó sin pasar por
        # acá. En los dos casos se completa con AUTHOR_UNKNOWN hasta el largo
        # de `texts`, y **no se reescribe el archivo por leerlo**: lo que se
        # guarda es lo que se leyó. Si sobran autores, se recortan: las dos
        # listas tienen que ser paralelas o el reparto por autor miente.
        autores = list(state.get("authors", []))
        if len(autores) < len(self._texts):
            autores += [AUTHOR_UNKNOWN] * (len(self._texts) - len(autores))
        self._authors = autores[:len(self._texts)]
        self._nodes = state.get("nodes", [])
        raw_W       = state.get("W")
        self._W     = np.array(raw_W) if raw_W is not None else None
        self._w_versions.from_list(state.get("w_version_history", []))
        self._registro_borde = state.get("registro_borde", [])
        # `None` / `{}` declarados: los estados anteriores al CP1 no los
        # tienen, y sus marcas quedan con `declaracion_sha: None` — no se sabe.
        self._declaraciones   = state.get("declaraciones", {})
        # El estado que vuelve del disco es otras circunstancias: el cache de
        # `_compute` no se arrastra. (La clave lo detectaría igual; esto lo
        # hace explícito en vez de depender de la comparación.)
        self._compute_cache = None
        self._declaracion_sha = state.get("declaracion_sha")


# ---------------------------------------------------------------------------
# Test mínimo
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import tempfile, os

    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
        tmp = f.name

    corpus = CorpusService(storage_path=tmp, min_texts=5, top_k=10)

    # batch con textos de debate — oposición explícita
    batch_1 = [
        "gun control reduces violence and saves lives",
        "the second amendment protects the right to bear arms",
        "background checks prevent criminals from buying weapons",
    ]
    batch_2 = [
        "assault weapons bans reduce mass shootings",
        "however, gun rights are constitutional rights not subject to restriction",   # marcador
        "mental health is the real cause of gun violence, not guns",                  # marcador implícito
        "i disagree — armed citizens deter crime and protect communities",            # marcador explícito
    ]

    print("=== INGEST batch 1 ===")
    print(corpus.ingest(batch_1))

    print("\n=== INGEST batch 2 ===")
    status = corpus.ingest(batch_2)
    print(status)

    if corpus.mode == "evaluation":
        W = corpus.get_W()
        print(f"\nNodos: {corpus.get_nodes()}")
        print(f"W shape: {W.shape}")
        print(f"W min: {W.min():.3f}  W max: {W.max():.3f}")
        print(f"Pesos negativos: {(W < 0).sum()}  positivos: {(W > 0).sum()}")
        print(f"W_neg_frac: {status['W_neg_frac']}")

        # muestra los pares más negativos (tensión estructural)
        nodes = corpus.get_nodes()
        pairs_neg = []
        for i in range(len(nodes)):
            for j in range(i+1, len(nodes)):
                if W[i, j] < 0:
                    pairs_neg.append((W[i, j], nodes[i], nodes[j]))
        pairs_neg.sort()
        print("\nTop pares negativos (tensión):")
        for w, a, b in pairs_neg[:5]:
            print(f"  {a} — {b}  : {w:.3f}")

    os.unlink(tmp)
