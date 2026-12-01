# Texto para Code — 23 — repo ckm — el espacio hasta el piso, la enumeración bajo la medida de referencia (M1) y la curva exacta de calibrate — 4 nov 2026 (Opus 5.5)

*Corregido el 4 nov, antes de que Code lo leyera: en el punto 2c, n_runs = 200 (default) y 1.000, no 100.000 (delamor: *"los defaults definidos por razones de cómputo son n_runs 200"*).*

*Sale de la conversación del 3 y 4 nov con delamor (`docs/opus/N_EFF_dos_estimadores_plugin_y_simpson_03nov2026.md`, partes II y IV; decisiones del 4 nov). Sólo mediciones, offline: no toca `services/` ni `iap_chatroom/`. **Va después del texto 22 v2.***

**Contexto, ya calculado por Opus el 4 nov.** Sale por aritmética de `experiments/margen_exacto_14W_resultado.json` y `experiments/registro_intento5_resultado.json`, sin enumerar nada nuevo. Para las 16 W de la serie 2, N_eff₀ exacto (paso del código, medida de `sample_s0`) y la masa autoconjugada κ. El piso con ese κ es 1/(κ² + (1 − κ)²/2), y el espacio hasta el piso es D_máx = 1 − ln(piso) / ln N_eff₀. 12 de las 16 W quedan a menos de 0,01 de su piso. Sólo `6c16bb08` llega a 0,40, con D_máx ≈ 0,46. `bdb98f5b` y `698d0f3f` tienen 0,22 y 0,19. El punto 1 lo convierte en un script que se puede reproducir.

```
Code: un texto para correr de corrido, después del texto 22 v2. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase y el push los hacés vos.
- Este texto es UNA unidad: los cuatro puntos de corrido, sin esperar a
  delamor ni a Opus. Si uno encuentra una tensión, anotala en la BANDEJA y
  seguí con el siguiente. A1.PAUSA sólo al final.
- Regla de .py: al acceder, el docstring Y el código completo antes de
  concluir. Los docstrings de otros archivos NO se emprolijan; si uno no
  dice lo que su código hace, va a la BANDEJA sin tocarlo.
- Reusá las funciones que ya existen; no las reescribas:
  experiments/margen_exacto_14W.py (w_de_las_curvas, pesos_medida_codigo,
  n_eff_exacto, siguiente, orbitas, verificar_contra_relax_orbit),
  experiments/piso_del_colapso.py, experiments/simpson_en_las_curvas.py
  (w_por_sha), services/calibrate.py (extremo_colapso, interpolar,
  GRILLA_LAMBDA_DEFAULT), services/landscape_engine.py.
- Defaults leídos de donde viven (Config / calibrate), no escritos a mano:
  n_runs = 200, seed = 0, uniforme.
- Sin interpretación. Cada número con su n_runs, seed, medida y el commit.
- Commits nombrando archivos, uno por punto, SIN la línea "Claude-Session:".
  Antes del primer commit, en el Codespace:
  git config user.email "134990475+gadanindelamor@users.noreply.github.com"
  (GitHub rechaza los pushes que publican el mail privado: GH007).

1. El espacio hasta el piso, reproducible.
   experiments/espacio_hasta_el_piso_16W.py: lee los dos JSON de arriba
   (no enumera nada) y escribe experiments/espacio_hasta_el_piso_16W_resultado.json
   con, por W: intento, w_sha, N, paridad, N_eff0 exacto (paso del código),
   κ, piso(κ) = 1/(κ² + (1−κ)²/2), N_eff0 − piso, D_máx(piso 2) =
   1 − ln 2 / ln N_eff0, D_máx(κ) = 1 − ln piso(κ) / ln N_eff0, y el D del
   colapso = 1 − ln F(N) / ln N_eff0. Opus calculó lo mismo en su espacio el
   4 nov: si tu número difiere, vale el tuyo y lo decís.

2. M1 de Kimi: la validación de §4.3.1 bajo la medida de referencia.
   La tabla de §4.3.1 (REG_orbitas_conjuntos_invariantes_v1 §10: WARMUP,
   caso09 natural, caso09 forzado; experiments/orbit_analytics.py,
   enumerar_exhaustivo) está hecha bajo la uniforme del hipercubo, y el
   instrumento muestrea con sample_s0.
   a) Las W: primero buscá si las W de esa medición están congeladas
      (process/condiciones_paper_freeze_20261015/, process/, o un sha en el
      REG). Si están, usá ésas. Si no, construilas con orbit_analytics.corpora()
      y la extracción de hoy, y DECLARÁ que son otras W, de otra extracción
      (v2, 18 oct). No se compara una W de hoy con un número de entonces como
      si fuera la misma.
   b) Para cada una, la masa exacta por órbita bajo las dos medidas: la
      uniforme del hipercubo y la de sample_s0 (pesos_medida_codigo). Su
      N_eff, la diferencia relativa entre las dos, y κ.
   c) Bajo la medida de referencia, el error del muestreo del instrumento
      (landscape_engine.count_attractors / basin_masses, uniforme, seed 0)
      contra la verdad exacta, con n_runs = el default (200, leído de la
      Config: los defaults están definidos por razones de cómputo, delamor)
      y con 1.000, que es el presupuesto que cita §4.3.1. No 100.000. El
      error del conteo de órbitas y el de N_eff, bajo la medida que usa el
      instrumento.
   Salida: experiments/validacion_bajo_la_medida_de_referencia.py y su
   _resultado.json.

3. La curva exacta de calibrate, para las 16 W.
   Las 14 de w_de_las_curvas y las 2 del intento 5 (reconstruidas y
   verificadas por su sha, como hace registro_intento5.py). Para cada W y
   cada λ de GRILLA_LAMBDA_DEFAULT: W_λ = interpolar(W, extremo_colapso(W), λ),
   y por enumeración bajo la medida de sample_s0 con el paso del código:
   N_eff(W_λ), κ(λ), piso(κ(λ)), d_exacto(λ) = 1 − ln N_eff(W_λ) / ln N_eff(W).
   Al lado: la curva que registró calibrate (n_runs, seed), donde exista.
   Marcá en qué λ cae el mínimo de N_eff, y si en ese λ N_eff queda a menos
   de 0,01 de su piso. Verificá la enumeración contra relax_orbit, como en
   el texto 20 (500 estados por W y λ). Salida:
   experiments/curva_exacta_calibrate_16W.py y su _resultado.json.

4. Tiempos, con su máquina.
   Para los puntos 2 y 3, el tiempo de pared por W (y por λ), y el total.
   La máquina: nproc, el modelo de CPU (lscpu), la memoria, la versión de
   Python y de numpy. Cada tiempo, además, como fracción del total del
   driver. No paralelices nada todavía: sólo medí y declaralo.

NO: tocar services/ ni iap_chatroom/; elegir umbrales, criterios o
referencias (eso lo decide delamor); renombrar "separa" (decidido: se_para;
va en otro texto); el vivo.

Al cerrar: la suite completa, en serie. Reporte en
docs/tasks/BANDEJA_code.md, sin veredicto global, con lo que no se pudo
reproducir dicho como tal. Pull --rebase y push. A1.PAUSA.
```
