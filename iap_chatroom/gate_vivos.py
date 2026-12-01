"""
gate_vivos.py — **el vivo no arranca si un driver escribe con ruta fija**

El **paso 9** de `docs/tasks/TASK_mecanismo_v1.md`, y la tercera garantía de
`docs/tasks/MECANISMO_texto34.md` §6, la que faltaba:

> *"**La que falta: el gate.** Antes de un vivo, la comparación 10: si un driver
> que va a correr escribe con ruta fija y no pasa por `run_path()`, **el vivo no
> arranca**. Eso es lo que hubiera evitado `P23`: los dos drivers armstrong
> escribían con ruta fija a `process/experiments/` y nadie los frenó."*

### Lo que decidió delamor, y es lo que esto hace

delamor, 13 nov 2026: *"el gate que frena un vivo. Frenado y declarando qué
driver y qué ruta. De acuerdo"*. Y la propuesta que aceptó (texto 34, §12.2):

- **frena**, y **dice qué driver y qué ruta** — no sólo que algo está mal;
- **delamor puede correr el vivo igual**, con una **línea explícita** en la
  consigna (`--correr-igual "<razón>"`), y **esa línea queda en el log del
  vivo**.

**Por qué el escape existe y no es una concesión** (`feedback`: un principio de
TRUST no se implementa como candado automático): *"el principio no es un
candado. Una marca persistida que decide sola es sesgo de control."* El gate
**mide y declara**; la decisión es de delamor, y queda escrita en el log con su
razón. Un gate sin escape convertiría una medición en una autoridad.

### Qué mide, y qué no

La medición **no vive acá**: es la comparación 10,
`tools/verify/verificar_gate_vivos.py`, y este módulo la **usa** en lugar de
reimplementarla (una segunda copia de la regla envejecería sola). De ahí sale la
conjunción que importa: **escribe** Y **a una ruta fija**.

**Si la medición no está disponible** —un clon sin `tools/`, por ejemplo— el gate
**frena y lo dice**. No pasa de largo: un gate que no puede medir y deja arrancar
es peor que no tener gate, porque declara una verificación que no ocurrió. Se
atraviesa con la misma orden explícita.

**El sesgo del gate, declarado:** prefiere **marcar de más**. Un falso positivo
se atraviesa con una línea; un falso negativo es `P23` otra vez, y eso se pisa en
silencio.

### Qué NO frena

- un vivo cuyo driver escriba **por `run_path()`**, que es lo que el oneshot
  pide;
- nada **durante** el vivo: el gate corre una vez, antes. Durante el vivo no hay
  ninguna intervención (`CLAUDE.md`);
- el servidor cuando se lo usa **sin vivo** (una corrida de prueba): el gate
  mira los módulos que el server importa, y hoy esos están limpios (36 archivos,
  0 escrituras con ruta fija, medido el 14 nov 2026).

Uso, desde `server.py`:

    import gate_vivos
    gate_vivos.gate(orden_explicita=gate_vivos.orden_de_argv(sys.argv))

Y para frenar sobre un driver en particular:

    gate_vivos.gate(["experiments/mi_driver.py"])
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Callable, Iterable, Optional, Sequence

RAIZ = Path(__file__).resolve().parent.parent

# Lo que el server importa, que es lo que un vivo levantado por el server corre.
# `*/tests/` queda afuera a propósito: son drivers, y el server no los importa.
OBJETIVOS_DEL_SERVER = ("iap_chatroom", "services")

BANDERA = "--correr-igual"


class VivoFrenado(RuntimeError):
    """El gate frenó el vivo, y el mensaje dice **qué driver y qué ruta**.

    Es una excepción propia para que quien lanza un vivo pueda distinguir *"el
    gate lo frenó"* de cualquier otro error de arranque, y para que el motivo
    esté en el mensaje sin que haya que leerlo del traceback.
    """


def orden_de_argv(argv: Sequence[str]) -> Optional[str]:
    """La razón de `--correr-igual "<razón>"`, o `None` si no está.

    Acepta `--correr-igual <razón>` y `--correr-igual=<razón>`. **Una bandera
    sin razón no vale**: la decisión de atravesar el gate tiene que quedar
    escrita, y una bandera pelada no dice nada en el log. Lo demás de `argv` se
    ignora, como hace `startup.read_from_argv`.
    """
    args = list(argv)
    for i, a in enumerate(args):
        if a == BANDERA and i + 1 < len(args) and args[i + 1].strip():
            return args[i + 1].strip()
        if a.startswith(BANDERA + "=") and a.split("=", 1)[1].strip():
            return a.split("=", 1)[1].strip()
    return None


def _medidor():
    """La comparación 10, cargada por ruta, o `None` si no está.

    Se carga por ruta y no con un `import` porque `tools/` son herramientas y no
    un paquete instalado. Que pueda faltar es parte del diseño: la Fase D arma un
    repo público curado, y si `tools/` no sale, el gate lo tiene que decir en vez
    de callarse.
    """
    ruta = RAIZ / "tools" / "verify" / "verificar_gate_vivos.py"
    if not ruta.exists():
        return None
    spec = importlib.util.spec_from_file_location("verificar_gate_vivos", ruta)
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault("verificar_gate_vivos", mod)
    try:
        spec.loader.exec_module(mod)
    except Exception as e:                       # noqa: BLE001
        print(f"[gate] no pude cargar la comparación 10: {e}")
        return None
    return mod


def archivos_de(objetivos: Iterable[str]) -> list[Path]:
    """Los `.py` de cada objetivo, sin `*/tests/` ni `__pycache__`."""
    fuera: list[Path] = []
    for o in objetivos:
        p = Path(o) if Path(o).is_absolute() else RAIZ / o
        if p.is_dir():
            fuera += [q for q in sorted(p.rglob("*.py"))
                      if "/tests/" not in str(q) and "__pycache__" not in str(q)]
        elif p.exists():
            fuera.append(p)
    return fuera


def revisar(objetivos: Optional[Iterable[str]] = None) -> dict:
    """Mide y devuelve el estado del gate, **sin frenar nada**.

    `{"pudo_medir": bool, "archivos": int, "hallazgos": [(archivo, línea,
    llamada, ruta)], "por_la_corrida": int}`. Separado de `gate()` para que se
    pueda mirar sin que nada se detenga — un reporte, un test, el panel.
    """
    medidor = _medidor()
    if medidor is None:
        return {"pudo_medir": False, "archivos": 0, "hallazgos": [],
                "por_la_corrida": 0}
    paths = archivos_de(objetivos or OBJETIVOS_DEL_SERVER)
    hallazgos, por_la_corrida = medidor.revisar(paths)
    return {"pudo_medir": True, "archivos": len(paths),
            "hallazgos": hallazgos, "por_la_corrida": por_la_corrida}


def gate(objetivos: Optional[Iterable[str]] = None,
         orden_explicita: Optional[str] = None,
         log: Callable[[str], None] = print) -> dict:
    """**Frena el vivo** si hay una escritura con ruta fija, o lo deja arrancar.

    Devuelve el estado medido. Levanta `VivoFrenado` cuando hay hallazgos y no
    hay orden explícita; con la orden, **no frena** y la razón queda en el log,
    al lado de los hallazgos que se atravesaron.
    """
    estado = revisar(objetivos)

    if not estado["pudo_medir"]:
        linea = ("[gate] NO PUDE MEDIR: falta "
                 "tools/verify/verificar_gate_vivos.py (la comparación 10). "
                 "Un gate que no mide no deja arrancar.")
        log(linea)
        if orden_explicita:
            log(f"[gate] ATRAVESADO por orden explícita: {orden_explicita}")
            return estado
        raise VivoFrenado(linea)

    if not estado["hallazgos"]:
        log(f"[gate] {estado['archivos']} .py mirados · 0 escrituras con ruta "
            f"fija · {estado['por_la_corrida']} que resuelven por la corrida. "
            f"El vivo arranca.")
        return estado

    # El encabezado dice lo que **va a pasar**, no una consigna fija: con orden
    # explícita el vivo arranca, y decir "NO ARRANCA" ahí sería falso.
    cabeza = ("FRENARÍA EL VIVO (hay orden explícita, así que arranca)"
              if orden_explicita else "EL VIVO NO ARRANCA")
    log(f"[gate] {cabeza} — {len(estado['hallazgos'])} escritura(s) "
        f"con ruta fija, en {estado['archivos']} .py mirados:")
    for archivo, linea_n, llamada, ruta in estado["hallazgos"]:
        log(f"[gate]   {archivo}:{linea_n}  {llamada} -> {ruta}")
    log(f"[gate] Dos corridas escriben encima la misma ruta y la segunda se "
        f"lleva a la primera (P23). Para correrlo igual: "
        f"{BANDERA} \"<razón>\", y la razón queda en este log.")

    if orden_explicita:
        log(f"[gate] ATRAVESADO por orden explícita: {orden_explicita}")
        return estado
    raise VivoFrenado(
        f"{len(estado['hallazgos'])} escritura(s) con ruta fija; la primera es "
        f"{estado['hallazgos'][0][0]}:{estado['hallazgos'][0][1]} -> "
        f"{estado['hallazgos'][0][3]}")
