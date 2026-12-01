"""
test_corpus_medido_no_medido.py — la condición de "no medido" de P23

Punto 3 del texto 31 v2 (11 nov 2026). `textos_del_corpus_medido()`, en
`tests/test_seleccionar_contra_la_relajacion.py`, decide si los tres tests de
la relajación corren o reportan **no medido**.

**La condición es "no es el corpus que se midió", no "falta el archivo"**, y
ésa es toda la diferencia: el 9 nov 2026 los dos archivos **siguieron
existiendo** y cambiaron de contenido —de 40 textos a 100—, así que una guarda
por existencia los dejó correr sobre un insumo que no era el suyo. Eso fue P23.

Lo que se mide acá, con corpus sintéticos chicos en `tmp_path` y **sin tocar
`process/`**:

- con **40** textos, el helper devuelve los textos y el test corre;
- con **100**, se saltea, y el motivo dice cuántos encontró y cuántos esperaba;
- sin archivo, se saltea con el otro motivo;
- y la **mutación**: si la condición volviera a ser sólo la existencia, el
  corpus de 100 pasaría de largo. Es lo que ata el skip a la comparación de
  tamaño y no a cualquier otra cosa.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from test_seleccionar_contra_la_relajacion import (
    LO_MEDIDO_EL_13_OCT,
    TEXTOS_MEDIDOS,
    textos_del_corpus_medido,
)


def _corpus(destino: Path, n: int) -> Path:
    """Un `corpus_state.json` sintético con `n` textos. Nada de `process/`."""
    destino.write_text(json.dumps({
        "texts": [f"texto sintetico numero {i}" for i in range(n)],
        "nodes": ["alfa", "beta"],
    }), encoding="utf-8")
    return destino


def test_con_el_corpus_que_se_midio_el_test_corre(tmp_path):
    """**El control positivo del camino que corre:** 40 textos, no se saltea."""
    ruta = _corpus(tmp_path / "armstrong_sintetico.json", TEXTOS_MEDIDOS)

    textos = textos_del_corpus_medido(ruta)

    assert len(textos) == TEXTOS_MEDIDOS
    assert textos[0] == "texto sintetico numero 0"


def test_con_otro_corpus_reporta_no_medido(tmp_path):
    """
    100 textos —el tamaño que dejó la corrida del 9 nov— y el test no corre.

    El motivo tiene que decir **las dos cantidades**: un "no medido" que no
    dice qué encontró obliga a ir a mirar el archivo.
    """
    ruta = _corpus(tmp_path / "armstrong_sintetico.json", 100)

    with pytest.raises(BaseException) as e:
        textos_del_corpus_medido(ruta)

    assert e.typename == "Skipped", f"no fue un skip: {e.typename}"
    motivo = str(e.value)
    assert "NO MEDIDO" in motivo
    assert "100 textos" in motivo
    assert f"midió sobre {TEXTOS_MEDIDOS}" in motivo
    assert "P23" in motivo
    # Y lo medido el 13 oct viaja en el motivo: el skip no borra el resultado.
    assert LO_MEDIDO_EL_13_OCT in motivo


@pytest.mark.parametrize("n", [0, 1, 39, 41, 100])
def test_cualquier_tamano_que_no_sea_el_medido_reporta_no_medido(tmp_path, n):
    """
    No es *"100 textos"*: es **cualquier cosa que no sea 40**. Un corpus de 39
    o de 41 tampoco es el que se midió.
    """
    ruta = _corpus(tmp_path / f"corpus_{n}.json", n)
    with pytest.raises(BaseException) as e:
        textos_del_corpus_medido(ruta)
    assert e.typename == "Skipped"
    assert f"tiene {n} textos" in str(e.value)


def test_sin_archivo_reporta_no_medido_con_el_otro_motivo(tmp_path):
    """Los dos caminos de "no hay insumo" se distinguen en el motivo."""
    ruta = tmp_path / "no_existe.json"

    with pytest.raises(BaseException) as e:
        textos_del_corpus_medido(ruta)

    assert e.typename == "Skipped"
    assert "no está" in str(e.value)
    assert "P23" in str(e.value)


def test_los_textos_vacios_no_cuentan_para_el_tamano(tmp_path):
    """
    El helper cuenta los textos **no vacíos**, igual que los tests que lo usan
    —que filtran `if t and t.strip()` desde el 13 oct—. Un corpus de 40 reales
    más dos vacíos sigue siendo el corpus que se midió.
    """
    ruta = tmp_path / "con_vacios.json"
    ruta.write_text(json.dumps({
        "texts": ([f"t{i}" for i in range(TEXTOS_MEDIDOS)] + ["", "   "]),
        "nodes": [],
    }), encoding="utf-8")

    assert len(textos_del_corpus_medido(ruta)) == TEXTOS_MEDIDOS


def test_sin_la_comparacion_de_tamano_el_corpus_de_100_pasaria_de_largo(tmp_path):
    """
    **La mutación.** Si la guarda volviera a ser sólo la existencia del archivo
    —como era hasta el 11 nov 2026—, un corpus de 100 textos pasaría de largo y
    el test correría sobre un insumo que no es el suyo.

    Es lo que le da valor a `test_con_otro_corpus_reporta_no_medido`: ata su
    skip a la comparación de tamaño. Y es, literalmente, lo que pasó entre el 9
    y el 11 nov, cuando los seis tests fallaron.
    """
    ruta = _corpus(tmp_path / "armstrong_sintetico.json", 100)

    def guarda_vieja(r: Path) -> list[str]:
        """La de antes del 11 nov 2026: sólo mira si el archivo está."""
        if not r.exists():
            pytest.skip(f"corpus registrado ausente (no trackeado): {r.name}")
        return [t for t in json.loads(r.read_text())["texts"] if t and t.strip()]

    # La vieja no se queja y devuelve 100 textos...
    assert len(guarda_vieja(ruta)) == 100
    # ...y la de hoy se niega.
    with pytest.raises(BaseException) as e:
        textos_del_corpus_medido(ruta)
    assert e.typename == "Skipped"
