# Texto para Code — 24 — repo ckm — `se_para`, Simpson al lado, el segmento de calibrate persistido, no repetir, y el presente vertical medido — 4 nov 2026 (Opus 5.5)

*Sale de las decisiones del 3 y 4 nov (`docs/opus/decisiones_en_el_acto.md`; `docs/opus/N_EFF_dos_estimadores_plugin_y_simpson_03nov2026.md`; el Claude Doc "Elecciones de Opus", aceptado por delamor) y de lo que reportaste en los textos 22 v2 y 23. **Éste sí toca `services/`, y en el punto 3 `iap_chatroom/`.** Ninguno de los puntos cambia lo que el instrumento decide: el plug-in sigue siendo el estimador operativo, los umbrales de COCO salen igual, y el presente vertical se mide y se reporta, pero no regula nada.*

**Verificado por Opus en el repo, el 4 nov, antes de escribir:**
- `calibrate.py:338` y `:345` (`margen_separacion`, `sin_separacion`);
- `landscape_engine.basin_masses` y `n_eff`;
- `ckm_landscape_config.registrar_calibracion` (`:674`, que guarda la última) y `calibracion` (`:702`);
- `iap_chatroom/ckm_monitor.py:387`, `:482` y `:623` (`_punto_calibrate`), y `:790` (quien llama a `registrar_calibracion`);
- `monitor_service.py:551-552` (lee la calibración) y `:308-350` (el paso de un texto);
- `corpus_service._compute`, `candidate_W` y `_rebuild` (la extracción entera dos veces) y `self._texts` (sin getter público).

