# Texto para Code — 25 — repo ckm — P19 A (ε en el empate), docstrings, P18, el test del reloj y la copia de monitor_service — 5 nov 2026 (Opus 5.5)

*Reemplaza a los puntos 1 y 2 del texto 17, que nunca se corrió. El 3 del 17 y el texto 19 van en un texto de IAP antes del vivo. El 18 ya se hizo, como texto 20, punto 1.*

```
Code: texto 25. Es instrumento: primera prioridad. Seis puntos, en este orden.

- En el Codespace, el git pull --rebase y el push los hacés vos. git config
  user.email con la noreply.
- Leé primero docs/opus/decisiones_en_el_acto.md, 5 nov, entero.
- Regla de .py: A1.PAUSA al acceder; después de modificar, el docstring propio
  y grep de los nombres tocados en docstrings y comentarios del resto del repo.
- Unidad: cada punto, de corrido. A1.PAUSA sólo si un punto encuentra una
  tensión; seguí con los demás.
- Sin interpretación, y sin elegir ningún número para que algo separe.

1. P19 A: la tolerancia ε en la regla de empate (delamor, 5 nov: sí).
   La regla escrita dice que h_i = 0 conserva σ_i. El código
   (services/landscape_engine.py:74, relax_orbit) compara h con 0 en float64,
   y sobre las W del corpus el 13–22 % de los estados toma otro camino que el
   exacto (tu P19, texto 20).
   (a) Antes de tocar nada: grep de todos los sitios que aplican la misma regla
       (np.where(h > 0 …) o equivalente) en services/ y en los scripts de
       experiments/ que el paper cita (piso_del_colapso, margen_exacto_14W,
       curva_exacta_calibrate_16W, espacio_hasta_el_piso_16W). Listalos.
   (b) Sobre las 16 W (por sha, como en el texto 23), enumerando los 2^N
       estados, medí dos cosas: el mínimo |h_i| distinto de cero en
       aritmética exacta (como en el 20), y el máximo |h_float − h_exacto|.
       ε se declara dentro de ese hueco, como función declarada de la W (por
       ejemplo, de N y de max|W_ij|), y no como un número elegido mirando un
       resultado. Si en alguna W no hay hueco, A1.PAUSA para este punto.
   (c) Implementá |h_i| ≤ ε ⇒ conserva σ_i en relax_orbit y en los sitios de
       (a) que son del instrumento. ε va declarado en la Config y en el
       docstring, con una sola definición que importan todos.
   (d) Control: con ε, el paso del código coincide con el paso exacto en todos
       los estados de las 16 W. Recalculá lo que el paper cita y depende del
       empate: el N_eff exacto de las 16 W, la curva exacta de calibrate, el
       espacio hasta el piso y los 14 márgenes. Al lado van los números
       anteriores, fechados como "paso de float64". Reportá los signos.
   (e) Tests: con una W cuya suma cancela en exacto pero no en float, el
       empate conserva σ_i; y el colapso sigue dando F(20) = 2,612244.

2. Los docstrings del instrumento, sin cambiar código (es el punto 1 del
   texto 17, con las líneas de hoy):
   - services/calibrate.py:198, extremo_colapso: "N_eff → 1" no es
     alcanzable. Que diga el lema (S ≠ 0 → todos +1 o todos −1 en un paso;
     S = 0 con N par → período 2 {σ, −σ}), que el piso es F(N, μ) ≥ 2, de
     qué depende (N, paridad, regla de empate, medida de σ₀) y de qué no
     (la escala, W), y que cite experiments/piso_del_colapso.py. Y la
     línea :208, el "60→70".
   - services/coco.py:384 y :458 ("ver sweep n_runs 60→70", "cuenta
     atractores"): que digan lo que el código hace.
   - services/monitor_service.py:322-324: la divergencia que anotaste en el
     texto 24.
   Grep de los mismos textos en el resto del repo vivo. Lo que es traza no se
   reescribe.

3. P18: el caso "vivo" de tests/test_calibrate_reusa_A0_en_lambda_cero.py.
   Hoy lee W_DEL_VIVO = experiments/_state_S2-C0/corpus_state.json, que
   depende del estado de quien corre la suite. Anclalo a una copia preservada
   en process/, con la ruta y la fecha en el docstring. Si la copia no está,
   el caso se salta diciendo por qué.

4. El test intermitente test_oda_continuo::
   test_una_decision_por_vuelta_aunque_entren_varios_mensajes falló 1 de 3 en
   la suite completa y pasa aislado. La propiedad que prueba es estructural:
   una llamada al gate por _one_turn. El tiempo está sólo en el test, que
   necesita al menos dos vueltas dentro de duration = 0,04 s con
   poll_interval = 0, y en una máquina cargada eso no está garantizado.
   (0) Primero, y aunque lo demás se demore: lo que se sabe va donde se ve
       la falla. El docstring del test y el mensaje del assert dicen que la
       ventana es la duration de 40 ms del test bajo carga, no la propiedad,
       que es conocido desde el 4 nov (BANDEJA), y la fecha en que se escribe
       esa declaración. Así, el próximo que lo vea
       fallar no tiene que adivinar si es una alarma.
   (a) Antes de tocar: decí con qué valor falló (0 vueltas con mensajes, o 2)
       si quedó en algún log; si no, reproducilo con la suite completa hasta
       3 veces y reportá el mensaje del assert.
   (b) Que el test no dependa del reloj de pared: que corra un número
       declarado de vueltas (o el reloj inyectado), y no un tiempo. La
       propiedad que afirma no cambia.
   (c) Si arreglarlo toca autonomous_device.py o el canal, A1.PAUSA para
       este punto.

5. experiments/monitor_service.py, la copia del 8 jul que tapa a la de
   services/: git mv a process/, a una carpeta con fecha, con un README de una
   línea que diga qué es y por qué se movió. Verificá que ningún script la
   importe: tu verificación del 24, más baseline_d_ckm.py y
   coco_lifetime_analytics.py, que importan monitor_service pero insertan
   services/ primero en el sys.path.

6. Una línea en readme/CONVENTIONS.md (delamor y Opus, 5 nov): "Una
   anomalía conocida se declara donde se observa (docstring, mensaje del
   assert, log), fechada, no sólo en la BANDEJA." Es el punto 4 (0), dicho como regla.

NO: la estructura de los casos, el state_dir, la regla amarrete y los
duplicados del freeze (van en un texto de IAP antes del vivo); el estimador,
el n_runs, la grilla; el vivo.

Reporte en docs/tasks/BANDEJA_code.md (sin veredicto global), commits
nombrando archivos (uno por punto), suite completa en serie al cerrar,
pull --rebase y push. A1.PAUSA.
```
