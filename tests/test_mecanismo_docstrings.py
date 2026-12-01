"""
test_mecanismo_docstrings.py — el paso 8 de `TASK_mecanismo_v1`

La **comparación 5** de `docs/tasks/MECANISMO_texto34.md` §5:
`tools/verify/verificar_docstring_comportamiento.py`, lo que un docstring
**afirma del comportamiento** contra el AST de su función.

**El criterio de cierre del paso 8 tiene dos mitades**, y cada una tiene su test:

1. **encuentra un docstring plantado** — las cuatro clases medibles;
2. **separa el `None` de un parámetro del de un retorno**, que es el falso
   positivo del texto 28 (7 nov 2026: 11 de 20 en rutas, y el `None` de un
   parámetro contado como retorno).

Y los cinco falsos positivos que la construcción encontró el 14 nov 2026, uno
por test, porque cada uno es una clase y no un caso:

| lo que marcaba mal | por qué |
|---|---|
| `n_eff_vertical` **queda** en `None` | `da` sin límite de palabra matcheaba dentro de "queda" |
| `` `_compute()` devuelve `None` `` | la afirmación es de **otra** función |
| `wrapped_agent devuelve None` | hay **otro sujeto** delante del verbo |
| *"decía «None si no hay COCO»"* | el docstring **cita** su propia corrección (NEWTON) |
| `sigma_prompt.copy()` con "no persiste" | `copy` suelto no escribe; y la afirmación era **condicional** |

**Lo que NO se mide (M.M.):** el "por qué" de un docstring; lo que hace una
función llamada; y si un docstring **debería** afirmar algo. Un docstring sin
afirmación medible no es un hallazgo.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def vd():
    ruta = RAIZ / "tools" / "verify" / "verificar_docstring_comportamiento.py"
    spec = importlib.util.spec_from_file_location("verificar_docstrings_t", ruta)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verificar_docstrings_t"] = mod
    spec.loader.exec_module(mod)
    return mod


def _py(tmp_path: Path, cuerpo: str) -> Path:
    p = tmp_path / "plantado.py"
    p.write_text("from pathlib import Path\n"
                 "from typing import Optional\n\n\n" + cuerpo, encoding="utf-8")
    return p


# ───────────────────────────────────────────────────────────────────────────
# (1) las cuatro clases plantadas
# ───────────────────────────────────────────────────────────────────────────

def test_dice_que_devuelve_none_y_la_anotacion_no_lo_admite(vd, tmp_path):
    p = _py(tmp_path, 'def f() -> dict:\n'
                      '    """Devuelve `None` si no hay nada."""\n'
                      '    return {"hay": False}\n')
    d, _, _, _ = vd.revisar(p)
    assert len(d) == 1 and "-> dict" in d[0]


def test_dice_que_nunca_devuelve_none_y_lo_devuelve(vd, tmp_path):
    p = _py(tmp_path, 'def f() -> Optional[dict]:\n'
                      '    """Nunca devuelve `None`."""\n'
                      '    return None\n')
    d, _, _, _ = vd.revisar(p)
    assert len(d) == 1 and "return None" in d[0]


def test_dice_que_no_escribe_y_escribe(vd, tmp_path):
    p = _py(tmp_path, 'def f(destino: Path) -> int:\n'
                      '    """No escribe nada."""\n'
                      '    destino.write_text("pero escribe")\n'
                      '    return 1\n')
    d, _, _, _ = vd.revisar(p)
    assert len(d) == 1 and "write_text" in d[0]


def test_se_declara_pura_y_muta(vd, tmp_path):
    p = _py(tmp_path, 'def f(self) -> int:\n'
                      '    """Función pura: no muta nada."""\n'
                      '    self._cache = 1\n'
                      '    return self._cache\n')
    d, _, _, _ = vd.revisar(p)
    assert len(d) == 1 and "_cache" in d[0]


def test_una_afirmacion_que_se_sostiene_no_es_un_hallazgo(vd, tmp_path):
    p = _py(tmp_path, 'def f() -> Optional[dict]:\n'
                      '    """Devuelve `None` cuando no hay COCO."""\n'
                      '    return None\n')
    d, al_dia, _, _ = vd.revisar(p)
    assert d == [] and al_dia == 1


# ───────────────────────────────────────────────────────────────────────────
# (2) la separación que pide el criterio: el None de un parámetro
# ───────────────────────────────────────────────────────────────────────────

def test_el_none_de_un_parametro_no_es_el_del_retorno(vd, tmp_path):
    """El falso positivo del texto 28, que este paso existe para no repetir."""
    p = _py(tmp_path,
            'def f(clock=None) -> dict:\n'
            '    """Arma el panel.\n\n'
            '    Si `clock` es `None`, usa el reloj del canal. El parámetro\n'
            '    `clock` vale `None` cuando nadie lo pasa.\n'
            '    """\n'
            '    return {"clock": clock}\n')
    d, _, sin_afirmacion, _ = vd.revisar(p)
    assert d == [], f"no es una afirmación de retorno: {d}"
    assert sin_afirmacion == 1


