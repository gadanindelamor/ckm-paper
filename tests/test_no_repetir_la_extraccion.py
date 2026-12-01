"""
test_no_repetir_la_extraccion.py — el reuso no cambia ni un bit

Texto para Code 24, punto 4a (delamor, 4 nov: *"no repetir lo ya obtenido en
las mismas circunstancias"*). `candidate_W()` y `_rebuild()` hacían la
extracción entera **dos veces** —el canal calibra sobre la candidata y después
instala—, y el propio docstring de `candidate_W` lo venía declarando.

**Lo que estos tests observan:** que la W y los nodos sean **bit a bit** los de
antes del reuso, y que el reuso **ocurra** (si no ocurriera, la igualdad sería
trivial y el test diría "verde" sin haber probado nada).

**Los controles:** cada circunstancia de la clave se cambia de a una y se
verifica que **recalcula**. Son cuatro: los textos, la declaración de
extracción, la selección anterior y `force_w_pos`. Sin estos controles, un
cache que nunca invalida pasaría los tests de igualdad.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "services"))
from corpus_service import CorpusService                        # noqa: E402

TEXTS = [
    "gun control reduces violence and saves lives",
    "the second amendment protects the right to bear arms",
    "background checks prevent criminals from buying weapons",
    "assault weapons bans reduce mass shootings",
    "gun rights are constitutional rights not subject to restriction",
    "mental health is the real cause of gun violence",
    "armed citizens deter crime and protect communities",
]


def _corpus(tmp_path, nombre="c", **kw):
    c = CorpusService(storage_path=str(tmp_path / f"{nombre}.json"),
                      min_texts=5, top_k=10, **kw)
    c.ingest(TEXTS)
    return c


def test_la_W_y_los_nodos_son_bit_a_bit_con_y_sin_reuso(tmp_path) -> None:
    """
    El test que pide el texto. **Sin reuso** se fuerza vaciando el cache antes
    de cada llamada, que es exactamente lo que pasaba antes del punto 4a.
    """
    c = _corpus(tmp_path)

    c._compute_cache = None
    nodos_sin, W_sin, _ = c._compute()
    c._compute_cache = None
    nodos_sin_2, W_sin_2, _ = c._compute()
    # determinismo, que es la premisa de todo esto
    assert nodos_sin == nodos_sin_2
    assert W_sin.tobytes() == W_sin_2.tobytes(), "dos extracciones, misma W"

    # con reuso: la segunda sale del cache
    c._compute_cache = None
    antes = (c._compute_calculos, c._compute_reusos)
    nodos_a, W_a, _ = c._compute()
    nodos_b, W_b, _ = c._compute()
    assert (c._compute_calculos, c._compute_reusos) == (antes[0] + 1,
                                                        antes[1] + 1), (
        "la segunda llamada tenía que reusar; si calculó, la igualdad de abajo "
        "no prueba nada")
    assert nodos_a == nodos_b == nodos_sin
    assert W_a.tobytes() == W_b.tobytes() == W_sin.tobytes()


def test_candidate_W_y_rebuild_no_extraen_dos_veces(tmp_path) -> None:
    """
    El caso real: el canal calibra sobre la candidata y después instala.

    Y lo instalado es **bit a bit** lo que se calibró.
    """
    c = _corpus(tmp_path)
    c._compute_cache = None
    c._compute_calculos = c._compute_reusos = 0

    candidata = c.candidate_W()
    c._rebuild()

    assert c._compute_calculos == 1, "una sola extracción para las dos"
    assert c._compute_reusos == 1
    assert c.get_W().tobytes() == candidata.tobytes(), (
        "la W instalada es la que se calibró, bit a bit")


def test_la_copia_que_vuelve_no_comparte_el_array_con_el_cache(tmp_path) -> None:
    """
    Control de aliasing: `_rebuild` instala lo que vuelve de `_compute`. Si eso
    fuera el array del cache, tocar la W viva envenenaría el cache.
    """
    c = _corpus(tmp_path)
    c._compute_cache = None
    _, W1, _ = c._compute()
    W1[0, 1] = 12345.0            # alguien toca lo que recibió
    _, W2, _ = c._compute()       # sale del cache
    assert W2[0, 1] != 12345.0, "el cache quedó contaminado"


# ── los cuatro controles de invalidación ────────────────────────────────────

def test_recalcula_si_cambian_los_textos(tmp_path) -> None:
    c = _corpus(tmp_path)
    c._compute()
    antes = c._compute_calculos
    c._texts = list(c._texts) + ["a brand new sentence about rivers and dams"]
    c._compute()
    assert c._compute_calculos == antes + 1


def test_recalcula_si_cambia_la_declaracion_de_extraccion(tmp_path) -> None:
    c = _corpus(tmp_path)
    c._compute()
    antes = c._compute_calculos
    sha_antes = c._sha_declaracion(c.declaracion_extraccion())
    # La declaración sale del **extractor** (`_extractor.declaracion()`), no de
    # un atributo del corpus: `top_k` vive ahí. Se cambia donde vive.
    c._extractor.top_k = 7
    assert c._sha_declaracion(c.declaracion_extraccion()) != sha_antes, (
        "si el sha no se movió, este test no prueba la invalidación")
    c._compute()
    assert c._compute_calculos == antes + 1


def test_recalcula_si_cambia_la_seleccion_anterior(tmp_path) -> None:
    """
    La selección anterior resuelve los empates del borde del `top_k`: dos
    corridas con los mismos textos y distinta selección anterior pueden dar
    nodos distintos (`TASK_desempate_seleccion_nodos_v1`).
    """
    c = _corpus(tmp_path)
    c._compute()
    antes = c._compute_calculos
    c._nodes = ["otra", "seleccion", "anterior"]
    c._compute()
    assert c._compute_calculos == antes + 1


def test_recalcula_si_cambia_force_w_pos(tmp_path) -> None:
    c = _corpus(tmp_path)
    c._compute()
    antes = c._compute_calculos
    c._force_w_pos = True             # cambia el ruteo por signo
    c._compute()
    assert c._compute_calculos == antes + 1


def test_sin_nodos_tambien_se_guarda(tmp_path) -> None:
    """
    "Estas circunstancias no dan nodos" **también** es algo obtenido: no se
    repite una extracción que ya falló.
    """
    c = CorpusService(storage_path=str(tmp_path / "vacio.json"),
                      min_texts=1, top_k=10)
    c._texts = ["the", "of and"]      # sólo stopwords: la extracción no da nodos
    c._nodes = []
    c._compute_cache = None
    c._compute_calculos = c._compute_reusos = 0
    assert c._compute() is None
    assert c._compute() is None
    assert c._compute_reusos == 1, "la segunda tenía que salir del cache"


def test_la_clave_dice_cuales_son_las_circunstancias(tmp_path) -> None:
    """La clave es explícita y son cuatro cosas, no un hash opaco."""
    c = _corpus(tmp_path)
    clave = c._clave_de_las_circunstancias()
    assert len(clave) == 4
    assert clave[0] == tuple(c._texts)
    assert isinstance(clave[1], str) and len(clave[1]) == 64   # sha256 hex
    assert clave[2] == tuple(c._nodes or ())
    assert clave[3] is False
