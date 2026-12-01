# Texto para Code — 33 — repo ckm — los datos del review de la v41.1 — 12 nov 2026 (Opus 5.5)

*Fase A del cierre del paper: sólo errores de hecho, de número o de referencia. El review frío de la v41.1 está en `docs/opus/REVIEW_PAPER_Landscape_Driven_Device_v41.1_print_12nov2026.md`. Opus verificó contra el texto lo que se podía verificar contra el texto (va en la v41.2). Quedan seis ítems que sólo se resuelven mirando las salidas, las fechas de los commits y el código de las corridas. Es lectura: no se corre nada nuevo y no se toca el paper. Escrito contra el repo de la PC en `f82bcda`, a las 07:11 UTC / 04:11 GMT−3.*

```
Code: texto 33. Seis ítems de datos del review de la v41.1. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase --autostash y el push los hacés vos.
- Leé docs/tasks/BANDEJA_opus.md antes de arrancar.
- Primero (0): evaluá el texto contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- Es sólo lectura: no se corre ninguna medición, no se regenera nada y no
  se toca el paper ni el código. Si un ítem sólo se resuelve corriendo
  algo, no lo corras: escribí "no se puede verificar sin correr" y qué
  habría que correr.
- Los seis ítems son una unidad, de corrido, con A1.PAUSA al final.
- Cada respuesta, con su fuente: archivo:línea, commit (hash y fecha) o
  salida. Si no hay fuente, "no encontrado", y dónde buscaste. No
  infieras: si una respuesta es inferencia, marcala como inferencia.
- El reporte va a docs/tasks/REPORTE_texto33_datos_review_v41_1.md, un
  archivo, commit nombrándolo. Las horas, de date -u, en UTC y GMT−3.
  Sin la línea Claude-Session.

Los ítems (el número es el del review; el texto del review, en el archivo):

(32) §5.2, el nulo del signo de los marcadores. Sus N_eff (15.65, 5.26,
     10.07) se parecen a los de estabilidad con la extracción v1 (15.52,
     5.27, 10.10), no a los de la v2. ¿Con qué extracción se corrió el
     nulo? ¿Cuándo (commit y fecha)? ¿Y los porcentajes de marcadores de
     §5.1 (33/17/14 %)?

(31) §4.1.2, los conteos de período 2 (141/200 y 136/200 trayectorias
     terminan en órbita). ¿Con qué paso de empate se obtuvieron: el
     anterior al 6 nov (flip-on-tie) o el actual (|h| ≤ ε, se queda)?
     Commit y fecha de la corrida.

(54) §5.2, "the real marking reaches 119 of 235 pairs" en D12, con N = 20
     (190 pares no ordenados). ¿Qué cuenta "pairs" ahí? El código que
     produce el 235, archivo:línea.

(40) "14 vs 16 W". ¿De dónde sale cada número? El review además dice que
     al intento 2 le falta una W y que el intento 5 llama "second
     rebuild" a su W de 40 textos con sólo 2 versiones de W. Contalas en
     las salidas de cada intento.

(44) Fourforums: ¿por qué 146 autores de 304 etiquetados? ¿Cuántas
     permutaciones? ¿El p = 0.027 es empírico (de las permutaciones)?
     Archivo:línea del código y de la salida.

(53) §4.2.2, "one evaluation ended in a period-2 orbit, and its three
     pairs had one node on each side". ¿En qué intento fue? Si fue el 5,
     ¿cómo convive con "Σ Δ_r = 0" de §7.4 para el intento 5?

Al cerrar: A1.PAUSA. Opus lee el reporte; lo que se confirme va a una
v41.3 del paper, y lo escribe Opus.
```