# ───────────────────────────────────────────────────────────────────────────
# Los cinco falsos positivos de la construcción, uno por clase
# ───────────────────────────────────────────────────────────────────────────

def test_queda_en_none_no_es_devuelve_none(vd, tmp_path):
    """`da` sin límite de palabra matcheaba dentro de «queda»."""
    p = _py(tmp_path, 'def f() -> dict:\n'
                      '    """Arma el panel.\n\n'
                      '    `n_eff_vertical` queda en `None`, no en cero.\n'
                      '    """\n'
                      '    return {}\n')
    assert vd.revisar(p)[0] == []


def test_una_afirmacion_sobre_otra_funcion_no_es_propia(vd, tmp_path):
    p = _py(tmp_path, 'def f() -> bool:\n'
                      '    """Instala la W.\n\n'
                      '    Cuando `_compute()` devuelve `None` no instala nada.\n'
                      '    """\n'
                      '    return True\n')
    assert vd.revisar(p)[0] == []


def test_otro_sujeto_delante_del_verbo_no_es_esta_funcion(vd, tmp_path):
    p = _py(tmp_path, 'def f() -> dict:\n'
                      '    """Construye el agente; wrapped_agent devuelve None."""\n'
                      '    return {}\n')
    assert vd.revisar(p)[0] == []


def test_un_docstring_que_cita_su_correccion_no_afirma(vd, tmp_path):
    """NEWTON: los docstrings de este repo llevan su historia adentro."""
    p = _py(tmp_path, 'def f() -> dict:\n'
                      '    """Arma el panel.\n\n'
                      '    Corregido: decía "devuelve `None` si no hay COCO".\n'
                      '    """\n'
                      '    return {}\n')
    assert vd.revisar(p)[0] == []


def test_copy_suelto_no_escribe_y_una_condicional_no_afirma(vd, tmp_path):
    p = _py(tmp_path, 'def f(sigma) -> dict:\n'
                      '    """Evalúa.\n\n'
                      '    Con el corpus en acumulación no persiste línea.\n'
                      '    """\n'
                      '    return {"s": sigma.copy()}\n')
    assert vd.revisar(p)[0] == []


def test_shutil_copy_si_escribe(vd, tmp_path):
    """La otra punta: calificado por su módulo, `copy` sí toca el disco."""
    p = tmp_path / "con_shutil.py"
    p.write_text('import shutil\n\n\n'
                 'def f(a, b) -> int:\n'
                 '    """No escribe nada."""\n'
                 '    shutil.copy(a, b)\n'
                 '    return 1\n', encoding="utf-8")
    d, _, _, _ = vd.revisar(p)
    assert len(d) == 1 and "shutil.copy" in d[0]


def test_sin_anotacion_de_retorno_no_se_decide(vd, tmp_path):
    """"Poder devolver None" es de la corrida, no del AST."""
    p = _py(tmp_path, 'def f():\n'
                      '    """Devuelve `None` si no hay nada."""\n'
                      '    return {"hay": False}\n')
    d, _, _, no_decido = vd.revisar(p)
    assert d == [] and no_decido == 1


def test_una_funcion_anidada_que_escribe_no_marca_a_la_de_afuera(vd, tmp_path):
    p = _py(tmp_path, 'def f(destino: Path) -> int:\n'
                      '    """No escribe nada."""\n'
                      '    def interna():\n'
                      '        destino.write_text("x")\n'
                      '    return 1\n')
    assert vd.revisar(p)[0] == []


# ───────────────────────────────────────────────────────────────────────────
# El repo de hoy
# ───────────────────────────────────────────────────────────────────────────

def test_hoy_ningun_docstring_del_instrumento_contradice_su_codigo(vd, capsys):
    """El estado medido al cerrar el paso 8: 0 divergencias.

    Si esto falla, un docstring de `services/`, `iap_chatroom/` o `tools/`
    afirma del comportamiento algo que su función no hace. No es un fallo del
    script: es lo que el script existe para decir.
    """
    paths = []
    for d in vd.POR_DEFECTO:
        paths += [p for p in sorted((RAIZ / d).rglob("*.py"))
                  if "/tests/" not in str(p) and "__pycache__" not in str(p)]
    assert paths, "el fixture necesita archivos"
    assert vd.verificar(paths) == 0, capsys.readouterr().out