```
Code: un texto para correr de corrido. Por favor.

Cómo, por favor:
- git pull --rebase y push los hacés vos. Commits nombrando archivos, uno
  por punto, sin "Claude-Session:", con la noreply ya configurada (P20).
- UNA unidad: los seis puntos de corrido. Una tensión va a la BANDEJA y
  seguís con el siguiente. A1.PAUSA sólo al final.
- Regla de .py: al acceder, docstring Y código completo. Al modificar, el
  docstring propio coherente con lo que el código hace, y grep de los
  nombres tocados en el resto del repo. Los docstrings de otros archivos
  NO se emprolijan: si uno no dice lo que su código hace, va a la BANDEJA
  sin tocarlo. Ejemplo: el comentario de monitor_service.py:322-324 ("qué
  entra a Δ_r NO cambia todavía") ya no dice lo que hace el código. Anotalo
  y no lo toques.
- Lo que ya se midió o se escribió con los nombres viejos NO se reescribe:
  logs, REGs, JSON de resultados y tests de traza quedan con su fecha
  (NEWTON). Los nombres nuevos valen desde este texto.
- Defaults leídos de donde viven. n_runs = 200 por recursos; si un caso
  necesita otro valor, lo declara con su razón.
- Cada punto con tests que calculen a mano y tengan un control (el caso sin
  el cual la aserción sería vacía).

1. "se_para" (delamor, 4 nov: "porque se detiene, se pausa, en vez de:
   divide, traza líneas, clasifica").
   En services/calibrate.py: margen_separacion → margen_se_para;
   la causa "sin_separacion" → "no_se_para"; frac_rec_no_separa →
   frac_rec_no_se_para. Los estados (calibrado / no_calibrado /
   nulo_calibrado) NO cambian. Todo lo que lee esas claves en services/,
   iap_chatroom/, experiments/ y tests/ pasa a leer las nuevas. Los
   registros ya escritos se leen con su nombre de entonces: si un lector
   tiene que leer los dos, que lo declare. El docstring del módulo dice qué
   cambió y desde cuándo.

2. Simpson al lado del plug-in (elecciones 1 y 2, aceptadas).
   En services/landscape_engine.py:
   a) basin_masses puede devolver también los conteos y n (por ejemplo,
      una función basin_counts, o un parámetro). Las masas, como hoy.
   b) n_eff_simpson(cuentas) = n(n−1) / Σ cᵢ(cᵢ−1). Devuelve None cuando no
      se puede medir, con la causa: todos los cᵢ = 1 ("ninguna órbita
      alcanzada dos veces"), o n < 2. n_eff (el plug-in) NO cambia.
   c) En CKMlandscapeConfig, un campo declarado estimador_n_eff = "plugin",
      el operativo, con las mismas reglas que n_runs y seed: uno para los
      tres casos, y un valor propio sólo con declared_by.
   d) En el panel de Monitor y en el de COCO, al lado de cada N_eff:
      N_eff_estimador ("plugin"), N_eff_simpson y su causa si es None. Es el
      mismo patrón que D_ckm_forma. La marca de saturación es que
      N_eff_simpson sea None mientras el plug-in da n_runs.
   Tests: conteos fijos a mano (por ejemplo [3,1], [2,2], [1,1,1], [5]),
   los dos estimadores, los bordes y la propagación del None hasta d_ckm.

3. El segmento de calibrate, persistido (decisión (a) del 4 nov, y tu
   hallazgo del texto 22 v2: "una tercera calibración habría borrado a la
   segunda").
   a) calibrate es el único escritor de su segmento en CKMlandscapeConfig.
      Hoy escribe iap_chatroom/ckm_monitor.py:790 vía registrar_calibracion
      con lo que devuelve calibrate. Proponé e implementá la forma más
      chica que lo haga explícito (por ejemplo, que el segmento sólo acepte
      registros con la firma que pone calibrate), y declarala.
   b) El segmento guarda TODAS las calibraciones, una entrada por w_sha,
      con su momento y su clock. No sólo la última. calibracion() sigue
      devolviendo la vigente, la de la W que se juzga.
   c) Se persiste en el state_dir, por el mismo mecanismo que el resto del
      estado del canal (el de test_persistencia_state_dir), y sobrevive a
      la recarga.
   d) Monitor lee el segmento como contexto de sus observaciones, y no
      regula nada con él: en su panel, contexto_calibrate con w_sha, estado,
      n_eff en λ=0 y λ=1, margen_se_para y n_runs/seed de esa calibración.
      COCO sigue leyéndolo para sus umbrales, igual que hoy.
   Tests: tres calibraciones seguidas sobre tres W y las tres quedan;
   recarga desde el state_dir; Monitor no cambia ninguna cantidad suya al
   leer el contexto (control: el mismo panel con y sin segmento, fuera de
   contexto_calibrate).

4. No repetir lo ya obtenido en las mismas circunstancias (delamor, 4 nov).
   a) La W candidata: corpus_service.candidate_W y _rebuild calculan la
      misma extracción dos veces (su docstring lo declara). Que el rebuild
      reuse lo que calculó candidate_W cuando las circunstancias son las
      mismas: los mismos textos, la misma declaración de extracción y la
      misma selección anterior. Si alguna cambió, recalcula. La clave de
      esas circunstancias queda explícita.
   b) Los términos de cada texto (normalización, tokens, stopwords,
      n-gramas) dependen sólo del texto y de la declaración. Medí cuánto
      cuesta hoy el análisis dentro de accumulate. Si se puede guardar por
      (texto, sha de la declaración) sin cambiar ni un bit del resultado
      (test contra la versión de hoy, sobre los corpus del repo), hacelo.
      Si no, decí por qué y dejalo.
   Test: que la W y los nodos resultantes sean bit a bit los de hoy, con y
   sin reuso.

5. El presente vertical, medido y reportado (decisión (d) del 4 nov, de
   Opus por delegación; doc X §7, camino b).
   a) Un lector de los textos del corpus, de sólo lectura (por ejemplo,
      CorpusService.get_texts(), que devuelva una copia inmutable). El
      corpus sigue siendo el único escritor.
   b) En landscape_engine, una función pura: para una representación R y
      los σ de los textos, la órbita de cada texto (relax_orbit), los
      conteos por órbita y N_eff_vertical(R), con el plug-in y con Simpson
      (los conteos son enteros y n = |corpus|).
   c) El σ de cada texto sale del extractor con los nodos de la W vigente
      (extractor.evaluate), y se guarda por (texto, nodos). Vale dentro de
      la meseta. La órbita sobre W se guarda por (σ, w_sha). La órbita sobre
      W_COCO se recalcula cuando cambia su Δ. Para una R fija, cada texto es
      independiente; no paralelices todavía, sólo dejalo posible.
   d) COCO lo calcula y lo reporta en su panel: N_eff_vertical(W),
      N_eff_vertical(W_COCO), los dos con plug-in y Simpson, y
      D_vertical = 1 − ln N_eff_vertical(W_COCO) / ln N_eff_vertical(W).
      NO entra a ningún umbral ni a ninguna decisión de COCO. Sólo se mide.
   e) Declaralo en el docstring y en el panel, con sus sesgos: el diseño
      tiene un objetivo (el presente vertical); cada texto pesa uno; σ sale
      de la presencia de nodos; con un corpus chico la medida es gruesa
      (N_eff_vertical ≤ |corpus|); es lo que cada texto haría hoy, no lo
      que pasó.
   Tests: un corpus chico a mano donde se pueda calcular la partición de
   los textos; control: dos textos idénticos caen en la misma órbita;
   W_COCO = W da D_vertical = 0.

6. Tiempos y suite.
   El tiempo que agrega cada punto (3, 4 y 5) a una evaluación y a un
   rebuild, con la máquina (experiments/maquina_y_tiempos.py), y como
   fracción del total. La suite completa, en serie, dos veces. Si el
   intermitente de test_oda_continuo vuelve a fallar, anotalo y no lo toques.

NO: cambiar el estimador operativo (sigue el plug-in); usar el presente
vertical o el segmento de calibrate para regular o decidir algo; cambiar
los estados de calibrate; tocar el criterio (sigue el colapso: el del
máximo quedó descartado); reescribir registros viejos; el vivo.

Al cerrar: reporte en docs/tasks/BANDEJA_code.md, sin veredicto global,
punto por punto, con lo que propusiste (3a, 4b) dicho como propuesta. Pull
--rebase y push. A1.PAUSA.
```
