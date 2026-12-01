"""Compara lo que un docstring **afirma del comportamiento** con el código.

Es la **comparación 5** de `docs/tasks/MECANISMO_texto34.md` §5, y el **paso 8**
de `docs/tasks/TASK_mecanismo_v1.md`. Escrita el 14 nov 2026 por Code.

Qué compara: de cada función con docstring, **tres clases de afirmación** que se
pueden medir contra el AST de esa función. Nada más: el resto de un docstring
dice *qué hace* y *por qué*, y eso no se mide (§4: *"de los docstrings, nada"*).

| clase | la afirmación | se mide contra |
|---|---|---|
| **RETORNO_NONE** | "devuelve `None`" (o `returns None`) | que la función **pueda** devolver `None` |
| **NUNCA_NONE** | "nunca devuelve `None`", "no devuelve `None`" | que **no** tenga ningún `return None` |
| **NO_ESCRIBE** | "no escribe", "no guarda nada", "no toca el disco", "no borra" | que no haya ninguna llamada de escritura en su cuerpo |
| **PURA** | "función pura", "no muta", "no modifica nada" | que no asigne a `self.…` ni escriba |

Clases de resultado: `AL_DIA` (la afirmación se sostiene) · `DIVERGENTE` (**el
hallazgo**; sale con 1) · `SIN_AFIRMACION` (el docstring no afirma nada de estas
cuatro clases, que es la mayoría, y **no es un hallazgo**).

### El falso positivo que este script existe para no repetir

De `texto 28` (7 nov 2026): el barrido de docstrings contra el código dio **11
de 20 falsos positivos en rutas**, y el que más dolió fue **el `None` de un
parámetro contado como retorno** — `def f(x=None)` o *"si `clock` es `None`,
…"*, leídos como *"devuelve None"*. Acá:

  - la afirmación de retorno se reconoce **sólo con un verbo de devolución
    pegado** (`devuelve`, `devolvé`, `da`, `retorna`, `returns`, `return`, con
    límite de palabra) a una distancia de pocos caracteres de `None`, **en el
    primer párrafo** del docstring y **con el verbo al principio de la frase**:
    con otro sujeto delante —*"`n_eff_vertical` queda en `None`"*,
    *"wrapped_agent devuelve None"*— la afirmación es de ese sujeto;
  - un `None` que aparece después de `si `/`if `, de `=`, de `parámetro`, de
    `arg`, o dentro de un `(… = None)`, **no es una afirmación de retorno**;
  - y la afirmación de retorno se juzga **contra la anotación de retorno de la
    función**, no contra sus `return`. *"Poder devolver `None`"* es una
    propiedad de la corrida y no del AST: `return getattr(x, y, None)`,
    `return self._W` y `return d.get(k)` devuelven `None` sin que se vea.
    Medido el 14 nov 2026: de 12 "divergencias" de la primera corrida, **la
    mayoría eran eso**. Así que sólo se juzga cuando la función **declara** su
    retorno: si dice `-> dict` y el docstring dice que devuelve `None`, es una
    divergencia; si dice `-> Optional[...]` o `-> X | None`, el docstring tiene
    razón; y **sin anotación no se decide** (`NO_DECIDO`, que se cuenta y no es
    un hallazgo).

### La segunda mitigación, y es propia de este repo

**Un docstring que cita una afirmación no la está haciendo.** Acá los docstrings
llevan adentro **su propia historia de correcciones** (NEWTON: una corrección
posterior fecha lo anterior y no lo invalida), así que un barrido ingenuo lee la
afirmación **vieja, ya corregida**, como si fuera la de hoy:

    *Corregido el 7 nov 2026: decía "None si no hay COCO". Medido: devuelve el dict.*

Esa frase **dice que el docstring decía**, no que la función devuelva `None`. Una
frase con `decía`, `dice`, `afirma`, `declara`, `el docstring`, `corregido` o
entre comillas de cita se lee como **metadiscurso** y no como afirmación. Lo
encontré con mi propio script, que se marcó a sí mismo: el docstring de
`afirma_retorno_none` describe lo que detecta.

Qué NO compara (M.M.):
  - **el "por qué"** de un docstring, que es lo que más vale y no se mide;
  - **si una función sin anotación de retorno devuelve `None`**: no se decide, y
    se cuenta aparte (`NO_DECIDO`). Anotar el retorno es lo que haría medible
    esa clase, y anotar no es de esta TASK;
  - **lo que una función llamada hace**: si `f` llama a `g` y `g` escribe, `f`
    sale como que no escribe. Sólo se mira el cuerpo de la función;
  - **"no toca X"** con una X cualquiera: sólo se miden la escritura y la
    mutación de `self`, no un objeto nombrado;
  - los decoradores, `getattr` dinámico, `exec` y el despacho por tabla;
  - si el docstring **debería** afirmar algo y no lo afirma. Un docstring que no
    dice nada medible sale `SIN_AFIRMACION`, y eso no es un hallazgo: es la
    grieta de esta comparación, y queda escrita.

Reutilizable: sí. **Cuando se toca un `.py`** (§7), y entera antes de un tag.
Uso:
    python3 tools/verify/verificar_docstring_comportamiento.py
    python3 tools/verify/verificar_docstring_comportamiento.py services/coco.py
    python3 tools/verify/verificar_docstring_comportamiento.py --al-dia
Sale con 1 si encontró alguna DIVERGENTE; con 0 si no.
"""

