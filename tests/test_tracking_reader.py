"""La GUI de seguimiento lee y **no escribe**, y dice lo que no puede leer.

Tres cosas se observan acá, y son las tres que la TASK pide
(`docs/tasks/TASK_tracking_gui_v1.md`, "Cómo se cierra"):

1. leer una corrida deja la carpeta **byte por byte igual** —y también sus
   `mtime`: un lector que "sólo lee" no puede tocar la fecha de nada—;
2. una clave que no está en la traza se muestra como **ausencia**, no como
   cero, y una que está y vale `None` se cuenta aparte: no son lo mismo;
3. el modo en vivo **tolera un archivo a medio escribir**: la última línea
   cortada se cuenta y se saltea, y lo anterior se lee igual.

Escrito el 17 nov 2026 por Code (Opus 5).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pytest

from tracking import key_map
from tracking.charts import build_figure
from tracking.trace_reader import (
    MISSING,
    categorical_spans,
    count_by,
    get_path,
    numeric_series,
    read_run,
)

#: El vivo del 16 nov 2026. Está trackeado (13 archivos), así que el test se
#: ata a la corrida y no a una copia escrita a mano.
RUN = Path("process/serie2_caso0_20261116T034400Z")


def _fingerprint(folder: Path) -> dict[str, tuple[str, int]]:
    """Hash y `mtime_ns` de cada archivo: con esto, una escritura no pasa."""
    out = {}
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            out[str(path.relative_to(folder))] = (
                hashlib.sha256(path.read_bytes()).hexdigest(),
                path.stat().st_mtime_ns,
            )
    return out


def _small_run(tmp_path: Path, *, lines: int = 3) -> Path:
    """Una corrida chica, con la forma medida del vivo del 16 nov."""
    run = tmp_path / "run_copia"
    run.mkdir()
    records = []
    for t in range(lines):
        records.append(
            {
                "t": t,
                "device_id": "device_a",
                "panel": {
                    "N_eff": 3.0 + t,
                    "N_eff_simpson": 3.5 + t,
                    "N_eff0": 4.0,
                    "N_eff0_simpson": 4.5,
                    "D_ckm": 0.1 * t,
                    "D_masa_cuencas": 0.2,
                    "c_S": 0.01 * t,
                    "gatekeeper_c1": None,
                    "thermostat": {
                        "D_ckm": 0.1 * t,
                        "zone": "stable",
                        "frac_rec": 1.0,
                        "stop_applied": False,
                        "temp_signal": {"signal": "NOMINAL"},
                        "n_runs": 500,
                    },
                    "coco": {
                        "connected": True,
                        "triggers": 0,
                        "generation": 1,
                        "thresholds": {"D_CKM_THRESHOLD": 0.3, "FRAC_REC_MIN": 0.6},
                    },
                },
            }
        )
    (run / "monitor_trajectory.jsonl").write_text(
        "\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8"
    )
    return run


@pytest.mark.skipif(not RUN.is_dir(), reason="el vivo del 16 nov no está en este clon")
def test_tracking_reader_no_escribe_en_la_corrida():
    """Leer el vivo entero no cambia ni un byte ni un `mtime` de la carpeta."""
    antes = _fingerprint(RUN)
    trace = read_run(RUN)
    for chart in key_map.CHARTS:
        # Cerrar: `pyplot` retiene cada figura hasta que alguien la cierra, y
        # 17 por corrida llenan la consola de avisos. La GUI las cierra cuando
        # Gradio las serializa; acá se arman sólo para observarlas.
        plt.close(build_figure(chart, trace))
    despues = _fingerprint(RUN)
    assert antes == despues
    assert len(antes) == 13


@pytest.mark.skipif(not RUN.is_dir(), reason="el vivo del 16 nov no está en este clon")
def test_el_mapa_esta_atado_a_la_corrida_medida():
    """Cada `path` numérico del mapa existe en la traza que se midió.

    Si alguien agrega una serie inventada al mapa, o el instrumento deja de
    escribir una clave, este test lo encuentra: el mapa dice que lo midió.
    """
    trace = read_run(RUN)
    categoricas = {"decision", "device_id", "via", "motivo", "autores"}
    # Sólo los gráficos **medidos sobre esta corrida**: los que entraron el 17
    # nov se midieron sobre un panel posterior, y acá salen como ausencia a
    # propósito (lo observa el test de más abajo).
    for chart in [c for c in key_map.CHARTS if c.measured_on == key_map.RUN_16NOV]:
        for spec in chart.series + chart.bands + chart.marks:
            if spec.path.split(".")[-1] in categoricas:
                assert count_by(trace.records(spec.source), spec.path), spec.path
                continue
            data = numeric_series(
                trace.records(spec.source), spec.path, label=spec.label, x_key=chart.x_key
            )
            assert not data.absent, f"{chart.chart_id}: {spec.path} no está en la traza"


@pytest.mark.skipif(not RUN.is_dir(), reason="el vivo del 16 nov no está en este clon")
def test_los_nulos_registrados_siguen_siendo_nulos():
    """`REGISTERED_NULLS` no es una suposición: cada una vale `None` en todas."""
    trace = read_run(RUN)
    for spec in key_map.REGISTERED_NULLS:
        data = numeric_series(
            trace.records(spec.source), spec.path, label=spec.label
        )
        assert not data.absent, f"{spec.path} dejó de estar en la traza"
        assert not data.has_points, f"{spec.path} dejó de ser None"
        assert data.n_null == data.n_records


def test_una_clave_ausente_es_ausencia_y_no_cero(tmp_path):
    """Lo que no está no se dibuja como 0: se declara."""
    run = _small_run(tmp_path)
    trace = read_run(run)
    records = trace.records("monitor_trajectory.jsonl")

    ausente = numeric_series(records, "panel.no_existe", label="no existe")
    assert ausente.absent
    assert ausente.y == ()
    assert ausente.status == "no está en la traza"

    nulo = numeric_series(records, "panel.gatekeeper_c1", label="gatekeeper_c1")
    assert not nulo.absent  # está en la traza: el nulo lo escribió alguien
    assert nulo.y == ()
    assert nulo.n_null == nulo.n_records == 3
    assert "None" in nulo.status

    presente = numeric_series(records, "panel.N_eff", label="N_eff")
    assert not presente.absent and presente.y == (3.0, 4.0, 5.0)

    assert get_path({"a": {"b": None}}, "a.b") is None
    assert get_path({"a": {"b": None}}, "a.c") is MISSING


def test_un_grafico_sin_ninguna_serie_lo_dice(tmp_path):
    """Un gráfico cuyas claves no están queda en blanco, con la frase."""
    run = _small_run(tmp_path)
    trace = read_run(run)
    figura = build_figure(key_map.chart_by_id("cost"), trace)  # no hay call_filter_records
    textos = [t.get_text() for t in figura.axes[0].texts]
    plt.close(figura)
    assert "no está en la traza" in textos


def test_el_modo_en_vivo_tolera_un_archivo_a_medio_escribir(tmp_path):
    """La última línea cortada se cuenta y se saltea; lo anterior se lee."""
    run = _small_run(tmp_path, lines=3)
    archivo = run / "monitor_trajectory.jsonl"
    completo = archivo.read_text(encoding="utf-8")
    archivo.write_text(completo + '{"t": 3, "panel": {"N_ef', encoding="utf-8")

    trace = read_run(run)
    lectura = trace.files["monitor_trajectory.jsonl"]
    assert lectura.n_records == 3
    assert lectura.n_unreadable == 1
    assert trace.unreadable_lines == {"monitor_trajectory.jsonl": 1}

    data = numeric_series(trace.records("monitor_trajectory.jsonl"), "panel.N_eff",
                          label="N_eff")
    assert data.y == (3.0, 4.0, 5.0)
    # Y la figura se arma igual, sin esperar a que la corrida termine.
    figura = build_figure(key_map.chart_by_id("diversity"), trace)
    assert figura is not None
    plt.close(figura)


def test_un_json_a_medio_escribir_no_rompe_la_lectura(tmp_path):
    """Un `.json` cortado devuelve `MISSING`, no una excepción."""
    run = _small_run(tmp_path)
    (run / "corpus_state.json").write_text('{"texts": ["a", "b"', encoding="utf-8")
    trace = read_run(run)
    assert trace.documents["corpus_state.json"] is MISSING
    assert trace.documents["driver_log"] is MISSING


def test_las_franjas_salen_de_la_traza_y_no_se_inventan(tmp_path):
    """`categorical_spans` no rellena: sin la clave, no hay franja."""
    run = _small_run(tmp_path)
    trace = read_run(run)
    records = trace.records("monitor_trajectory.jsonl")
    spans = categorical_spans(records, "panel.thermostat.zone")
    assert spans == [(0.0, 3.0, "stable")]
    assert categorical_spans(records, "panel.thermostat.no_existe") == []


def test_las_parciales_no_son_ni_ausencia_ni_nulo_constante():
    """`PARTIAL_KEYS`: la clave está, vale `None` en parte y trae valor en el resto.

    Es la clase que la primera medición del mapa se comió, porque guardaba un
    solo tipo por clave y se quedaba con el primero que veía. Tres de las
    cuatro estaban declaradas como "None en todas".
    """
    if not RUN.is_dir():
        pytest.skip("el vivo del 16 nov no está en este clon")
    trace = read_run(RUN)
    for spec in key_map.PARTIAL_KEYS:
        data = numeric_series(trace.records(spec.source), spec.path, label=spec.label)
        assert not data.absent, f"{spec.path} no está en la traza"
        assert data.n_null > 0, f"{spec.path} dejó de tener nulos"
        tiene_valor = data.has_points or data.n_non_numeric > 0
        assert tiene_valor, f"{spec.path} es nulo en todos: va en REGISTERED_NULLS"
        assert data.n_null < data.n_records


def test_el_extra_de_tracking_declara_sus_dependencias():
    """La GUI declara Gradio y matplotlib en `pyproject.toml`, con su versión medida.

    La TASK decía que Gradio ya estaba declarado ahí, y no estaba: estaba en
    `iap_chatroom/requirements.txt`, que es el canal. Medido el 17 nov 2026.
    """
    texto = Path("pyproject.toml").read_text(encoding="utf-8")
    assert "tracking = [" in texto
    bloque = texto.split("tracking = [", 1)[1].split("]", 1)[0]
    assert "gradio~=6.20.0" in bloque
    assert "matplotlib" in bloque


def test_las_metricas_del_17_nov_estan_en_el_mapa_y_el_vivo_viejo_las_marca_ausentes():
    """La GUI muestra lo que entró el 17 nov, y lo que no estaba, como ausencia.

    El texto 37 pide que lo que entre al panel *"la GUI del texto 36 lo pueda
    mostrar"*. Los cinco gráficos nuevos leen claves que el vivo del 16 nov
    **no escribió** —esas evaluaciones son anteriores a las métricas—, así que
    sobre esa corrida salen como **ausencia**. Eso no es una falla del mapa:
    es el mapa diciendo la verdad sobre esa corrida.
    """
    if not RUN.is_dir():
        pytest.skip("el vivo del 16 nov no está en este clon")
    nuevos = ("field_w_only", "field_exactness", "basin_structure",
              "second_measure", "trace_ip")
    ids = {c.chart_id for c in key_map.CHARTS}
    assert set(nuevos) <= ids

    trace = read_run(RUN)
    for chart_id in nuevos:
        chart = key_map.chart_by_id(chart_id)
        ausentes = 0
        for spec in chart.series:
            data = numeric_series(trace.records(spec.source), spec.path,
                                  label=spec.label, x_key=chart.x_key)
            if data.absent:
                ausentes += 1
        if chart_id == "second_measure":
            # `panel.N_eff` sí está en el vivo del 16 nov: es la operativa
            assert ausentes == len(chart.series) - 1
        else:
            assert ausentes == len(chart.series), chart_id
        # y la figura se arma igual, diciendo que no están
        figura = build_figure(chart, trace)
        assert figura is not None
        plt.close(figura)


# ── la regla de disparo de COCO contra la traza ─────────────────────────────

def test_la_regla_de_coco_contra_el_vivo_del_16_nov():
    """6 disparos y 0 desacuerdos: la medición del 17 nov, ahora como comando.

    Ata el comando a una corrida registrada: si la regla del código cambia y
    deja de explicar esa traza, este test lo dice.
    """
    if not RUN.is_dir():
        pytest.skip("el vivo del 16 nov no está en este clon")
    from tracking.coco_rule import check_firing_rule

    registros = [json.loads(l) for l in
                 (RUN / "monitor_trajectory.jsonl").read_text().splitlines() if l.strip()]
    r = check_firing_rule(registros)
    assert r["n_evaluaciones"] == 42
    assert r["n_disparos"] == 6
    assert r["n_desacuerdos"] == 0
    assert r["n_sin_datos"] == 0
    assert [f["t"] for f in r["filas"] if f["disparo_registrado"]] == [4, 7, 12, 17, 18, 19]


def test_la_fuente_de_la_regla_se_verifica_no_se_supone():
    """La línea que dispara vive adentro de `observe()` y no se puede importar.

    Lo que sí se puede es leerla: si `services/coco.py` deja de decir
    `if zone in ("degrading", "deep")`, el chequeo lo nombra en vez de medir
    contra una regla que ya no existe.
    """
    from tracking.coco_rule import LINEA_FUENTE, verificar_fuente_de_la_regla

    r = verificar_fuente_de_la_regla()
    assert r["coincide"] is True and r["causa"] is None
    assert r["linea_esperada"] == LINEA_FUENTE


def test_un_desacuerdo_plantado_aparece():
    """Si la traza dice que no disparó donde la regla pide disparar, se ve."""
    from tracking.coco_rule import check_firing_rule

    def registro(t, D, fr, zona, disparo):
        return {"t": t, "panel": {
            "thermostat": {"D_ckm": D, "frac_rec": fr, "zone": zona,
                           "stop_applied": disparo},
            "coco": {"thresholds": {"D_CKM_THRESHOLD": 0.30, "FRAC_REC_MIN": 0.60}},
        }}

    # el primero está bien (estable, no dispara); el segundo cruza los dos
    # umbrales —zona `deep`— y la traza dice que no disparó
    r = check_firing_rule([registro(0, 0.1, 0.9, "stable", False),
                           registro(1, 0.5, 0.4, "stable", False)])
    assert r["n_desacuerdos"] == 1
    malo = r["desacuerdos"][0]
    assert malo["t"] == 1
    assert malo["zona_esperada"] == "deep" and malo["zona_registrada"] == "stable"
    assert malo["disparo_esperado"] is True and malo["disparo_registrado"] is False


def test_se_usan_los_umbrales_de_la_traza_y_no_los_de_hoy():
    """Un D_ckm de 0,35 es `deep` con umbral 0,30 y `stable` con 0,40.

    Es la diferencia entre medir la corrida y medir la configuración de hoy:
    los umbrales se recalibran, y la traza guarda los que regían entonces.
    """
    from tracking.coco_rule import check_firing_rule

    def con_umbral(u):
        return check_firing_rule([{"t": 0, "panel": {
            "thermostat": {"D_ckm": 0.35, "frac_rec": 0.40, "zone": "deep",
                           "stop_applied": True},
            "coco": {"thresholds": {"D_CKM_THRESHOLD": u, "FRAC_REC_MIN": 0.60}},
        }}])["filas"][0]["zona_esperada"]

    assert con_umbral(0.30) == "deep"
    assert con_umbral(0.40) == "stable"


def test_sin_umbrales_en_la_traza_no_se_decide():
    """Una evaluación sin los datos se cuenta aparte: no es un acuerdo."""
    from tracking.coco_rule import check_firing_rule

    r = check_firing_rule([{"t": 0, "panel": {"thermostat": {"D_ckm": 0.5}}}])
    assert r["n_sin_datos"] == 1 and r["n_desacuerdos"] == 0
    assert "no trae" in r["filas"][0]["causa"]


def test_el_eje_se_autoescala_por_default_y_el_switch_lo_vuelve_absoluto():
    """El default es el eje propio de cada gráfico; el switch, uno común.

    delamor, 18 nov 2026: *"que los gráficos se autoescalen al generarse, para
    que se vean las magnitudes relativas… y un switch para volver al eje
    absoluto, que es el que permite comparar entre gráficos"*.

    Lo que este test observa, y es lo que estaba roto: **el 0 ya no se fuerza**.
    `axhline(0)` lo metía siempre en el rango visible y aplastaba cualquier
    serie que viva lejos de él.
    """
    if not RUN.is_dir():
        pytest.skip("el vivo del 16 nov no está en este clon")
    from tracking.charts import absolute_y_range

    trace = read_run(RUN)
    rango = absolute_y_range(trace)
    assert rango is not None and rango[0] < rango[1]

    # autoescalado: el gráfico de la cohesión vive cerca de 0, el del canal no
    propio = build_figure(key_map.chart_by_id("channel"), trace)
    plt.close(propio)

    # con eje absoluto, los gráficos de línea comparten el rango exacto
    limites = []
    for chart in key_map.CHARTS:
        if chart.kind != "line":
            continue
        figura = build_figure(chart, trace, rango)
        if figura.axes[0].get_yticks().size:
            limites.append(figura.axes[0].get_ylim())
        plt.close(figura)
    medibles = [l for l in limites if l != (0.0, 1.0)]
    assert medibles, "ningún gráfico de línea quedó con eje medible"
    assert len(set(medibles)) == 1, f"el eje absoluto no es común: {set(medibles)}"

    # y el autoescalado NO fuerza el 0 en un gráfico cuyos datos no lo tocan
    sin_rango = build_figure(key_map.chart_by_id("diversity"), trace)
    bajo, alto = sin_rango.axes[0].get_ylim()
    plt.close(sin_rango)
    assert bajo > 0.0, "el eje autoescalado sigue arrastrando el 0"
