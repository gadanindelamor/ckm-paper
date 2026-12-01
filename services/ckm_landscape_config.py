"""
ckm_landscape_config.py — CKMlandscapeConfig (con ciclos) y Ciclo

Contrato vivo del instrumento (DEFS v11 §0 Modelo Conceptual). No es una
bolsa de constantes: lo que se puede medir de W se mide de W; lo que todavía
es decisión abierta se exige como parámetro, sin default.

Independiente de CKMConfig (process/initial_static_model/core.py): no hereda,
no toma sus valores.

**Criterio (TASK v2).** Cada campo se ubica según *qué lo hace cambiar*. Dos
campos con causas de cambio distintas no comparten objeto inmutable:

  medido     cambia si y solo si cambia w_version_id  → vive en el Ciclo
  declarado  cambia si alguien lo declara             → vive en la config
  identidad  se fija al crear la instancia            → vive en la config

La config no es una foto de una W: es la traza de los ciclos por los que pasó.
La inmutabilidad pasa del objeto a la traza (I1).

Dos identidades distintas:
  w_version_id — sha256(W) vía w_version.py. Identifica a W.
  config_id    — `uuid4().hex` por instancia. Identifica a la config.
                 **El timestamp no va adentro**: es otro atributo
                 (`timestamp`, un `time.time()`), fijado en el mismo lugar y
                 publicado al lado en `panel()`. Viajan juntos, no son uno.

                 *Corregido el 7 nov 2026 (texto 28): decía "uuid por
                 instancia, con timestamp", que se lee como que el id lleva
                 el tiempo adentro. **Medido**: dos instancias dan ids
                 distintos y ninguno contiene su `timestamp`.*

**theta_W no es un campo de esta config** (delamor, 7 oct 2026): es parámetro
del Gatekeeper, que lo recibe en c1(..., theta_W=). Pertenece a W estática, no
al landscape. La clase v1 que lo tenía adentro salió en el CP3; su traza está
en git y los JSONL ya escritos se leen con ciclo_desde_registro_plano_v1.

Spec: docs/tasks/TASK_CKMlandscapeConfig_v2.md (criterio, clases, I1–I7,
transición única) y docs/tasks/TASK_CKMlandscapeConfig_v3.md (D1–D6).
Decisiones: docs/tasks/DECISIONES_opus.md.
"""

from __future__ import annotations

import json
import threading
import time
import uuid
from dataclasses import dataclass, asdict
from typing import Optional

import numpy as np

from w_version import sha256_W

# La regla de empate del paso, con su ε: la definición vive en el engine y acá
# sólo se declara (P19 A, 6 nov 2026). Importarla es lo que evita que la Config
# diga una cosa y el paso haga otra.
from landscape_engine import (EPSILON_EMPATE_FORMA, REGLA_DE_EMPATE,
                              U_FLOAT64, epsilon_empate)

# "full_space" entró el 17 nov 2026 (decisión de delamor del 16 nov, E3 ya
# decidida): es **la otra medida**, uniforme sobre todo `{+1,−1}^N`, contra la
# **banda** de 30–70% que es `"uniform"`. **La operativa sigue siendo la
# banda**: esto agrega el switch, no lo mueve.
SAMPLING_MODES = ("uniform", "weighted", "boltzmann", "full_space")
SCALES = ("linear", "log")
RHO_STAR = 0.5   # misma ρ* que coco.BETA_RHO_STAR

CAUSA_BOOTSTRAP = "bootstrap"

# ── el muestreo: un solo lugar para los tres (27 oct 2026, texto 13) ────────
# Los tres que muestrean sigma_0 —Monitor, COCO y la copia de W de
# `calibrate`— leen de acá, y cualquier caso que se agregue después también.
# La revisión que lo decidió está en BANDEJA_code, REPORTE 1a: los tres pasan
# `n_runs` y `seed` a la **misma** función (`landscape_engine.count_attractors`,
# que los declara sin default) y en el mismo rol —cuántas sigma_0 y cuáles—.
# Lo que cambia entre ellos es sobre qué W cuentan y contra qué comparan el
# N_eff que sale; nada de eso es n_runs ni seed.
#
# **El default es UNO** (delamor, 27 oct: *"el default es el mismo para los tres
# casos, y para los Q casos del futuro"*). Un valor propio por caso existe sólo
# si un driver lo declara, y entonces se ve: `sampling_overrides`.
#
# **n_runs = 200: decisión de delamor, 27 oct 2026** — *"Y tambie fijar como
# default n runs 200 y seed 0"*. Es el default único de los tres, el primero que
# vale para los tres a la vez. No se le agrega lectura.
#
# Lo que había antes, que esta decisión reemplaza, y que no se borra:
#   - n_runs = 1000, decisión de delamor del 8 oct (P9) — "n 1000". Es donde
#     N_eff converge en los casos IAP, ±2% respecto de 5000; con 50 quedaba
#     5-20% por debajo.
#   - era también el 1000 de `calibrate` (D6', 27 oct), que vivía en
#     `ckm_monitor.CALIBRATE_N_RUNS`, y su razón era de delamor, en sus
#     palabras: *"darles posibilidades para que sientan el sesgo. luego lo que
#     suceda solo sucederá."*
#   - y lo medido en el CP0 (`4d219ae`), que el 200 vuelve a poner en juego: a
#     200 el veredicto de la única calibración que separó en un vivo **depende
#     de la semilla** —2 de 10 dicen `calibrado`—; a 1000, 0 de 10.
N_RUNS_DEFAULT = 200
# seed = 0: **confirmada por delamor el 27 oct 2026** en el mismo mensaje que
# el 200. Venía de P9 (la elige Code y la declara) y es la que Monitor ya usaba
# por default en count_seed y la que `calibrate` tenía en su propio
# SEED_DEFAULT, así que el valor no se mueve: ahora está decidido.
SEED_DEFAULT = 0

# ── el estimador de N_eff (texto 24, punto 2c; 4 nov 2026) ──────────────────
# **El operativo es el plug-in** y este campo no lo cambia: lo **declara**, con
# las mismas reglas que `n_runs` y `seed` —uno para los tres casos, y un valor
# propio sólo con `declared_by`—. Simpson viaja **al lado** en el panel, no en
# lugar del plug-in (texto 24: *"el plug-in sigue siendo el estimador
# operativo"*).
#
# Por qué es un campo y no una constante: hasta hoy "con qué estimador se midió
# este N_eff" no estaba escrito en ninguna parte del registro, así que dos
# números con el mismo nombre podían venir de dos estimadores y nada lo decía.
# Es el mismo problema que `D_ckm_forma` resolvió para la forma de D_ckm.
ESTIMADORES_N_EFF = ("plugin", "simpson")
ESTIMADOR_N_EFF_DEFAULT = "plugin"

# Los tres casos que muestrean, y los parámetros que comparten. Rótulos nuevos,
# en inglés (BABEL: un nombre por concepto).
SAMPLING_CASES = ("monitor", "coco", "calibrate")
SAMPLING_PARAMS = ("n_runs", "seed", "estimador_n_eff")


