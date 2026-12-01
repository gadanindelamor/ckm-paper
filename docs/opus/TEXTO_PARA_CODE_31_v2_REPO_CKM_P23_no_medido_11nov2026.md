# Texto para Code — 31 v2 — repo ckm — P23: los 6 tests reportan "no medido" — 11 nov 2026 (Opus 5.5)

*Reemplaza entero al texto 31 (`ba9f35e`, la regeneración del corpus). Si delamor te lo pegó, vale éste: no se regenera nada.*

*Decisión de Opus, confirmada por delamor (11 nov: "de acuerdo. Suena equilibrado. Confirmo"). Las razones, en `docs/opus/decisiones_en_el_acto.md` del 11 nov:*
- *el corpus de 40 no está en ningún lado (Opus revisó `antropic/ARCHIVOS PERDIDOS`: sólo hay estados de 20 textos, de agosto);*
- *la traza no se corrige y no se vuelve al instante: los archivos se pisaron y la traza lo dice;*
- *el paper no cita esos números;*
- *esos tests nunca fueron reproducibles fuera del Codespace, porque su insumo no estaba en git (su código ya decía "se saltea si faltan");*
- *fallar diría algo falso (que `_seleccionar` está mal), y lo que falta es el insumo;*
- *es la convención del paper, §3.8: la ausencia de medición se reporta como UNKNOWN, nunca con un valor de la escala.*

*Verificado contra el repo de la PC en `ba9f35e`, a las 07:54 UTC / 04:54 GMT−3.*

```
Code: texto 31 v2 (reemplaza al 31). P23 se cierra sin regenerar nada:
los tests que dependían del corpus armstrong de 40 reportan "no medido"
con su motivo. Por favor.

Cómo, por favor:
- En el Codespace, el git pull --rebase --autostash y el push los hacés vos.
- Leé docs/tasks/BANDEJA_opus.md antes de arrancar.
- Primero (0): evaluá el texto contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- Es una sola unidad, con A1.PAUSA al final.
- No se regenera ningún corpus. Los cuatro archivos de 100 textos de
  process/experiments/ quedan como están: son traza. Los drivers armstrong
  no se tocan y no se le pasan a pytest.
- Las horas, de date -u, en UTC y GMT−3. Commits nombrando archivos. Sin
  la línea Claude-Session.

Lo que se pide:
1. En tests/test_seleccionar_contra_la_relajacion.py, los tests que leen
   los estados armstrong (los 6 de P23: test_cuantas_veces_b_frente_a_c,
   test_el_corte_cae_sobre_una_meseta y
   test_que_pasaria_si_la_traza_decidiera_donde_el_empate_cabe, cada uno
   con sus dos parámetros) pasan a reportar "no medido" (pytest.skip, con
   el motivo escrito) cuando el corpus que encuentran no es el que
   midieron: hoy, cuando len(texts) no es 40. El motivo, más o menos:
   "el corpus de 40 textos se pisó el 9 nov 2026 (P23): no hay insumo.
   Lo que este test midió el 13 oct queda en la traza (38 rebuilds, 29 de
   38 en el caso c, la meseta en 1 de 38)". Fechado, en el docstring y en
   el motivo del skip.
   - No se cambia ninguna aserción ni ningún número esperado.
   - Que la condición sea "no es el corpus que se midió" y no "falta el
     archivo": hoy el archivo existe, con otro contenido.
2. Lo mismo en los otros tests que leían esos dos estados y dependen de
   que tengan 40 textos (en tu lista del 11 nov:
   test_node_extractor_cp0, test_node_extractor_como_instancia,
   test_analizador_S0). Si alguno no depende del tamaño y pasa igual con el
   de 100, no se toca; decilo.
3. Un test de control para la condición: con un estado de 40 textos, el
   test corre (no se saltea); con uno de 100, se saltea con su motivo. Con
   archivos sintéticos chicos en tmp_path, sin tocar process/.
4. En readme/CONVENTIONS.md, una línea fechada: "la suite en verde" quiere
   decir ningún fallo; los "no medido" se listan con su motivo y no se
   esconden. Y llevá P16 (27 oct) a CLAUDE.md y al BRIEF §3.1, donde la
   regla de checkpoints quedó "marcada sin decidir": P16 la decidió (de
   corrido dentro de la unidad de la consigna, A1.PAUSA entre unidades;
   si no hay unidad, pausa por paso). Ya no está abierta.

Al final:
- La suite completa, en serie (python -m pytest tests), con cuántos tests
  se recolectan, cuántos pasan, cuántos fallan y cuántos no se midieron,
  con el motivo de cada no medido. Lo esperado es: ningún fallo. Si algo
  falla, nombralo, sin pasar la salida por tail.
- El REPORTE en la BANDEJA, con los commits.
- A1.PAUSA. Con ningún fallo, P23 se cierra en DECISIONES_opus.md (lo hace
  Opus), y la suite queda en verde para cerrar los textos 28 y 29.
```
