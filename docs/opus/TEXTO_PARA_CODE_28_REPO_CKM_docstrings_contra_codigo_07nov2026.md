# Texto para Code — 28 — repo ckm — docstrings contra código — 7 nov 2026 (Opus 5.5)

*Fase B.2 del plan de cierre (`docs/opus/PLAN_de_cierre_paper_repo_release_06nov2026.md`). Pedido de delamor (7 nov: "escribilo"). Verificado por Opus contra el repo de la PC en `fd816d1`, a las 05:18 UTC (02:18 GMT−3) del 7 nov. Sin vivo.*

```
Code: texto 28. Revisar los docstrings contra lo que hace el código, y
corregir los docstrings. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Primero (0): evaluá el texto contra el repo y reportá en la BANDEJA las
  tensiones. Si alguna cambia lo que se pide, A1.PAUSA ahí. Si no, seguí.
- El texto es UNA unidad: (A), (B), (C) y (D) de corrido. Al cerrar cada
  bloque, un reporte parcial en la BANDEJA (lo que encontraste, sin
  esperar respuesta) y seguís. A1.PAUSA al final.
- Se corrige el docstring, no el código. Si lo que está mal es el código
  (el docstring dice lo que el modelo pide y el código hace otra cosa):
  no lo toques, anotalo como "CÓDIGO" en la tabla, decí en una línea por
  qué creés que es el código y no el docstring, y seguí con el resto. Esos
  puntos se deciden después, uno por uno.
- Las horas salen de `date -u` y van en UTC y GMT−3.
- Commits nombrando los archivos uno por uno, uno por módulo o por grupo
  chico. Sin la línea Claude-Session.
- No se toca process/ (ahí están los freeze). No se corre ningún vivo.
- Nombres nuevos en inglés. Ningún default se llena en silencio.

Cómo se verifica, por favor (delamor, 31 oct): desde la comprensión de lo
que hace la función en el modelo, o midiendo, no chequeando una línea ni
confiando en otro docstring. Los docstrings derivan cuando cambia el .py y
eso viene produciendo divergencias. Cuando una afirmación del docstring se
puede medir barato (un default, una forma de retorno, una unidad, qué se
escribe y dónde), medila con un llamado chico, sin red. Declarar "no lo
revisé" o "no lo pude verificar" es correcto y deseado; lo que no va es
marcar "coincide" sin haberlo mirado.

La tabla, por módulo, en docs/REVISION_docstrings_texto28.md (un archivo,
una sección por módulo):

| función/clase | qué dice el docstring | qué hace el código | coincide | cómo lo verifiqué (leído/medido) | línea |

"coincide" toma uno de cuatro valores: sí · no→corregido · CÓDIGO · no
revisado. Además de las funciones, el docstring del módulo: lo que dice que
el módulo hace, escribe, importa o no importa.

Las reglas que valen (readme/CONVENTIONS.md):
- "Cambios de comportamiento — completitud, no sólo regresión".
- "Una anomalía conocida se declara donde se observa", fechada: desde
  cuándo se conoce y cuándo se escribió la declaración.
- Después de corregir un docstring, grep de los nombres tocados en
  docstrings y comentarios del resto del repo: la divergencia suele vivir
  en otro archivo.

(A) services/ — los 14 módulos (~8.300 líneas). Empezá por los que el
paper usa más: monitor_service, coco, ckm_landscape_config, corpus_service,
landscape_engine, calibrate, node_extractor, ckm_trust_rule. Después
behavior_graph, analytics, firma_ckm, w_version, cluster_frontier_density
y gatekeeper_c1.

(B) iap_chatroom/ — los 21 .py que no son tests (~5.500 líneas): primero
ckm_monitor, autonomous_device, local_criterion, channel y run_store;
después el resto (providers/, server, startup, mcp_server, api_routes,
device_manager, agent_device_skin, groq_research_agent, ui_gradio).
Los tests de iap_chatroom/tests/ no entran.

(C) experiments/ — los ocho scripts que el paper cita en §6.9:
cpe_0e042ac_vs_head, driver_cpe_rango_neff, epsilon_del_empate_16W,
margen_exacto_14W, piso_del_colapso, simetria_neff_dos,
simpson_en_las_curvas y torsion_lo_que_queda_afuera. Para estos, además:
que lo que el docstring dice que el script produce (archivo, número,
condición) sea lo que el paper cita. Si el paper cita algo que el script
no produce, anotalo; no toques el paper.

(D) Las copias de experiments/ que no son del instrumento:
monitor_service_dev, fabrication_service_dev, calibrate_W_mixta (.py),
exp_monitor_trajectory, orbit_analytics y ckm_p1p4_module.
- A cada una, en su docstring: que es una copia, de qué y desde cuándo
  (salí de git log, no lo supongas), y si alguien la importa.
- No se mueve ninguna. Lo que Opus vio (verificalo): a
  fabrication_service_dev la importa exp_monitor_trajectory; a
  orbit_analytics, validacion_bajo_la_medida_de_referencia; a
  ckm_p1p4_module, fourforums_pipeline_v8g, test_ckm_p1p4 y las copias
  en process/.
- ckm_p1p4_module.py tiene CANDADO: leé antes
  experiments/CERRADO_LEER_ANTES_ckm_p1p4_module.md y hacé lo que diga.
  Si el candado no deja tocar el docstring, la declaración va en ese .md
  o en la tabla, no en el .py.

Al final:
- La suite completa, en serie (python -m pytest tests), en verde. Decí
  cuántos tests se recolectan, contra los 994 del 7 nov. Un cambio sólo de
  docstrings no debería mover ese número; si se mueve, decí por qué.
- El REPORTE en la BANDEJA:
  - por bloque, cuántas funciones revisaste y cuántas quedaron en cada
    uno de los cuatro valores;
  - la lista de las CÓDIGO, con su línea;
  - lo que no revisaste, y por qué;
  - las divergencias tuyas.
- A1.PAUSA.

Si el texto es demasiado para una sesión, cortá al cerrar un bloque, con
el reporte parcial hecho y el punto exacto donde quedaste.
```