# ── medido ───────────────────────────────────────────────────────────────────

def medido(W: np.ndarray) -> dict:
    """
    Lo medido de W, función de W sola (I5).

    Dos W con el mismo sha256 dan el mismo medido. No toma ningún parámetro
    declarado y no devuelve ninguno: la separación de origen es I4.

    mu_W se porta en sus dos formas, con nombre explícito. Cada consumidor
    declara cuál usa; la config no elige. beta_c sigue a mu_W: una por cada
    forma (coco.beta_c_corpus usa la global).

    Nota sobre `nodes`: la TASK v2 lo lista en la clase "medido", pero las
    etiquetas de los nodos no son función de W —W no las lleva— y eso
    rompería I5. Queda afuera, como en v1. Si hace falta, entra como campo
    declarado del lado de quien las tiene (NodeExtractor), no acá.
    """
    W = np.asarray(W, dtype=float)
    if W.ndim != 2 or W.shape[0] != W.shape[1]:
        raise ValueError(f"W debe ser cuadrada, shape={W.shape}")

    N = W.shape[0]
    ii, jj = np.triu_indices(N, k=1)
    pares = W[ii, jj]
    no_nulos = pares[pares != 0]
    mu_global  = float(pares.mean()) if len(pares) else 0.0
    mu_nonzero = float(no_nulos.mean()) if len(no_nulos) else 0.0

    return dict(
        N              = N,
        mu_W_nonzero   = mu_nonzero,
        mu_W_global    = mu_global,
        beta_c_nonzero = _beta_c(N, mu_nonzero),
        beta_c_global  = _beta_c(N, mu_global),
    )


# ── el ciclo ─────────────────────────────────────────────────────────────────

@dataclass(frozen=True)
class Ciclo:
    """
    Un ciclo de vida de W: la W que lo identifica, lo medido de esa W, por qué
    se abrió, y los dos tiempos.

    Inmutable (I1). Un ciclo cerrado no se modifica nunca: la config gana
    ciclos, no los edita.

    t_senal — cuándo se señaló que W debía cambiar. None si nadie lo señaló.
              El nombre va sin tilde: en este repo ningún identificador la
              lleva (la spec de la v2 lo escribe `t_señal`).
    t_rebuild — cuándo W cambió efectivamente.
    """
    w_version_id   : str
    N              : int
    mu_W_nonzero   : float
    mu_W_global    : float
    beta_c_nonzero : float
    beta_c_global  : float
    causa          : str
    t_senal        : Optional[float]
    t_rebuild      : float

    def __post_init__(self) -> None:
        if self.t_senal is not None and self.t_senal > self.t_rebuild:
            raise ValueError(
                f"t_senal={self.t_senal} > t_rebuild={self.t_rebuild} — "
                "la señal no puede ser posterior al rebuild (I6)"
            )

    @property
    def deriva(self) -> Optional[float]:
        """
        Cuánto operó el sistema sobre una W ya señalada como obsoleta (I6).

        Sin señal es **nula, no cero**: no hubo deriva que medir, que es
        distinto de una deriva de duración cero.
        """
        if self.t_senal is None:
            return None
        return self.t_rebuild - self.t_senal

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "Ciclo":
        return cls(**d)


# ── el muestreo declarado por caso (1c) ─────────────────────────────────────

def _validar_sampling_overrides(overrides: Optional[dict]) -> dict:
    """
    Valida lo que un driver declaró para un caso, y lo devuelve normalizado.

    Forma: `{"<caso>": {"n_runs": int, "seed": int, "declared_by": str}}`, con
    al menos un parámetro y **`declared_by` obligatorio**: un valor propio sin
    quién lo declaró es justamente lo que 1c no quiere —un número distinto que
    nadie firma—. `None` o `{}` quiere decir que los tres leen el default único.
    """
    if overrides is None:
        return {}
    if not isinstance(overrides, dict):
        raise ValueError(
            f"sampling_overrides inválido: {overrides!r} — dict por caso "
            f"{SAMPLING_CASES} o None"
        )
    out: dict = {}
    for caso, decl in overrides.items():
        if caso not in SAMPLING_CASES:
            raise ValueError(
                f"caso desconocido en sampling_overrides: {caso!r} — "
                f"esperado {SAMPLING_CASES}"
            )
        if not isinstance(decl, dict):
            raise ValueError(
                f"declaración inválida para {caso!r}: {decl!r} — dict con "
                "los parámetros propios y declared_by"
            )
        declared_by = decl.get("declared_by")
        if not isinstance(declared_by, str) or not declared_by.strip():
            raise ValueError(
                f"sampling_overrides[{caso!r}] sin declared_by — un valor "
                "propio se declara con quién lo declaró (1c)"
            )
        propios = {k: v for k, v in decl.items() if k != "declared_by"}
        desconocidos = sorted(set(propios) - set(SAMPLING_PARAMS))
        if desconocidos:
            raise ValueError(
                f"parámetros desconocidos en sampling_overrides[{caso!r}]: "
                f"{desconocidos} — esperado {SAMPLING_PARAMS}"
            )
        if not propios:
            raise ValueError(
                f"sampling_overrides[{caso!r}] no declara ningún parámetro — "
                f"esperado alguno de {SAMPLING_PARAMS}"
            )
        if "n_runs" in propios and (
            not isinstance(propios["n_runs"], int) or propios["n_runs"] < 1
        ):
            raise ValueError(
                f"n_runs inválido en sampling_overrides[{caso!r}]: "
                f"{propios['n_runs']!r} — entero >= 1"
            )
        if "seed" in propios and not isinstance(propios["seed"], int):
            raise ValueError(
                f"seed inválida en sampling_overrides[{caso!r}]: "
                f"{propios['seed']!r} — entero"
            )
        if ("estimador_n_eff" in propios
                and propios["estimador_n_eff"] not in ESTIMADORES_N_EFF):
            raise ValueError(
                f"estimador_n_eff inválido en sampling_overrides[{caso!r}]: "
                f"{propios['estimador_n_eff']!r} — esperado "
                f"{ESTIMADORES_N_EFF}"
            )
        out[caso] = {**propios, "declared_by": declared_by.strip()}
    return out


