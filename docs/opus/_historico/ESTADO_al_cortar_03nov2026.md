# ESTADO al cortar — 3 nov 2026 (Opus 5.5, Cowork)

La traza de esta sesión está en `docs/opus/decisiones_en_el_acto.md`, en "3 nov". Lo anterior sigue en `ESTADO_al_cortar_02nov2026.md`.

## Lo que vale ahora
- **"Como antes" son sesiones largas**, como esta (delamor, 2 nov). La responsabilidad es de delamor.
- **Los commits salen con la dirección noreply de GitHub:** `134990475+gadanindelamor@users.noreply.github.com`. Está configurada en `ckm` y en `ckmdatasets` (`git config user.email`). Sin la línea `Claude-Session:`.
- **Las carpetas de esta conversación** son `antropic` y `ckm___source`. `ckm` es el repo, dentro de `ckm___source`, y ya no está vinculada por separado. Al reinstalar la app de escritorio, las carpetas se vinculan de nuevo y hay que pedir otra vez el permiso de borrado.
- **`contexto_claude/SOLO+LECTURA/` nunca fue de sólo lectura:** fue un ejercicio de delamor (3 nov).

## Hecho en esta sesión (3 nov)
- **Seguridad,** registrada en decisiones sin IPs:
  - delamor reinstaló la app y revocó las apps de GitHub; tokens, SSH, deploy keys y webhooks estaban limpios;
  - Opus leyó el registro de seguridad de GitHub y no aparece ningún actor que no sea delamor;
  - Git Credential Manager se volvió a autorizar.
- **El review de Kimi del v39,** guardado en `docs/opus/KIMI_REVIEW_REPORT_PAPER_v39_print.md`. Recomienda *minor revision*. El permiso del IAC (M5) es la condición antes de publicar, y las mayores son M1, M2, M3 y M4. No se decidió nada sobre él.
- **`docs/opus/N_EFF_dos_estimadores_plugin_y_simpson_03nov2026.md`,** en cuatro partes:
  - **I.** N_eff con dos estimadores, plug-in y Simpson. Es una propuesta: los dos en el engine y la elección declarada.
  - **II.** `calibrate`: los dos criterios de separa (el colapso y el máximo), y la pregunta de fondo. El colapso no es el piso de la diversidad: las W reales estaban cerca de 2, por debajo de F(N).
  - **III.** Los signos de W: `SIGNOS_de_W()`, qué es extracción y qué es matemática, y "sub".
  - **IV.** Lo que la masa no tiene en cuenta, y qué se cuenta como "uno". Son observaciones, no conclusiones.
- **`PENDIENTES_delamor_30oct2026.md`:** la versión de delamor, con lo pegado del chat, está en `contexto_claude/…_con_lo_pegado_del_chat_03nov2026.md`. El repo quedó con la versión commiteada.

## Espera
1. **delamor** lee y siente el documento de N_eff y calibrate. Lo que decide sale de ahí:
   - qué estimador usar;
   - contra qué medir W en `calibrate`;
   - si alguna de las otras maneras de pesar las órbitas va a algún lado.
2. **delamor:** la verificación en dos pasos y la contraseña nueva de GitHub. Confirmar el login desde Android del 21 jun, la passkey del 9 oct y el pago del 21 oct.
3. **El Codespace:**
   - el texto 22 v2;
   - P19 A;
   - el d exacto por punto de la grilla, para las 16 W;
   - la curva exacta de calibrate;
   - §5.2 con la extracción de hoy.
4. **Lo de la v39,** del 2 nov, en su bloque: §4.1.6 declara la v1, `extremo_colapso` dice *"N_eff → 1"*, y el test de Goles no fija el desempate. A eso se suma que el paper cita `tests/run_tests.sh`, que está sin trackear.
5. **Después:** decidir sobre el review de Kimi.

## Lo que esta sesión no hizo
- No corrió nada.
- No leyó el código de `ckm_landscape_config.py` ni el driver de Simpson.
- `landscape_engine.py` lo leyó en la copia del proyecto, del 31 oct, no en el repo.
