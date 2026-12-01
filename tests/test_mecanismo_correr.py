"""
test_mecanismo_correr.py — el paso 1 de `TASK_mecanismo_v1`

Lo que se mide de `tools/mecanismo/correr.py` (14 nov 2026, Code):

| qué | por qué está acá |
|---|---|
| el reporte **no se pisa** | es el criterio de cierre del paso 1: *"dos corridas seguidas dejan dos archivos, y ninguno reescribe al otro"* (`MECANISMO_texto34.md` §11) |
| dos corridas dejan **dos** archivos | la otra mitad del mismo criterio |
| las **doce** comparaciones de §5 están declaradas | la grieta del diseño es lo que nadie declaró: si una comparación se cae de la tabla, el reporte no puede extrañarla |
| el reporte dice **qué no miró** | §7 pide "qué no se comparó", y sin esa lista una corrida limpia se lee como un repo verificado |
| el reporte **no lleva veredicto global** | PROTOCOLO §2: tres listas, nunca un "OK" |
| los **códigos de salida** | 0 nada, 1 encontró, 2 no pude revisar — para poder encadenarlas |

**Lo que estos tests NO miden (M.M.):** si cada comparación encuentra lo que
dice encontrar (eso lo mide el control plantado de cada script, en su propio
docstring); si el reporte es legible; y si los momentos de §7 son los
correctos, que es una decisión y no un hecho del código.

Ningún test de acá corre las comparaciones reales ni escribe en `docs/indice/`:
`INDICE` se apunta al `tmp_path` del test, que es la misma razón por la que el
control plantado del paso 1 apuntó al scratchpad.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]


def cargar_correr():
    """Carga `tools/mecanismo/correr.py` como módulo, por ruta.

    No es un paquete y no está en `sys.path`: `tools/` son herramientas, no
    biblioteca. Se registra en `sys.modules` porque `@dataclass` lo necesita
    para resolver las anotaciones.
    """
    spec = importlib.util.spec_from_file_location(
        "correr_mecanismo", RAIZ / "tools" / "mecanismo" / "correr.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["correr_mecanismo"] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture()
def correr(tmp_path, monkeypatch):
    """El módulo, con `INDICE` apuntado al `tmp_path` del test."""
    mod = cargar_correr()
    monkeypatch.setattr(mod, "INDICE", tmp_path / "indice")
    (tmp_path / "indice").mkdir()
    return mod


def _correr_con(mod, *args: str) -> int:
    """Llama a `main()` con esos argumentos, sin tocar el `sys.argv` real."""
    viejo = sys.argv
    try:
        sys.argv = ["correr.py", *args]
        return mod.main()
    finally:
        sys.argv = viejo


# --------------------------------------------------------------------------- #
# El oneshot: ningún reporte reescribe a otro
# --------------------------------------------------------------------------- #

def test_el_reporte_que_ya_existe_no_se_pisa(correr, monkeypatch, capsys):
    """Regla (a) de `run_dir.py`, sobre un archivo: si existe, no arranca."""
    monkeypatch.setattr(correr, "utc_stamp", lambda: "20261114T000000Z")
    plantado = correr.INDICE / "REPORTE_mecanismo_20261114T000000Z.md"
    plantado.write_text("control plantado\n", encoding="utf-8")

    codigo = _correr_con(correr, "--momento", "pre_paper")

    assert codigo == 2, "la corrida tiene que no arrancar"
    assert plantado.read_text(encoding="utf-8") == "control plantado\n", \
        "el reporte anterior no se toca"
    assert "ya existe y no se pisa" in capsys.readouterr().err


def test_dos_corridas_seguidas_dejan_dos_reportes(correr, monkeypatch):
    """La otra mitad del criterio del paso 1.

    Lo que se mide son **los archivos**, no el código de salida: el código
    depende de qué encontraron las comparaciones, y eso cambia con cada paso que
    agrega una. Las comparaciones no se corren de verdad —`correr_una` queda en
    un no-op—, así que el test no depende de ninguna.

    *Corregido el 14 nov 2026, en la unidad 2.* Antes usaba `--momento pre_paper`
    porque ese momento no tenía **ninguna** comparación, y exigía código 0. El
    paso 7 le puso la comparación 7, que sin su fuente sale con 2, y el test
    falló sin que nada del paso 1 se hubiera roto. **Es la segunda vez en el día
    que un test mío se ata al número de comparaciones de hoy** (la primera fue
    `test_el_codigo_de_salida_encadena`), y es la misma lección: una aserción se
    ata a la corrida, no al estado de hoy.
    """
    sellos = iter(["20261114T000001Z", "20261114T000002Z"])
    monkeypatch.setattr(correr, "utc_stamp", lambda: next(sellos))

    def no_op(c):
        c.codigo, c.salida, c.segundos = 0, "", 0.0

    monkeypatch.setattr(correr, "correr_una", no_op)
    _correr_con(correr, "--momento", "todas")
    _correr_con(correr, "--momento", "todas")

    reportes = sorted(p.name for p in correr.INDICE.glob("REPORTE_mecanismo_*.md"))
    assert reportes == ["REPORTE_mecanismo_20261114T000001Z.md",
                        "REPORTE_mecanismo_20261114T000002Z.md"]


def test_el_mensaje_no_se_cae_si_el_destino_esta_afuera_del_repo(correr):
    """`corta()` existe porque `relative_to()` levanta `ValueError` afuera.

    Lo encontró el control plantado del paso 1, que apunta `INDICE` al
    scratchpad: el mensaje del oneshot se caía con un traceback en lugar de
    decir cuál era el archivo.
    """
    assert correr.corta(RAIZ / "docs" / "indice") == "docs/indice"
    assert correr.corta(Path("/tmp/afuera/x.md")) == "/tmp/afuera/x.md"


# --------------------------------------------------------------------------- #
# Las doce comparaciones, declaradas
# --------------------------------------------------------------------------- #

def test_las_doce_comparaciones_de_la_seccion_5_estan_declaradas(correr):
    todas = correr.comparaciones()
    assert [c.numero for c in todas] == list(range(1, 13))


def test_la_que_no_tiene_script_dice_por_que(correr):
    """Una comparación sin script y sin razón sería una ausencia muda."""
    for c in correr.comparaciones():
        if c.cmd is None:
            assert c.razon.strip(), f"la comparación {c.numero} no dice por qué falta"
        else:
            assert c.cmd[0] == "python3"
            assert (RAIZ / c.cmd[1]).exists(), f"{c.cmd[1]} no existe"


def test_cada_comparacion_declara_al_menos_un_momento(correr):
    for c in correr.comparaciones():
        assert c.momentos, f"la comparación {c.numero} no dice cuándo corre"
        for m in c.momentos:
            assert m in correr.MOMENTOS


# --------------------------------------------------------------------------- #
# El reporte: qué no miró, y sin veredicto
# --------------------------------------------------------------------------- #

def test_el_reporte_lista_lo_que_no_miro(correr):
    todas = correr.comparaciones()
    elegidas = [c for c in todas if c.cmd and "pre_push" in c.momentos]
    texto = correr.escribir_reporte(elegidas, todas, "pre_push",
                                    "20261114T000003Z", "abc1234")

    for c in todas:
        if c.cmd is None:
            assert f"- **{c.numero}**" in texto, \
                f"la {c.numero} falta y el reporte no lo dice"
    assert "Todavía no existen como script" in texto
    assert "la grieta del diseño" in texto


def test_el_reporte_no_lleva_veredicto_global(correr):
    todas = correr.comparaciones()
    texto = correr.escribir_reporte([], todas, "pre_paper",
                                    "20261114T000004Z", "abc1234")
    assert "## Revisé" in texto
    assert "## Encontré" in texto
    assert "## No pude revisar" in texto
    bajo = texto.lower()
    for palabra in ("todo en orden", "verificado", "en verde", "sin problemas"):
        assert palabra not in bajo, f"el reporte no da un veredicto: {palabra!r}"


def test_una_corrida_limpia_no_dice_que_el_repo_este_bien(correr):
    """La frase importa: 0 hallazgos es 0 hallazgos de **estas** comparaciones."""
    texto = correr.escribir_reporte([], correr.comparaciones(), "pre_paper",
                                    "20261114T000005Z", "abc1234")
    assert "Eso no dice que el repo esté bien" in texto


# --------------------------------------------------------------------------- #
# Los códigos de salida
# --------------------------------------------------------------------------- #

@pytest.mark.parametrize("codigos, esperado", [
    ([0, 0], 0),
    ([0, 1], 1),
    ([1, 1], 1),
    ([0, 3], 2),
    ([1, 124], 2),
])
def test_el_codigo_de_salida_encadena(correr, monkeypatch, codigos, esperado):
    """0 nada · 1 encontró algo · 2 no se pudo revisar.

    Los códigos se van consumiendo en orden y lo que sobra sale **0**: así el
    test no se cae cada vez que una comparación nueva entra a `pre_push`. Lo
    medí el 14 nov 2026, cuando el paso 3 agregó la comparación 9 y la lista de
    dos códigos se quedó corta: cinco casos fallaron por `StopIteration`.
    """
    monkeypatch.setattr(correr, "utc_stamp", lambda: "20261114T000006Z")
    falsas = iter(codigos)

    def correr_una_falsa(c):
        c.codigo = next(falsas, 0)
        c.salida = f"salida falsa de la {c.numero}"
        c.segundos = 0.0

    monkeypatch.setattr(correr, "correr_una", correr_una_falsa)
    assert _correr_con(correr, "--momento", "pre_push") == esperado


def test_solo_con_un_numero_que_no_existe_sale_con_2(correr, capsys):
    assert _correr_con(correr, "--solo", "99") == 2
    assert "no existe la comparación" in capsys.readouterr().err


def test_sin_reporte_no_escribe_nada(correr, monkeypatch):
    monkeypatch.setattr(correr, "utc_stamp", lambda: "20261114T000007Z")
    _correr_con(correr, "--momento", "pre_paper", "--sin-reporte")
    assert list(correr.INDICE.glob("*.md")) == []