from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# Los directorios que se miran sin argumentos: el instrumento y las
# herramientas. No `tests/` (un test afirma con su nombre, no con su docstring)
# ni `process/` (freezes) ni `experiments/` (drivers de una corrida).
POR_DEFECTO = ("services", "iap_chatroom", "tools")

# Los nombres que escriben **por sí solos**: no hay forma de llamarlos sin
# tocar el disco.
ESCRITURA = {"write_text", "write_bytes", "dump", "savefig", "to_csv",
             "savez", "savez_compressed", "writelines", "mkdir", "makedirs",
             "touch", "unlink", "rmtree"}

# Los que escriben **sólo calificados por su módulo**. `W.copy()` copia una
# matriz en memoria y `d.copy()` copia un dict; `shutil.copy(a, b)` escribe un
# archivo. Medido el 14 nov 2026: contar `copy` suelto marcó
# `monitor_service.evaluate` ("no persiste línea") por un `sigma_prompt.copy()`,
# y marcó `experiments/exp_monitor_trajectory.py` por un `W_base.copy()` —
# **esta última es la misma clase de falso positivo en la comparación 3**, y se
# corrigió ahí también el mismo día.
ESCRITURA_CALIFICADA = {"copy", "copy2", "copytree", "rename", "replace",
                        "remove", "save"}
MODULOS_QUE_ESCRIBEN = {"shutil", "os", "np", "numpy", "path", "Path"}

# «devuelve None»: un verbo de devolución a pocos caracteres de None. El límite
# de distancia es lo que separa esta afirmación de un None que anda cerca.
# Los verbos llevan `\b`: sin el límite de palabra, `da` matcheaba dentro de
# **queda**, **quedan** y **parcheado**, y eso solo dio 2 de los 6 falsos
# positivos de la segunda corrida (14 nov 2026).
VERBO_NONE = re.compile(
    r"\b(devuelve|devolvemos|devolvé|devuelven|retorna|da|sale|returns?)\b"
    r"[^.\n]{0,24}?`?None`?", re.IGNORECASE)
NUNCA_NONE = re.compile(
    r"\b(nunca|no)\s+(devuelve|retorna|returns?)\b[^.\n]{0,24}?`?None`?",
    re.IGNORECASE)
# Lo que puede estar delante del verbo sin cambiar de sujeto: viñetas, negrita,
# un adverbio. Cualquier otra cosa delante es **otro sujeto**.
SOLO_ADORNO = re.compile(
    r"^[\s*\-–—>`\[\]()0-9.]*"
    r"(siempre|hoy|nunca|ya|entonces|y|pero|así que|asi que)?[\s,]*$",
    re.IGNORECASE)
# Un None que NO es una afirmación de retorno: de un parámetro o de una guarda.
NONE_DE_PARAMETRO = re.compile(
    r"(si|if|cuando|when|con|parámetro|parametro|argumento|arg|=\s*)"
    r"[^.\n]{0,20}?`?None`?", re.IGNORECASE)