# ── el segmento de calibrate: qué acepta (texto 24, punto 3a; 5 nov 2026) ───
# **Propuesta de Code, implementada acá y declarada en la BANDEJA.** El pedido
# era *"la forma más chica que haga explícito que `calibrate` es el único
# escritor de su segmento"*.
#
# Lo que NO se eligió, y por qué: un marcador que `calibrate` estampe
# (`"firma": "calibrate"`) y que la Config compare contra una constante propia.
# Serían **dos constantes en dos módulos que tienen que coincidir**, que es la
# forma exacta en la que un nombre divergió antes en este repo; y además la
# Config **no importa `calibrate`** (está escrito en su docstring), así que la
# constante no se podría compartir.
#
# Lo que se eligió: el segmento acepta **la forma que produce `calibrate`** y
# nada más. Es estructural, no hay nada que mantener sincronizado, y el chequeo
# falla en el acto si alguien intenta escribir ahí otra cosa:
#
#   - las tres claves de `calibrate()` y de `calibrate.registro_nulo()`:
#     `valores`, `estado`, `condiciones`;
#   - `estado` ∈ los tres estados, escritos acá como literales **porque no se
#     importan de `calibrate`** (la Config no lo importa) y porque son nombres
#     que delamor decide: si cambiaran, este chequeo es uno de los lugares que
#     el cambio tiene que tocar, y falla ruidosamente si no se toca;
#   - `condiciones` es un dict y trae `w_sha` — es lo que ata el registro a su
#     W, y sin eso el segmento no podría estar indexado por W;
#   - **claves de más: permitidas y declaradas.** El canal envuelve el registro
#     con `w_sha`, `w_sha_live_at_calibration`, `duration_s` y `blocking`
#     (`iap_chatroom/ckm_monitor.py:790`). Rechazarlas obligaría a la Config a
#     conocer el sobre del canal, que es de otro.
ESTADOS_DE_CALIBRATE = ("calibrado", "no_calibrado", "nulo_calibrado")
CLAVES_DE_CALIBRATE = ("valores", "estado", "condiciones")


def _validar_registro_de_calibrate(registro: dict) -> str:
    """
    Valida que `registro` tenga **la forma que produce `calibrate`**, y
    devuelve el `w_sha` con el que se indexa en el segmento.

    Levanta `ValueError` si no. El `w_sha` sale del sobre del canal si está, y
    si no de `condiciones.w_sha`: son el mismo sha —el de la W candidata— y el
    de arriba existe porque el canal lo pone explícito.

    `w_sha` puede ser `None`: `calibrate(None)` devuelve `nulo_calibrado` sin
    W, y eso es un registro legítimo. Se indexa bajo la clave `"sin_w_sha"`,
    que es un valor y no una ausencia disfrazada de sha.
    """
    if not isinstance(registro, dict):
        raise ValueError(
            f"el segmento de calibrate sólo acepta el registro que produce "
            f"calibrate: {type(registro).__name__} no es un dict"
        )
    faltan = [k for k in CLAVES_DE_CALIBRATE if k not in registro]
    if faltan:
        raise ValueError(
            f"registro de calibración sin {faltan} — el segmento acepta la "
            f"forma de calibrate(): {CLAVES_DE_CALIBRATE}"
        )
    if registro["estado"] not in ESTADOS_DE_CALIBRATE:
        raise ValueError(
            f"estado de calibración desconocido: {registro['estado']!r} — "
            f"esperado {ESTADOS_DE_CALIBRATE}"
        )
    cond = registro["condiciones"]
    if not isinstance(cond, dict) or "w_sha" not in cond:
        raise ValueError(
            "registro de calibración sin condiciones.w_sha — es lo que ata "
            "el registro a su W, y el segmento se indexa por eso"
        )
    sha = registro.get("w_sha", cond.get("w_sha"))
    return sha if sha is not None else "sin_w_sha"


# ── la config ────────────────────────────────────────────────────────────────

