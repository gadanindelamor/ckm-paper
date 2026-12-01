"""
test_build_backend.py — el backend declarado tiene que existir (`P37`)

**De dónde sale:** la prueba en frío del paso 10 de `TASK_mecanismo_v1` (14 nov
2026). `pyproject.toml` declaraba
`build-backend = "setuptools.backends.legacy:build"`, y **ese módulo no
existe**: con setuptools 82.0.1, `setuptools.build_meta` existe y
`setuptools.backends` no. Consecuencia medida: **el repo no se podía instalar
desde un clon limpio**, y `ckm` no estaba instalado en ningún entorno — todo
corría desde el árbol de fuentes, con los `sys.path.insert` que están por todas
partes. `P37`, respondida por Opus: *"sí, corregilo… con un test que lea el
backend declarado y verifique que el módulo existe (sin instalar nada)"*.

**Qué mide, y a qué costo:** lee `[build-system]` de `pyproject.toml` e importa
el módulo del backend. **No instala nada y no construye nada**: la instalación
de verdad la mide `tools/mecanismo/prueba_en_frio.py --con-instalar`, que arma un
`venv` y hace `pip install .` en un clon.

**Lo que NO mide (M.M.):** que el paquete **se construya** —eso es la prueba en
frío—; que las versiones de `requires` alcancen; y la advertencia de deprecación
del campo `license`, que quedó **registrada y sin tocar** (Opus, 14 nov):

    SetuptoolsDeprecationWarning: project.license as a TOML table is deprecated

Eso se decide cuando se decida, y no acá.
"""

from __future__ import annotations

import importlib
import tomllib
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def build_system() -> dict:
    datos = tomllib.loads((RAIZ / "pyproject.toml").read_text(encoding="utf-8"))
    return datos["build-system"]


def test_el_backend_declarado_resuelve_entero(build_system):
    """Si esto falla, el repo no se puede instalar desde un clon limpio.

    Resuelve **las dos partes** cuando el backend se escribe `modulo:objeto`, y
    sólo el módulo cuando no lleva objeto — que es la forma de hoy
    (`setuptools.build_meta`). Van juntas en un test y no en dos con un `skip`:
    un `skip` entraría al conteo de "no medidos" de la suite, que es un número
    que el proyecto mira, y acá no hay nada sin medir.
    """
    backend = build_system["build-backend"]
    modulo, _, objeto = backend.partition(":")
    mod = importlib.import_module(modulo)
    if objeto:
        assert hasattr(mod, objeto), f"{modulo} no tiene {objeto}"


def test_el_backend_declara_sus_requires(build_system):
    assert build_system.get("requires"), \
        "sin `requires`, pip no sabe qué necesita para construir"
    assert any("setuptools" in r for r in build_system["requires"])


def test_el_backend_expone_lo_que_pip_le_pide(build_system):
    """Los dos hooks que pip llama primero, PEP 517.

    Es lo que falló en frío: pip pidió `get_requires_for_build_wheel` y el
    backend no se pudo importar siquiera.
    """
    modulo = build_system["build-backend"].split(":")[0]
    mod = importlib.import_module(modulo)
    for hook in ("get_requires_for_build_wheel", "build_wheel"):
        assert hasattr(mod, hook), f"{modulo} no expone {hook}"