NO_ESCRIBE = re.compile(
    r"no\s+(escribe|guarda|graba|borra|toca el disco|deja nada|persiste)",
    re.IGNORECASE)
PURA = re.compile(
    r"(función pura|funcion pura|\*\*pura\*\*|es pura|no muta|"
    r"no modifica nada|no guarda nada)", re.IGNORECASE)


# Una frase que **habla de** una afirmación, en lugar de hacerla. Los docstrings
# de este repo llevan su historia de correcciones adentro (NEWTON), así que la
# afirmación vieja y ya corregida sigue escrita ahí.
METADISCURSO = re.compile(
    r"(dec[íi]a|dice|afirma|declara|el docstring|este docstring|corregido|"
    r"corregida|se contradec|en lugar de|antes dec)", re.IGNORECASE)

# Una anotación de retorno que **admite** None.
ADMITE_NONE = re.compile(r"(Optional|None|Any|object)")


# Una afirmación sobre **otra** función: `` `_compute()` devuelve `None` ``.
OTRA_FUNCION = re.compile(r"`([A-Za-z_]\w*)\(?\)?`\s*$")
# Una negación pegada al None: "devuelve el dict, no `None`".
NEGACION_PEGADA = re.compile(r"\b(no|ni|nunca)\s+`?None`?", re.IGNORECASE)
# Una frase condicional: la afirmación vale para una rama, no para la función.
CONDICIONAL = re.compile(
    r"\b(si|cuando|mientras|en modo|con el|salvo|a menos|if|when)\b",
    re.IGNORECASE)


def es_metadiscurso(frase: str) -> bool:
    """`True` si la frase **cita** una afirmación en vez de hacerla."""
    return bool(METADISCURSO.search(frase))


def habla_de_otra(frase: str, verbo_inicio: int, propio: str) -> bool:
    """`True` si lo que devuelve `None` es **otra** función, no ésta.

    El caso medido (14 nov 2026): el docstring de `build_first_W` dice
    *"`_compute()` devuelve `None`"*, y eso es una afirmación sobre `_compute`.
    Se mira el nombre entre backticks pegado **antes** del verbo.
    """
    antes = frase[max(0, verbo_inicio - 30):verbo_inicio].rstrip()
    m = OTRA_FUNCION.search(antes)
    return bool(m) and m.group(1) != propio


def anotacion_de_retorno(fn) -> str | None:
    """La anotación de retorno como texto, o `None` si no hay."""
    if fn.returns is None:
        return None
    try:
        return ast.unparse(fn.returns)
    except Exception:          # noqa: BLE001 — una anotación raríssima no frena
        return None


def frases(doc: str) -> list[str]:
    """El docstring partido en frases, para que una afirmación no cruce puntos."""
    return [f.strip() for f in re.split(r"(?<=[.;:])\s+|\n", doc) if f.strip()]


def primer_parrafo(doc: str) -> str:
    """El primer párrafo del docstring: hasta la primera línea en blanco.

    Es donde un docstring habla **de su propia función**, por convención. Más
    abajo puede describir cualquier otra cosa —lo que construye, lo que recibe,
    qué hace el objeto que devuelve—, y ahí "Devuelve None" puede ser de otro
    sujeto. Medido el 14 nov 2026: `build_autonomous_groq_agent` describe en su
    tercer párrafo lo que hace **el agente que construye**, no lo que devuelve
    el constructor.
    """
    return doc.split("\n\n")[0]