class CKMlandscapeConfig:
    """
    Identidad + declarado + la traza de ciclos. El ciclo vigente es el último.

    **Get consistente (D3).** `ciclo_vigente` devuelve el objeto `Ciclo`
    entero en una sola operación, bajo el mismo lock con el que `abrir_ciclo`
    lo reemplaza. No hay getters por campo que un set pueda partir al medio.
    Hay concurrencia real medida en el canal: un lector en un hilo de Gradio
    (gr.Timer cada 3 s → get_state) y un escritor en el event loop
    (ChatChannel.publish → on_message). Ver BANDEJA_code, REPORTE CP0 punto 2.

    **Set síncrono (D2).** Cuando `abrir_ciclo` retorna, el ciclo nuevo ya es
    el vigente. No hay sets diferidos ni en cola.

    **Declarado (I4, revisada el 7 oct; corregido el 27 oct 2026).** Lo
    declarado se exige según quién lo usa, no siempre:
      sampling_mode — **el único exigido**: es keyword-only y sin default, y
                      Monitor valida el suyo contra éste (`ValueError` si no
                      coinciden).
      n_runs        — **con default** `N_RUNS_DEFAULT` (200): muestras de
                      sigma_0 para contar órbitas. **Lo leen los tres**
                      (Monitor, COCO y la copia de W de `calibrate`) por
                      `sampling_for`, desde el 27 oct 2026.
      seed          — **con default** `SEED_DEFAULT` (0): la seed de ese
                      muestreo. Lo leen los tres, igual que `n_runs`.
      estimador_n_eff — **con default** `"plugin"` (texto 24, 2c, 4 nov 2026):
                      con qué estimador se mide N_eff. Lo leen los tres por
                      `sampling_for`. El operativo **sigue siendo el plug-in**;
                      Simpson va al lado en el panel.
      scale         — opcional, y **hoy no lo lee nadie**. Se declara, entra a
                      `declarado`, sale en `panel()` y en `to_dict()`, y
                      vuelve por `from_dict`; fuera de esta clase lo tocan
                      sólo dos tests. Es un declarado **sin consumidor**, de
                      la misma familia que los cinco que nombró el CP0.

                      *Corregido el 7 nov 2026 (texto 28): decía "hoy sólo lo
                      usa la UI". **Medido**: los únicos `scale=` de
                      `ui_gradio.py` son el `gr.Column(scale=…)` de Gradio
                      —ancho de columna—, que no tiene nada que ver con éste,
                      y la UI no lee el `scale` de la Config en ningún lado.*
    theta_W no está: es del Gatekeeper.

    **La regla de empate del paso, declarada y no elegida (P19 A, 6 nov
    2026).** `regla_de_empate` sale en `panel()` y en `to_dict()` con la regla,
    la forma de ε y el `u` de float64, **importados de `landscape_engine`**: no
    es un campo declarado —nadie la elige, no hay default en el que caerse— y
    tampoco es `medido`, porque es del paso y no de W. Está para que el panel
    diga con qué regla se produjo lo que muestra. El ε de una W concreta lo da
    `epsilon_empate_de(W)`.

    **Esas tres líneas decían "obligatorio" para `n_runs` y `seed`, y el código
    les da default.** Era una divergencia docstring/código, encontrada por Code
    el 26 oct (V3 del texto 08) y corregida acá el 27: **el docstring dice lo
    que el código hace.** El valor de esos defaults **no se decide** (delamor, 27
    oct: *"ahora cualquiera da lo mismo. Esa es la respuesta correcta"*); lo que
    importa es que **caer en uno se pueda ver**, y hoy **sigue sin verse**: una
    Config construida sin `n_runs` y una construida con `n_runs=N_RUNS_DEFAULT`
    dan el mismo `declarado`, el mismo `panel()` y el mismo `to_dict()`.
    Verificado y declarado; el mecanismo que lo haría visible es otra TASK.

    *Precisado el 7 nov 2026 (texto 28): el ejemplo decía `n_runs=1000`, y lo
    decía bien **cuando el default era 1000**. Con el default en 200 (texto 13)
    ese ejemplo pasó a mostrar lo contrario —sin `n_runs` da 200 y con 1000 da
    1000, y sí se distinguen—, así que el ejemplo se escribe contra
    `N_RUNS_DEFAULT` y no contra un número. **Medido**: con el valor del
    default, los tres salen idénticos; con 1000, los tres difieren en `n_runs`.
    **La afirmación de fondo no cambió**, sólo su ejemplo.*

    **Y las otras dos afirmaciones de este bloque también eran falsas**, y van
    corregidas acá (medido en el V3 del texto 08):
      - decía *"n_runs y seed son UNO SOLO para Monitor y COCO"* (delamor, 8
        oct: "n 1000"; P9). **COCO sí los toma de acá** (`_renacer_coco`,
        `setdefault`). **Monitor no**: cuenta con su propio
        `n_runs_attractors` y su `count_seed`, y no lee esta Config para eso.
        Coinciden **por default** (1000 y 0 en los dos lados), no por
        construcción, y nada lo verifica — `sampling_mode` sí tiene guardia y
        estos dos no.
        **Cerrado el 27 oct 2026** (texto 13, dirección de delamor): ahora los
        **tres** —Monitor, COCO y la copia de W de `calibrate`— leen `n_runs` y
        `seed` de acá por `sampling_for(caso)`, y ya no coinciden por default
        sino por construcción. La revisión que lo decidió está en BANDEJA_code,
        REPORTE 1a: es el mismo argumento de la misma función
        (`landscape_engine.count_attractors`, que los declara sin default).
        Al unificar, ningún número se movió: los tres estaban en 1000 y en 0.
        **El valor sí se movió después, el mismo día y por decisión de delamor:
        el default único es 200** (*"Y tambie fijar como default n runs 200 y
        seed 0"*). Es el primer valor que vale para los tres a la vez.
        El `calibrate_n_runs` y el `calibrate_seed` que vivían acá **salieron**:
        eran el mismo concepto con otro nombre. La grilla sí queda, porque
        ninguno de los otros dos tiene grilla.
      - decía *"COCO ya no tiene un default propio"*. **Lo tiene**:
        `coco.py` declara `n_runs = 80` y `seed = 0` en su firma. Lo que pasa es
        que el `setdefault` del renacimiento los pisa cuando hay Config; el 80
        no se usa en el canal y sigue ahí. Es un default de función y lo mira la
        TASK de defaults, no esta clase.

    **La excepción, declarada (1c, 27 oct 2026).** Un driver puede querer
    criterios no unificados —delamor: *"quiero probar que pasa si monitor hace
    relax orbit con 1000 y coco lo hace con 333"*—. Eso se puede, y **sólo
    declarándolo**: `sampling_overrides` lleva el caso, el parámetro, el valor y
    `declared_by`, y sale en `panel()` y en `to_dict()`. Lo que no se puede es
    que un caso tenga un valor propio sin que se vea: *"que no sea el default,
    que se defina expresamente que se desea hacer eso en un driver.. se
    declare"*.

    **Los umbrales de COCO** (`d_ckm_threshold`, `frac_rec_min`): **D6 se
    revisó el 27 oct 2026** (D3 y D4 de `TASK_calibrate_en_el_build_v2`).
    Siguen **sin entrar como campos declarados** —la calibración es un proceso
    aparte—, pero **el resultado de la calibración sí vive acá**, en su lugar
    (`calibracion`, `registrar_calibracion`), firmado con el `w_sha` de la W
    calibrada, y de ahí deriva COCO su vara. `alpha_star`, `track_landscape`,
    `n_warmup` y `gamma` quedan en la configuración de COCO.
    """

    __slots__ = ("_sampling_mode", "_n_runs", "_seed", "_scale", "_config_id",
                 # Con qué estimador se mide N_eff (texto 24, 2c). El operativo
                 # es el plug-in; el campo lo declara.
                 "_estimador_n_eff",
                 "_timestamp", "_ciclos", "_lock", "_tick", "_tick_reloj",
                 # ── el muestreo declarado por caso (27 oct 2026) ──────────
                 # Lo que un driver declaró **para un caso solo**. Vacío quiere
                 # decir que los tres leen `_n_runs` y `_seed`, que es el
                 # default único.
                 "_sampling_overrides",
                 # ── el lugar de la calibración (D3, 27 oct 2026) ───────────
                 # `_calibracion` es el registro de la última calibración, con
                 # su `w_sha`. `_calibrate_grilla` es el único parámetro propio
                 # de `calibrate` que queda acá: su `n_runs` y su `seed` son los
                 # de los tres. `None` es **"nadie la declaró"** (UNKNOWN), que
                 # no es una grilla vacía.
                 "_calibracion", "_calibrate_grilla",
                 # ── el segmento, con TODAS las calibraciones (3b) ──────────
                 # Una entrada por `w_sha`, en orden de registro. `_calibracion`
                 # sigue siendo la **vigente** (la última registrada); esto es
                 # la traza, que antes se pisaba.
                 "_calibraciones")

    def __init__(
        self,
        *,
        sampling_mode: str,
        n_runs       : int = N_RUNS_DEFAULT,
        seed         : int = SEED_DEFAULT,
        estimador_n_eff : str = ESTIMADOR_N_EFF_DEFAULT,
        scale        : Optional[str] = None,
        config_id    : Optional[str] = None,
        timestamp    : Optional[float] = None,
        ciclos       : tuple[Ciclo, ...] = (),
        sampling_overrides : Optional[dict] = None,
        calibrate_grilla   : Optional[tuple] = None,
        calibracion        : Optional[dict] = None,
        calibraciones      : Optional[dict] = None,
    ) -> None:
        """
        Uso normal: `CKMlandscapeConfig.create(W, sampling_mode=...)`.

        **`n_runs` y `seed` son los de los tres** (27 oct 2026, texto 13):
        Monitor, COCO y la copia de W de `calibrate` leen de acá. No hay un
        `calibrate_n_runs` aparte: era el mismo concepto con otro nombre.

        **`sampling_overrides` es la excepción declarada** (1c): un driver que
        quiere un valor propio para **un** caso lo declara ahí, y entonces se
        ve en `panel()` y en `to_dict()` —qué caso, qué parámetro, qué valor y
        quién lo declaró—. Vacío o `None` quiere decir que los tres leen el
        mismo valor. La forma es
        `{"coco": {"n_runs": 333, "declared_by": "<quién>"}}`.

        **Los dos últimos son el lugar de la calibración** (D3 y D6', 27 oct
        2026). `calibrate_grilla` es lo **declarado** que sigue siendo propio de
        `calibrate` —ninguno de los otros dos tiene grilla—; `calibracion` es lo
        **medido**: el registro de la última corrida. **`None` en los dos quiere
        decir "nadie lo declaró / no hubo registro"**, que es UNKNOWN — no es
        `nulo_calibrado`, que es un estado de `calibrate` y significa *"no se
        ejecutó"*. La diferencia importa en `from_dict`: un estado guardado
        antes de hoy no tiene estas claves, y leerlas como `nulo_calibrado`
        afirmaría algo que nadie registró (I2).

        **Esta Config no importa `calibrate`.** Los valores llegan de quien
        arma la corrida —el canal—, igual que el tick: acá se **registran**, no
        se generan. Así el estado no depende del instrumento.
        """
        if sampling_mode not in SAMPLING_MODES:
            raise ValueError(
                f"sampling_mode inválido: {sampling_mode!r} — esperado {SAMPLING_MODES}"
            )
        if scale is not None and scale not in SCALES:
            raise ValueError(f"scale inválida: {scale!r} — esperado {SCALES}")
        if not isinstance(n_runs, int) or n_runs < 1:
            raise ValueError(f"n_runs inválido: {n_runs!r} — entero >= 1")
        if not isinstance(seed, int):
            raise ValueError(f"seed inválida: {seed!r} — entero")
        if estimador_n_eff not in ESTIMADORES_N_EFF:
            raise ValueError(
                f"estimador_n_eff inválido: {estimador_n_eff!r} — esperado "
                f"{ESTIMADORES_N_EFF}"
            )
        # Los declarados de `calibrate`: se validan **sólo si llegaron**.
        # `None` es "nadie lo declaró" y es un valor legítimo del lugar.
        if calibrate_grilla is not None:
            if not calibrate_grilla:
                raise ValueError(
                    "calibrate_grilla vacía: una grilla sin puntos no es una "
                    "grilla declarada; para 'nadie la declaró' va None"
                )
            if not all(isinstance(x, (int, float)) for x in calibrate_grilla):
                raise ValueError(
                    f"calibrate_grilla inválida: {calibrate_grilla!r} — números"
                )

        self._sampling_mode = sampling_mode
        self._n_runs        = n_runs
        self._seed          = seed
        self._estimador_n_eff = estimador_n_eff
        self._scale         = scale
        self._config_id     = config_id if config_id is not None else uuid.uuid4().hex
        self._timestamp     = timestamp if timestamp is not None else time.time()
        self._ciclos        = tuple(ciclos)
        self._lock          = threading.RLock()
        # El tick del canal, registrado por Monitor. None hasta que alguien lo
        # anote: sin canal no hay tick, y eso es UNKNOWN, no 0.
        self._tick          : Optional[int] = None
        self._tick_reloj    : Optional[str] = None
        # ── el lugar de la calibración (D3, 27 oct 2026) ────────────────────
        # Lo declarado y lo medido, en el mismo lugar y distinguidos: los tres
        # `_calibrate_*` son con qué va a correr `calibrate`; `_calibracion` es
        # el registro de lo que salió. Un escritor —el punto único del canal,
        # `CKMMonitor._calibrar_antes_de_instalar`— y muchos lectores.
        # El muestreo propio de un caso, si un driver lo declaró (1c).
        self._sampling_overrides : dict = _validar_sampling_overrides(
            sampling_overrides
        )
        self._calibrate_grilla : Optional[tuple] = (
            tuple(calibrate_grilla) if calibrate_grilla is not None else None
        )
        self._calibracion      : Optional[dict]  = (
            dict(calibracion) if calibracion is not None else None
        )
        # ── el segmento (3b, 5 nov 2026) ───────────────────────────────────
        # Todas las calibraciones, una por `w_sha`, en orden de registro. Se
        # **validan al cargar** con la misma regla que al registrar: un estado
        # que vuelve del disco no entra sin pasar por la puerta.
        self._calibraciones : dict = {}
        # Se ordenan por `orden_de_registro` antes de cargarlas: un estado que
        # pasó por `to_json` (que ordena las claves) llega alfabético, y el
        # orden de registro vive en el dato. Una entrada vieja sin el campo
        # cae en 0 y conserva el orden en que llegó.
        entradas = sorted((calibraciones or {}).items(),
                          key=lambda kv: (kv[1].get("orden_de_registro", 0)
                                          if isinstance(kv[1], dict) else 0))
        for sha, reg in entradas:
            clave = _validar_registro_de_calibrate(reg)
            if clave != sha:
                raise ValueError(
                    f"el segmento llega con la clave {sha!r} y el registro "
                    f"dice {clave!r} — el índice tiene que ser el w_sha del "
                    "propio registro"
                )
            self._calibraciones[sha] = dict(reg)
        if self._calibracion is None and self._calibraciones:
            # La vigente de un estado recargado es la última que se registró.
            self._calibracion = dict(list(self._calibraciones.values())[-1])

    # ── construcción ─────────────────────────────────────────────────────────

    @classmethod
    def create(
        cls,
        W            : np.ndarray,
        *,
        sampling_mode: str,
        n_runs       : int = N_RUNS_DEFAULT,
        seed         : int = SEED_DEFAULT,
        estimador_n_eff : str = ESTIMADOR_N_EFF_DEFAULT,
        scale        : Optional[str] = None,
        causa        : str = CAUSA_BOOTSTRAP,
        t_senal      : Optional[float] = None,
        sampling_overrides : Optional[dict] = None,
    ) -> "CKMlandscapeConfig":
        """
        Crea la config y **abre el primer ciclo** con causa "bootstrap".

        El primer rebuild no es degradación: es el origen (PROPUESTA v5). Por
        eso `len(ciclos) >= 1` desde la construcción (I2).
        """
        cfg = cls(sampling_mode=sampling_mode, n_runs=n_runs, seed=seed,
                  estimador_n_eff=estimador_n_eff, scale=scale,
                  sampling_overrides=sampling_overrides)
        cfg.abrir_ciclo(W, causa, time.time(), t_senal=t_senal)
        return cfg

    # ── identidad y declarado ────────────────────────────────────────────────

    @property
    def sampling_mode(self) -> str:
        return self._sampling_mode

    @property
    def n_runs(self) -> int:
        return self._n_runs

    @property
    def seed(self) -> int:
        return self._seed

    @property
    def estimador_n_eff(self) -> str:
        """
        El estimador **operativo** de N_eff: `"plugin"`.

        Lo leen los tres casos por `sampling_for`, igual que `n_runs` y `seed`.
        Simpson va al lado en el panel y no reemplaza a éste.
        """
        return self._estimador_n_eff

    @property
    def scale(self) -> Optional[str]:
        return self._scale

    @property
    def config_id(self) -> str:
        return self._config_id

    @property
    def timestamp(self) -> float:
        return self._timestamp

    @property
    def declarado(self) -> dict:
        return {"sampling_mode": self._sampling_mode, "n_runs": self._n_runs,
                "seed": self._seed,
                "estimador_n_eff": self._estimador_n_eff,
                "scale": self._scale}

    # ── la regla de empate del paso (P19 A, 6 nov 2026) ──────────────────────

    @property
    def regla_de_empate(self) -> dict:
        """
        Con qué regla decide el paso cuando el campo de un nodo es ~0.

        No es un campo declarado ni medido: es la regla del paso, y **no se
        elige** —no hay nada que declarar ni calibrar acá—. La Config la
        **declara** para que lo que el panel dice y lo que `relax_orbit` hace
        no puedan separarse: los tres valores se importan de
        `landscape_engine`, que es donde vive la única definición.

        `epsilon` es la forma, no un número: ε depende de la W (de N y de sus
        pesos). El valor para una W concreta lo da `epsilon_empate_de(W)`.
        """
        return {"regla": REGLA_DE_EMPATE,
                "epsilon": EPSILON_EMPATE_FORMA,
                "u_float64": U_FLOAT64}

    @staticmethod
    def epsilon_empate_de(W: np.ndarray) -> float:
        """ε para esta W — `landscape_engine.epsilon_empate`, sin copiarlo."""
        return epsilon_empate(W)

    # ── el muestreo de cada caso (1c, 27 oct 2026) ───────────────────────────

    @property
    def sampling_overrides(self) -> dict:
        """Lo declarado por caso, o `{}` si los tres leen el default único."""
        with self._lock:
            return {c: dict(d) for c, d in self._sampling_overrides.items()}

    def sampling_for(self, caso: str) -> dict:
        """
        Con qué muestrea **este** caso: `n_runs`, `seed`, `estimador_n_eff`, y
        de dónde salen.

        Devuelve seis claves: `caso`, `n_runs`, `seed`, `estimador_n_eff`,
        `declared_by` y `propios`. **`estimador_n_eff` faltaba en esta línea**
        —entró con el texto 24 (2c) y el docstring no se movió—, y es la que
        decide con qué estimador se reporta N_eff: el operativo sigue siendo
        el plug-in, Simpson va al lado. *Corregido el 7 nov 2026 (texto 28),
        medido sobre las claves que devuelve.*

        Es el único punto de lectura de los tres (Monitor, COCO, la copia de W
        de `calibrate`) y de los que se agreguen. **Verificado el 7 nov 2026**:
        los tres llaman acá —`monitor_service.py:271` y `:690`/`:1080`, y
        `calibrate_declarado` en `:1023`—, y `SAMPLING_CASES` son esos tres;
        un caso fuera de la tupla es `ValueError`. Sin declaración devuelve el
        default único y `declared_by=None`; con una declaración devuelve el
        valor propio y **quién lo declaró**, que es lo que hace visible la
        excepción (delamor, 27 oct: *"que se defina expresamente que se desea
        hacer eso en un driver.. se declare"*).

        `propios` dice **cuáles** de los parámetros son del caso: una lista
        vacía es "ninguno", y entonces este caso no se distingue de los otros.
        """
        if caso not in SAMPLING_CASES:
            raise ValueError(
                f"caso desconocido: {caso!r} — esperado {SAMPLING_CASES}"
            )
        with self._lock:
            decl = self._sampling_overrides.get(caso, {})
            propios = sorted(k for k in decl if k != "declared_by")
            return {
                "caso": caso,
                "n_runs": decl.get("n_runs", self._n_runs),
                "seed": decl.get("seed", self._seed),
                "estimador_n_eff": decl.get("estimador_n_eff",
                                            self._estimador_n_eff),
                "declared_by": decl.get("declared_by"),
                "propios": propios,
            }

    def declare_sampling_override(self, caso: str, *, declared_by: str,
                                  **valores) -> None:
        """
        Un driver declara un valor propio de muestreo para **un** caso.

        **La Config registra; no genera** (igual que `registrar_tick` y
        `registrar_calibracion`): el valor y la firma vienen de quien arma la
        corrida. Lo que esto agrega es que **se vea**: queda en `panel()` y en
        `to_dict()`, con el caso, el parámetro, el valor y `declared_by`.

        Pisa lo declarado antes para los parámetros que lleguen, y deja los
        demás como estaban. No valida contra el default: un valor propio igual
        al default es una declaración legítima —dice que alguien lo eligió—.
        """
        nuevo = _validar_sampling_overrides(
            {caso: {**valores, "declared_by": declared_by}}
        )
        with self._lock:
            previo = self._sampling_overrides.get(caso, {})
            self._sampling_overrides = {
                **self._sampling_overrides,
                caso: {**previo, **nuevo[caso]},
            }

    @property
    def identidad(self) -> dict:
        return {"config_id": self._config_id, "timestamp": self._timestamp}

    # ── ciclos ───────────────────────────────────────────────────────────────

    @property
    def ciclos(self) -> tuple[Ciclo, ...]:
        """La traza completa, del primero al vigente. Tupla: no se edita."""
        with self._lock:
            return self._ciclos

    @property
    def ciclo_vigente(self) -> Ciclo:
        """
        El ciclo vigente, entero, en una sola operación bajo el lock (D3, I2).

        Levanta si todavía no hay ninguno: una config sin ciclo no tiene
        vigencia que devolver, y devolver None dejaría al consumidor
        decidiendo qué significa. Con `create` nunca pasa.
        """
        with self._lock:
            if not self._ciclos:
                raise RuntimeError(
                    "la config no tiene ningún ciclo — se construye con "
                    "CKMlandscapeConfig.create(W, ...), que abre el bootstrap"
                )
            return self._ciclos[-1]

    def abrir_ciclo(
        self,
        W         : np.ndarray,
        causa     : str,
        t_rebuild : float,
        *,
        t_senal   : Optional[float] = None,
    ) -> bool:
        """
        Transición única. Devuelve True si abrió un ciclo nuevo.

        Si la W es la misma que la del ciclo vigente (mismo sha256) no hace
        nada y devuelve False: el mismo w_version_id tiene el mismo medido
        (I5), así que un ciclo nuevo no agregaría información.

        Síncrono (D2): al retornar True, `ciclo_vigente` ya es el nuevo. El
        reemplazo es **un solo cambio de referencia** de la tupla, bajo el
        mismo lock que la lectura.
        """
        sha = sha256_W(np.asarray(W, dtype=float))
        nuevo = Ciclo(
            w_version_id = sha,
            causa        = causa,
            t_senal      = t_senal,
            t_rebuild    = float(t_rebuild),
            **medido(W),
        )
        with self._lock:
            if self._ciclos and self._ciclos[-1].w_version_id == sha:
                return False                                   # I5
            self._ciclos = self._ciclos + (nuevo,)             # I1: gana, no edita
            return True

    def vigente(self, W: np.ndarray) -> bool:
        """I3: la config está vigente para W si el ciclo vigente es el de W."""
        with self._lock:
            if not self._ciclos:
                return False
            return self._ciclos[-1].w_version_id == sha256_W(np.asarray(W, dtype=float))

    def deriva(self, i: int = -1) -> Optional[float]:
        """La deriva del ciclo i (por defecto, el vigente). None si no hubo señal."""
        with self._lock:
            return self._ciclos[i].deriva

    # ── panel y serialización ────────────────────────────────────────────────

    def registrar_tick(self, tick: int, reloj: str) -> None:
        """
        Anota el tick vigente del canal. **La Config registra; no genera.**

        Decisión de delamor (8 oct, E3): el canal genera los ticks con su
        propio reloj, y la Config los *porta* en el sentido de registrarlos —
        como dimensión del landscape. **La dependencia no se invierte:** acá
        entra un número que alguien trajo, y la Config no llama al canal ni lo
        conoce. Quien lo trae es Monitor.

        `reloj` dice de qué reloj viene (decisión 3): la diferencia entre el
        reloj del canal, el del proceso de Monitor y el del device **no se
        borra, se nombra**. Los `Ciclo` se sellan con el del proceso de
        Monitor; esto viene del canal, y por eso lo dice.

        No abre ni cierra ciclos: el tick avanza siempre y un ciclo se abre
        sólo cuando cambia W (I5). Son dos ejes del mismo objeto.
        """
        with self._lock:
            self._tick = int(tick)
            self._tick_reloj = str(reloj)

    @property
    def tick(self) -> Optional[int]:
        """El último tick registrado, o None si nadie lo anotó todavía."""
        with self._lock:
            return self._tick

    @property
    def tick_reloj(self) -> Optional[str]:
        """De qué reloj viene el tick registrado (decisión 3)."""
        with self._lock:
            return self._tick_reloj

    # ── el lugar de la calibración (D3) ──────────────────────────────────────

    def registrar_calibracion(self, registro: Optional[dict]) -> None:
        """
        Anota el registro de la última calibración. **Un solo escritor.**

        Lo llama `CKMMonitor._calibrar_antes_de_instalar`, que es el punto único
        de *"antes de instalar una W"* (D2). Nadie más escribe acá: es lo que la
        visión de delamor pide —*"cada uno guarda lo suyo, con su atribución, en
        **su lugar**… es DONDE, ese es el candado"*—.

        **La Config registra; no genera** (igual que `registrar_tick`): acá entra
        un registro que alguien produjo, y la Config no llama a `calibrate` ni lo
        conoce.

        **El lugar es perpetuo** (delamor, 27 oct: *"EL LUGAR DONDE NACE ES
        PERPETUO. es el estado"*): el registro se escribe **cuando se produce**,
        que es **antes** de que exista el ciclo al que describe —`calibrate`
        corre sobre la W candidata y el ciclo lo abre Monitor después de
        instalarla—. Por eso no vive dentro del `Ciclo`, que es `frozen` y nace
        más tarde: el ciclo que nace lo **referencia** por su `w_sha`.

        `None` lo deja en *"no hubo registro"*. No se mezcla con
        `nulo_calibrado`, que es un estado de `calibrate` y dice *"no se
        ejecutó"*: uno es "nadie anotó", el otro es "alguien anotó que no corrió".

        **Desde el texto 24 (punto 3, 5 nov 2026) el segmento guarda TODAS.**
        Antes este campo era uno solo y cada registro pisaba al anterior: Code
        midió en el intento 5 que *"una tercera calibración habría borrado a la
        segunda sin dejar traza"* (BANDEJA, 4 nov; REG del intento 5 §10).
        Ahora cada una queda bajo su `w_sha`, y `calibracion` sigue devolviendo
        la **vigente**, que es la última registrada.

        **Y el segmento sólo acepta la forma que produce `calibrate`** (3a):
        `_validar_registro_de_calibrate` levanta `ValueError` con cualquier otra
        cosa. Eso es lo que hace explícito que el escritor es `calibrate` —y no
        quien pasa por acá— sin que la Config tenga que importarlo.
        """
        with self._lock:
            if registro is None:
                # `None` sigue siendo "no hubo registro" y **no borra la
                # traza**: deja sin vigente, no sin historia.
                self._calibracion = None
                return
            sha = _validar_registro_de_calibrate(registro)
            copia = dict(registro)
            # **El orden de registro es un dato de la entrada, no el orden de
            # las claves del dict.** `to_json` serializa con `sort_keys=True`
            # —deliberado, para que la serialización sea estable—, así que el
            # orden de inserción **no sobrevive** a una recarga: medido acá, un
            # segmento con w_uno, w_dos, w_tres volvía como w_dos, w_tres,
            # w_uno. Con el número adentro, el orden es del registro y no del
            # formato.
            #
            # Es el único campo que la Config le agrega a **su copia**; el
            # registro que devolvió `calibrate` no se modifica.
            copia["orden_de_registro"] = self._proximo_orden()
            # Si la misma W se recalibra, la entrada se **reemplaza** y queda
            # al final: es la última medición de esa W, y el orden sigue siendo
            # el de registro.
            self._calibraciones.pop(sha, None)
            self._calibraciones[sha] = copia
            self._calibracion = copia

    @property
    def calibracion(self) -> Optional[dict]:
        """
        El registro de la última calibración, o `None` si no hubo ninguno.

        Copia: el lugar no se edita desde afuera. `w_sha` adentro dice **de qué
        W** es, y es lo que permite ver si la vara que usa un COCO salió de la W
        que ese COCO juzga.
        """
        with self._lock:
            return dict(self._calibracion) if self._calibracion is not None else None

    def _proximo_orden(self) -> int:
        """
        El próximo número de orden de registro. Monótono: una W recalibrada
        toma un número nuevo y queda al final, y los anteriores no se mueven.

        Se llama bajo el lock de `registrar_calibracion`.
        """
        if not self._calibraciones:
            return 0
        return 1 + max(r.get("orden_de_registro", -1)
                       for r in self._calibraciones.values())

    @property
    def calibraciones(self) -> dict:
        """
        **Todas** las calibraciones registradas, una por `w_sha`, en orden de
        registro (3b). Copia: el segmento no se edita desde afuera.

        Es la traza que antes no existía: hasta el 4 nov este lugar guardaba
        sólo la última y la pisaba.
        """
        with self._lock:
            ordenadas = sorted(self._calibraciones.items(),
                               key=lambda kv: kv[1].get("orden_de_registro", 0))
            return {sha: dict(reg) for sha, reg in ordenadas}

    def calibracion_de(self, w_sha: Optional[str]) -> Optional[dict]:
        """
        La calibración **de esa W**, o `None` si no hay ninguna para ese sha.

        Es la pregunta que hace quien juzga una W: `calibracion` devuelve la
        vigente —la última registrada, que puede ser de otra W— y el consumidor
        tiene que comparar shas (`monitor_service._vara_del_coco` lo hace y
        declara `calibracion_de_otra_W:<sha>`). Con esto la pregunta se puede
        hacer directo, sin recorrer nada.
        """
        clave = w_sha if w_sha is not None else "sin_w_sha"
        with self._lock:
            reg = self._calibraciones.get(clave)
            return dict(reg) if reg is not None else None

    @property
    def calibrate_declarado(self) -> dict:
        """
        Con qué corre `calibrate`, **declarado acá y no como default de
        función** (D6', 27 oct 2026).

        **`n_runs` y `seed` salen de `sampling_for("calibrate")`** desde el 27
        oct (texto 13, 1b): son el mismo concepto que los de Monitor y COCO, así
        que ya no hay un `calibrate_n_runs` propio. Siempre vienen con valor —el
        default único, o el propio si un driver lo declaró—, y `declared_by` dice
        cuál de los dos casos es.

        `grilla_lambda` sí es propia: ninguno de los otros dos tiene grilla.
        `None` ahí es **"nadie la declaró"**, y entonces quien llame a
        `calibrate` cae en el default de `calibrate.py` — que es exactamente lo
        que este lugar existe para hacer visible. No se rellena con un número.
        """
        smp = self.sampling_for("calibrate")
        with self._lock:
            return {
                "n_runs": smp["n_runs"],
                "seed": smp["seed"],
                "declared_by": smp["declared_by"],
                "propios": smp["propios"],
                "grilla_lambda": (list(self._calibrate_grilla)
                                  if self._calibrate_grilla is not None else None),
                # Qué campos nadie declaró. Va explícito para que una lectura
                # del panel no tenga que deducirlo de los `null`. `n_runs` y
                # `seed` ya no pueden estar acá: el lugar de los tres siempre
                # tiene valor.
                "sin_declarar": sorted(
                    k for k, v in (("grilla_lambda", self._calibrate_grilla),)
                    if v is None
                ),
            }

    def panel(self) -> dict:
        """
        I7: identidad + declarado + el ciclo vigente, **sin la historia**.

        Un panel es una foto del momento en que se produjo. La traza de ciclos
        vive en la config, no viaja en cada panel.
        """
        with self._lock:
            return {
                **self.identidad,
                **self.declarado,
                # La regla del paso, declarada (P19 A): el panel dice con qué
                # regla de empate se produjo lo que muestra.
                "regla_de_empate": self.regla_de_empate,
                "ciclo_vigente": self._ciclos[-1].to_dict() if self._ciclos else None,
                # Qué caso tiene un valor de muestreo propio, cuál, y quién lo
                # declaró (1c). `{}` quiere decir que los tres leen el mismo.
                "sampling_overrides": {c: dict(d)
                                       for c, d in self._sampling_overrides.items()},
                # El tick del canal y de qué reloj viene. None si nadie lo
                # anotó: sin canal no hay tick, y eso es UNKNOWN, no 0.
                "tick": self._tick,
                "tick_reloj": self._tick_reloj,
            }

    def to_dict(self) -> dict:
        """La config completa, con la historia. Es lo que recarga from_dict."""
        with self._lock:
            return {
                **self.identidad,
                **self.declarado,
                "regla_de_empate": self.regla_de_empate,
                "sampling_overrides": {c: dict(d)
                                       for c, d in self._sampling_overrides.items()},
                "ciclos": [c.to_dict() for c in self._ciclos],
                # El segmento entero (3b/3c): es lo que hace que la traza de
                # calibraciones sobreviva a una recarga.
                "calibraciones": {
                    sha: dict(reg) for sha, reg in sorted(
                        self._calibraciones.items(),
                        key=lambda kv: kv[1].get("orden_de_registro", 0))},
            }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), sort_keys=True)

    @classmethod
    def from_dict(cls, d: dict) -> "CKMlandscapeConfig":
        """Recarga: mismos valores, mismo config_id, misma historia de ciclos."""
        return cls(
            sampling_mode = d["sampling_mode"],
            n_runs        = d.get("n_runs", N_RUNS_DEFAULT),
            seed          = d.get("seed", SEED_DEFAULT),
            # Un estado guardado antes del 4 nov no tiene la clave: cae en el
            # default, que es el estimador que ese estado usó de hecho.
            estimador_n_eff = d.get("estimador_n_eff",
                                    ESTIMADOR_N_EFF_DEFAULT),
            scale         = d.get("scale"),
            config_id     = d["config_id"],
            timestamp     = d["timestamp"],
            ciclos        = tuple(Ciclo.from_dict(c) for c in d.get("ciclos", ())),
            # Un estado guardado antes del 27 oct no tiene la clave, y eso es
            # "nadie declaró nada", que es lo mismo que `{}`.
            sampling_overrides = d.get("sampling_overrides"),
            # Un estado guardado antes del 5 nov no tiene el segmento, y eso
            # es "no hay traza de calibraciones", que es `{}`.
            calibraciones = d.get("calibraciones"),
        )

    @classmethod
    def from_json(cls, s: str) -> "CKMlandscapeConfig":
        return cls.from_dict(json.loads(s))

    def __repr__(self) -> str:
        with self._lock:
            n = len(self._ciclos)
            sha = self._ciclos[-1].w_version_id[:8] if n else "—"
        return (f"CKMlandscapeConfig(sampling_mode={self._sampling_mode!r}, "
                f"n_runs={self._n_runs}, seed={self._seed}, "
                f"ciclos={n}, vigente={sha}…)")


