"""
test_version_citada.py — el paso 2 de `TASK_mecanismo_v1`

La **comparación 8** de `docs/tasks/MECANISMO_texto34.md` §5:
`tools/verify/verificar_version_citada.py`, la versión citada de un documento
contra la más alta de su familia.

Lo que se mide:

| qué | por qué está acá |
|---|---|
| la familia y el orden de un nombre versionado | si la familia se parte mal, todo lo demás mide otra cosa |
| una cita a una versión anterior **se encuentra** | es el control plantado del paso 2 |
| una cita a la más alta **no** se cuenta | sin esto, el script "encuentra" siempre |
| **NEWTON**: la versión nueva que apareció *después* no es un hallazgo | una corrección posterior fecha lo anterior y no lo invalida (`WORKFLOW_TRUST_v1.md` §1) |
| los reportes generados del mecanismo **no** son `.md` vigentes | sin eso, cada corrida encuentra hallazgos en el reporte de la corrida anterior |

**Lo que NO se mide (M.M.):** si una cita vencida hay que arreglarla —puede ser
traza deliberada, y eso lo decide el lector—; ni los números de hoy del repo,
que cambian con cada commit y no son el comportamiento del script.

*27 nov 2026 (texto para Code 44): el control plantado calculaba todo menos una
cosa —tenía `"v41.7"` fijo como "la más alta"—, y por eso quedó en rojo con el
paper v41.8. Ahora la calcula con `indice_de_familias()`. Es la misma regla que
este docstring ya declaraba: los números de hoy del repo no son el
comportamiento del script.*

*27 nov 2026 (texto para Code 45): el mismo número fijo quedaba en
`test_la_cita_a_la_mas_alta_no_es_un_hallazgo` (`DEFS_..._v21`). Las dos ahora
pasan por `_mas_alta_de_la_familia()`, que además verifica que el nombre
resuelva a una sola familia.*
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]


def _cargar(nombre: str, ruta: Path):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nombre] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def vc():
    return _cargar("verificar_version_citada_t",
                   RAIZ / "tools" / "verify" / "verificar_version_citada.py")


@pytest.fixture(scope="module")
def rutas():
    return _cargar("verificar_rutas_en_md_t",
                   RAIZ / "tools" / "verify" / "verificar_rutas_en_md.py")


# --------------------------------------------------------------------------- #
# La familia
# --------------------------------------------------------------------------- #

@pytest.mark.parametrize("ruta, clave, orden", [
    ("docs/defs/DEFS_CKM_estado_actual_v15.md",
     ("docs/defs", "DEFS_CKM_estado_actual"), (15, 0)),
    ("docs/opus/PAPER_Landscape_Driven_Device_v41.7_print_opus.md",
     ("docs/opus", "PAPER_Landscape_Driven_Device_print_opus"), (41, 7)),
    ("docs/opus/PAPER_Landscape_Driven_Device_v41_print_opus.md",
     ("docs/opus", "PAPER_Landscape_Driven_Device_print_opus"), (41, 0)),
])
def test_la_familia_y_el_orden(vc, ruta, clave, orden):
    assert vc.familia_de(ruta) == (clave, orden)


def test_un_nombre_sin_version_no_tiene_familia(vc):
    assert vc.familia_de("readme/CONVENTIONS.md") is None


def test_v41_y_v41_7_son_la_misma_familia(vc):
    """`v41` y `v41.7` tienen que comparar, o la cita vieja nunca se encuentra."""
    a = vc.familia_de("docs/opus/PAPER_Landscape_Driven_Device_v41_print_opus.md")
    b = vc.familia_de("docs/opus/PAPER_Landscape_Driven_Device_v41.7_print_opus.md")
    assert a and b and a[0] == b[0]
    assert a[1] < b[1]


# --------------------------------------------------------------------------- #
# La más alta de una familia: se calcula, no se fija
# --------------------------------------------------------------------------- #

def _mas_alta_de_la_familia(vc, nombre_citado: str) -> str:
    """El nombre del archivo más alto de la familia a la que pertenece
    `nombre_citado`.

    **Se calcula, no se fija** (27 nov 2026, textos para Code 44 y 45). Un
    número de versión adentro de una aserción vence con cada documento nuevo
    **sin que el medidor haya cambiado**: pasó con `"v41.7"` cuando entró el
    paper v41.8 (`23548ca`), y la cita a `DEFS_..._v21` iba a pasar lo mismo con
    una v22.

    La familia se resuelve **por nombre de archivo**, que es como la resuelve el
    medidor: la cita no trae su carpeta y la clave de familia sí. Que el nombre
    resuelva a **una sola** ruta es parte de lo que se verifica — si resolviera a
    dos familias, "la más alta" no estaría definida.
    """
    familias = vc.indice_de_familias()
    rutas = [ruta for versiones in familias.values() for _, ruta in versiones
             if ruta.rpartition("/")[2] == nombre_citado]
    assert len(rutas) == 1, f"`{nombre_citado}` resuelve a {rutas}"
    familia = vc.familia_de(rutas[0])
    assert familia is not None, f"`{nombre_citado}` no tiene familia"
    return Path(familias[familia[0]][-1][1]).name


# --------------------------------------------------------------------------- #
# El control plantado
# --------------------------------------------------------------------------- #

def test_encuentra_la_cita_a_una_version_anterior(vc, tmp_path, capsys):
    """El control plantado del paso 2.

    **La más alta de la familia se calcula, no se fija** (27 nov 2026, texto
    para Code 44). Hasta hoy la última aserción decía `"v41.7"`, y el test
    quedó en rojo el 18 nov cuando entró el paper v41.8 (`23548ca`) **sin que
    el medidor cambiara**: el medidor acertaba. Un número de versión adentro de
    una aserción vence con cada paper nuevo, que es justo lo que el docstring
    de arriba ya declaraba fuera de lo medido ("ni los números de hoy del
    repo"). Ahora sale de `indice_de_familias()`, que es de donde lo saca el
    medidor.
    """
    citado = "PAPER_Landscape_Driven_Device_v41.4_print_opus.md"
    plantado = tmp_path / "control.md"
    plantado.write_text(f"cita `{citado}`\n", encoding="utf-8")
    assert vc.verificar([plantado]) == 1
    salida = capsys.readouterr().out
    assert "VENCIDA" in salida

    mas_alta = _mas_alta_de_la_familia(vc, citado)
    assert mas_alta in salida, f"tiene que decir cuál es la más alta ({mas_alta})"


def test_la_cita_a_la_mas_alta_no_es_un_hallazgo(vc, tmp_path):
    """Una cita a la más alta no se cuenta.

    **La más alta se calcula** (27 nov 2026, texto para Code 45). Hasta hoy acá
    decía `DEFS_CKM_estado_actual_v21.md` fijo, que es la más alta de su familia
    **hoy**: el día que entrara una `v22`, este test se habría puesto en rojo sin
    que el medidor cambiara. Es la misma divergencia que la del control plantado,
    y la encontré midiéndola en el texto 44 (quedó anotada como "fuera del
    árbol"). `v21` se conserva como **el nombre por el que se resuelve la
    familia** —es traza y no se mueve—, no como la respuesta.
    """
    mas_alta = _mas_alta_de_la_familia(vc, "DEFS_CKM_estado_actual_v21.md")
    plantado = tmp_path / "al_dia.md"
    plantado.write_text(f"cita `{mas_alta}`\n", encoding="utf-8")
    assert vc.verificar([plantado]) == 0


def test_una_cita_a_algo_que_no_existe_no_es_de_este_script(vc, tmp_path):
    """Eso lo mira `verificar_rutas_en_md.py`: acá se ignora."""
    plantado = tmp_path / "inexistente.md"
    plantado.write_text("cita `NO_EXISTE_NUNCA_v3.md`\n", encoding="utf-8")
    assert vc.verificar([plantado]) == 0


# --------------------------------------------------------------------------- #
# NEWTON: la versión nueva que apareció después
# --------------------------------------------------------------------------- #

def test_newton_la_version_que_nacio_despues_no_es_un_hallazgo(
        vc, tmp_path, monkeypatch, capsys):
    plantado = tmp_path / "traza_fechada.md"
    plantado.write_text(
        "cita `PAPER_Landscape_Driven_Device_v41.4_print_opus.md`\n",
        encoding="utf-8")
    # La más alta nació DESPUÉS de la última vez que se tocó el que cita.
    monkeypatch.setattr(vc, "primer_commit", lambda r: "2026-11-13T00:00:00Z")
    monkeypatch.setattr(vc, "ultimo_commit", lambda r: "2026-11-01T00:00:00Z")
    assert vc.verificar([plantado]) == 0
    assert "ERA_LA_MAS_ALTA" in capsys.readouterr().out


def test_newton_si_ya_existia_cuando_se_escribio_si_es_un_hallazgo(
        vc, tmp_path, monkeypatch):
    plantado = tmp_path / "vencida_de_veras.md"
    plantado.write_text(
        "cita `PAPER_Landscape_Driven_Device_v41.4_print_opus.md`\n",
        encoding="utf-8")
    monkeypatch.setattr(vc, "primer_commit", lambda r: "2026-11-01T00:00:00Z")
    monkeypatch.setattr(vc, "ultimo_commit", lambda r: "2026-11-13T00:00:00Z")
    monkeypatch.setattr(vc, "commit_de_la_linea",
                        lambda r, n: "2026-11-13T00:00:00Z")
    assert vc.verificar([plantado]) == 1


def test_la_fecha_de_la_linea_puede_rescatar_la_cita(vc, tmp_path, monkeypatch):
    """El caso de `DECISIONES_opus.md`: el archivo se toca hoy, la línea es de octubre."""
    plantado = tmp_path / "crece_por_el_final.md"
    plantado.write_text(
        "cita `PAPER_Landscape_Driven_Device_v41.4_print_opus.md`\n",
        encoding="utf-8")
    monkeypatch.setattr(vc, "primer_commit", lambda r: "2026-11-01T00:00:00Z")
    monkeypatch.setattr(vc, "ultimo_commit", lambda r: "2026-11-13T00:00:00Z")
    monkeypatch.setattr(vc, "commit_de_la_linea",
                        lambda r, n: "2026-10-01T00:00:00Z")
    assert vc.verificar([plantado]) == 0


# --------------------------------------------------------------------------- #
# Los reportes del mecanismo no son .md vigentes
# --------------------------------------------------------------------------- #

def test_los_reportes_del_mecanismo_quedan_fuera_de_los_vivos(rutas):
    vivos = [str(p) for p in rutas.archivos_vivos()]
    assert not [p for p in vivos if "REPORTE_mecanismo_" in p], \
        "un reporte es una medición fechada, no una declaración vigente"