def afirma_retorno_none(doc: str, propio: str = "") -> bool:
    """`True` si **alguna frase** afirma que devuelve `None`.

    Se evalúa frase por frase, y una frase cuya única mención de `None` es de un
    parámetro o de una guarda (`si … None`) no cuenta. Es la separación que el
    texto 28 pedía.
    """
    for f in frases(primer_parrafo(doc)):
        if not VERBO_NONE.search(f):
            continue
        if NUNCA_NONE.search(f) or es_metadiscurso(f):
            continue
        m = VERBO_NONE.search(f)
        # El verbo tiene que **empezar** la frase: con otro sujeto delante, la
        # afirmación es de ese sujeto y no de esta función.
        if not SOLO_ADORNO.match(f[:m.start()]):
            continue
        # "devuelve el dict, no `None`" niega, no afirma.
        if NEGACION_PEGADA.search(m.group(0)):
            continue
        # "`_compute()` devuelve `None`" habla de otra función.
        if habla_de_otra(f, m.start(), propio):
            continue
        # Si en esa frase el None aparece sólo como parámetro o guarda, y el
        # verbo quedó lejos, no es una afirmación de retorno.
        trozo = f[max(0, m.start() - 20):m.end()]
        if NONE_DE_PARAMETRO.search(trozo) and "`None`" not in m.group(0):
            continue
        return True
    return False


def afirma_nunca_none(doc: str) -> bool:
    return any(NUNCA_NONE.search(f) and not es_metadiscurso(f)
               for f in frases(doc))


def afirma_no_escribe(doc: str) -> bool:
    """`True` si el docstring afirma, **sin condición**, que no escribe.

    Una frase condicional —*"con el corpus en acumulación devuelve … y no
    persiste línea"*— afirma de **una rama**, no de la función, y contarla marcó
    `monitor_service.evaluate`, que sí escribe en las otras (medido el 14 nov
    2026). Una afirmación que vale para una rama no se puede medir contra el
    cuerpo entero.
    """
    return any(NO_ESCRIBE.search(f) and not es_metadiscurso(f)
               and not CONDICIONAL.search(f)
               for f in frases(doc))


def afirma_pura(doc: str) -> bool:
    return any(PURA.search(f) and not es_metadiscurso(f) for f in frases(doc))


def hechos(fn: ast.FunctionDef | ast.AsyncFunctionDef) -> dict:
    """Lo que el AST del **cuerpo de esta función** dice, sin interpretar.

    Las funciones anidadas quedan **afuera**: lo que hace una función interna lo
    hace cuando se la llama, no cuando se llama a la de afuera. Contarlas haría
    que un helper que escribe marque a su envoltorio.
    """
    anidadas = {id(n) for hijo in fn.body for n in ast.walk(hijo)
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef,
                                  ast.Lambda))
                for n in ast.walk(n)}

    returns: list[ast.Return] = []
    escribe: list[str] = []
    muta_self: list[str] = []
    for hijo in fn.body:
        for n in ast.walk(hijo):
            if id(n) in anidadas:
                continue
            if isinstance(n, ast.Return):
                returns.append(n)
            elif isinstance(n, ast.Call):
                f = n.func
                nombre = (f.attr if isinstance(f, ast.Attribute)
                          else f.id if isinstance(f, ast.Name) else "")
                calificador = (f.value.id if isinstance(f, ast.Attribute)
                               and isinstance(f.value, ast.Name) else "")
                if nombre in ESCRITURA:
                    escribe.append(nombre)
                elif (nombre in ESCRITURA_CALIFICADA
                      and calificador in MODULOS_QUE_ESCRIBEN):
                    escribe.append(f"{calificador}.{nombre}")
                elif nombre == "open" and any(
                        isinstance(a, ast.Constant) and isinstance(a.value, str)
                        and set(a.value) & {"w", "a", "x"} for a in n.args[1:2]):
                    escribe.append('open(w)')
            elif isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
                blancos = (n.targets if isinstance(n, ast.Assign)
                           else [n.target])
                for b in blancos:
                    if (isinstance(b, ast.Attribute)
                            and isinstance(b.value, ast.Name)
                            and b.value.id == "self"):
                        muta_self.append(b.attr)

    none_explicito = any(
        r.value is None
        or (isinstance(r.value, ast.Constant) and r.value.value is None)
        for r in returns)
    con_valor = [r for r in returns if r.value is not None
                 and not (isinstance(r.value, ast.Constant)
                          and r.value.value is None)]
    return {
        "puede_none": none_explicito or not returns,
        "none_explicito": none_explicito,
        "tiene_return_con_valor": bool(con_valor),
        "escribe": sorted(set(escribe)),
        "muta_self": sorted(set(muta_self)),
    }