# ── lectura de la traza vieja ────────────────────────────────────────────────

def ciclo_desde_registro_plano_v1(d: dict) -> Ciclo:
    """
    Lee un registro plano de la config v1 como **un único ciclo**.

    Los JSONL ya escritos (`process/model_properties_front_20261004/run_conteo_vs_masa_04oct/log_conteo_vs_masa.jsonl`,
    antes `P1P4/`)
    llevan la config v1 serializada plana. **No se reescriben**: se leen con
    este mapeo, declarado en el CP0 (BANDEJA_code, pregunta P4):

        plano → (causa="bootstrap", t_senal=None, t_rebuild=timestamp)

    theta_W y scale del registro viejo no entran al Ciclo: el primero es del
    Gatekeeper y el segundo es declarado, no medido. Quedan en el registro
    como dato histórico.
    """
    return Ciclo(
        w_version_id   = d["w_version_id"],
        N              = d["N"],
        mu_W_nonzero   = d["mu_W_nonzero"],
        mu_W_global    = d["mu_W_global"],
        beta_c_nonzero = d["beta_c_nonzero"],
        beta_c_global  = d["beta_c_global"],
        causa          = CAUSA_BOOTSTRAP,
        t_senal        = None,
        t_rebuild      = float(d["timestamp"]),
    )


def _beta_c(N: int, mu_W: float) -> float:
    """β_c = 1 / (ρ* · N · μ_W). Misma fórmula que COCO.beta_c_corpus."""
    if mu_W <= 0:
        return float("inf")
    return 1.0 / (RHO_STAR * N * mu_W)
