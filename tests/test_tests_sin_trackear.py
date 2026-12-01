"""
test_tests_sin_trackear.py — el paso 3 de `TASK_mecanismo_v1`

La **comparación 9** de `docs/tasks/MECANISMO_texto34.md` §5:
`tools/verify/verificar_tests_sin_trackear.py`, qué test **lee** un archivo que
no está trackeado. Es `P23` del otro lado: no el que escribe, el que depende.

Lo que se mide:

| qué | por qué está acá |
|---|---|
| un test que lee algo **sin trackear** se encuentra | es el control plantado del paso 3 |
| un test que lee algo **trackeado** no es un hallazgo | sin esto, el script "encuentra" siempre |
| una **carpeta** trackeada no es un hallazgo | `git ls-files` lista archivos y nunca carpetas; los 6 "hallazgos" de la primera corrida eran eso |
| un literal **ausente** se lista y no se cuenta | casi siempre es un nombre que el test arma en la corrida |
| un literal dentro de una **escritura** no es de acá | la suite ya tiene su guarda en `tests/conftest.py` |
| **hoy `tests/` da cero** | es el criterio de cierre del paso 3 (MECANISMO §11) |

**Una cosa que el paso 3 encontró de sí mismo:** la primera versión de este
archivo escribía `".git/config"` como literal, y el script **encontró su propio
control** — un SIN_TRACKEAR en `tests/`. Las rutas del control se arman por
`"/".join(...)`, así el literal vive sólo en el archivo plantado, que está en
`tmp_path`.

**Lo que NO se mide (M.M.):** lo que el test arma en tiempo de corrida, que no
es un literal y por eso el script no lo ve. Esa es la grieta, y está en su
docstring.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def vt():
    ruta = RAIZ / "tools" / "verify" / "verificar_tests_sin_trackear.py"
    spec = importlib.util.spec_from_file_location("verificar_tests_sin_trackear_t",
                                                  ruta)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verificar_tests_sin_trackear_t"] = mod
    spec.loader.exec_module(mod)
    return mod


# La ruta del control se **arma**, no se escribe: si `".git/config"` apareciera
# como literal en este archivo, el propio control sería un SIN_TRACKEAR de la
# suite. Lo medí el 14 nov 2026, escribiéndolo literal: el script encontró su
# propio control. El literal tiene que vivir en el archivo plantado, que está en
# `tmp_path` y no en `tests/`.
SIN_TRACKEAR = "/".join([".git", "config"])
TRACKEADO = "/".join(["readme", "CONVENTIONS.md"])
CARPETA = "/".join(["docs", "opus"])


def _plantar(tmp_path: Path, cuerpo: str) -> Path:
    p = tmp_path / "test_plantado.py"
    p.write_text("from pathlib import Path\n\n\n" + cuerpo, encoding="utf-8")
    return p


# --------------------------------------------------------------------------- #
# El control plantado
# --------------------------------------------------------------------------- #

def test_encuentra_el_test_que_lee_algo_sin_trackear(vt, tmp_path, capsys):
    """`.git/config` existe en cualquier clon y git nunca lo trackea."""
    plantado = _plantar(tmp_path, 'def test_x():\n'
                                  f'    Path("{SIN_TRACKEAR}").read_text()\n')
    assert vt.verificar([plantado]) == 1
    salida = capsys.readouterr().out
    assert "SIN_TRACKEAR" in salida
    assert SIN_TRACKEAR in salida
    assert "clon limpio" in salida, "tiene que decir por qué importa"


def test_leer_algo_trackeado_no_es_un_hallazgo(vt, tmp_path):
    plantado = _plantar(tmp_path, 'def test_x():\n'
                                  f'    Path("{TRACKEADO}").read_text()\n')
    assert vt.verificar([plantado]) == 0


def test_una_carpeta_con_algo_trackeado_adentro_no_es_un_hallazgo(vt, tmp_path):
    """El falso positivo de la primera corrida: `git ls-files` no lista carpetas."""
    plantado = _plantar(tmp_path, 'def test_x():\n'
                                  f'    assert Path("{CARPETA}").is_dir()\n')
    assert vt.verificar([plantado]) == 0


def test_un_literal_que_no_existe_se_lista_y_no_se_cuenta(vt, tmp_path, capsys):
    plantado = _plantar(tmp_path, 'def test_x(tmp_path):\n'
                                  '    (tmp_path / "no_existe_nunca.json").read_text()\n')
    assert vt.verificar([plantado], mostrar_ausentes=True) == 0
    assert "no_existe_nunca.json" in capsys.readouterr().out


def test_el_literal_de_una_escritura_no_es_de_este_script(vt, tmp_path, capsys):
    plantado = _plantar(tmp_path, 'def test_x():\n'
                                  f'    Path("{SIN_TRACKEAR}").write_text("x")\n')
    assert vt.verificar([plantado]) == 0
    assert "1 de escritura" in capsys.readouterr().out


# --------------------------------------------------------------------------- #
# El criterio de cierre del paso 3
# --------------------------------------------------------------------------- #

def test_hoy_la_suite_no_depende_de_nada_sin_trackear(vt, capsys):
    """El criterio de cierre: *0 hallazgos reales en `tests/`*.

    Si este test falla, un test de la suite empezó a depender de un archivo que
    no está en git: pasa acá y no pasa en un clon limpio. Eso es `P23`.
    """
    paths = sorted((RAIZ / "tests").rglob("test_*.py"))
    paths += [RAIZ / "tests" / "conftest.py"]
    assert vt.verificar(paths) == 0, capsys.readouterr().out