def revisar(path: Path) -> tuple[list[str], int, int, int]:
    """Las divergencias de un `.py`, y los tres conteos que no son hallazgos."""
    try:
        arbol = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (OSError, SyntaxError) as e:
        return [f"NO PUDE LEER  {path}: {e}"], 0, 0, 0
    try:
        rel = str(path.relative_to(RAIZ))
    except ValueError:
        rel = str(path)

    divergencias: list[str] = []
    al_dia = 0
    sin_afirmacion = 0
    no_decido = 0
    for n in ast.walk(arbol):
        if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        doc = ast.get_docstring(n) or ""
        if not doc:
            continue
        h = hechos(n)
        donde = f"{rel}:{n.lineno} ({n.name})"
        afirmo = False

        if afirma_retorno_none(doc, n.name):
            afirmo = True
            anot = anotacion_de_retorno(n)
            if anot is None:
                # Sin anotación no se decide: "poder devolver None" es de la
                # corrida, no del AST.
                no_decido += 1
            elif not ADMITE_NONE.search(anot):
                divergencias.append(
                    f"DIVERGENTE  {donde}: el docstring dice que devuelve "
                    f"`None`, y la función declara `-> {anot}`, que no lo "
                    f"admite")
            else:
                al_dia += 1
        if afirma_nunca_none(doc):
            afirmo = True
            if h["none_explicito"]:
                divergencias.append(
                    f"DIVERGENTE  {donde}: el docstring dice que **nunca** "
                    f"devuelve `None`, y hay un `return None` explícito")
            else:
                al_dia += 1
        if afirma_no_escribe(doc):
            afirmo = True
            if h["escribe"]:
                divergencias.append(
                    f"DIVERGENTE  {donde}: el docstring dice que no escribe, y "
                    f"el cuerpo llama {', '.join(h['escribe'])}")
            else:
                al_dia += 1
        if afirma_pura(doc):
            afirmo = True
            problemas = []
            if h["escribe"]:
                problemas.append(f"escribe ({', '.join(h['escribe'])})")
            if h["muta_self"]:
                problemas.append(f"asigna self.{', self.'.join(h['muta_self'])}")
            if problemas:
                divergencias.append(
                    f"DIVERGENTE  {donde}: el docstring la declara pura, y "
                    f"{' y '.join(problemas)}")
            else:
                al_dia += 1
        if not afirmo:
            sin_afirmacion += 1
    return divergencias, al_dia, sin_afirmacion, no_decido


def verificar(paths: list[Path], mostrar_al_dia: bool = False) -> int:
    todas: list[str] = []
    al_dia = sin_afirmacion = no_decido = 0
    for path in paths:
        d, a, s, nd = revisar(path)
        todas += d
        al_dia += a
        sin_afirmacion += s
        no_decido += nd
    for linea in todas:
        print(linea)
    print(f"\n{len(paths)} archivo(s) · {len(todas)} DIVERGENTES · "
          f"{al_dia} afirmaciones AL_DIA · {no_decido} NO_DECIDO (afirma que "
          f"devuelve None y no anota el retorno) · {sin_afirmacion} docstrings "
          f"SIN_AFIRMACION medible (no son hallazgos)")
    if mostrar_al_dia:
        print("Las AL_DIA no se listan de a una: son las que sostienen que la "
              "medición distingue, y su número es el dato.")
    if not todas:
        print("Ninguna DIVERGENTE. Lo que no compara, en el docstring (M.M.).")
    return 1 if todas else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archivos", nargs="*", help=".py a revisar")
    ap.add_argument("--al-dia", action="store_true")
    args = ap.parse_args()
    if args.archivos:
        paths = [Path(a) if Path(a).is_absolute() else RAIZ / a
                 for a in args.archivos]
    else:
        paths = []
        for d in POR_DEFECTO:
            paths += [p for p in sorted((RAIZ / d).rglob("*.py"))
                      if "/tests/" not in str(p) and "__pycache__" not in str(p)]
    return verificar(paths, mostrar_al_dia=args.al_dia)


if __name__ == "__main__":
    sys.exit(main())
