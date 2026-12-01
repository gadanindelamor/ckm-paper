# Relectura de §4.2.2 (Δ_r y metabolización) de la v36, primero comprender — 31 oct 2026 (Opus 5.5)

*delamor, `OBS_PAPER_LDD_v36_print_delamor.md`: "#### 4.2.2 Δ_r and Metabolization — releer y primero COMPRENDER". Y: "comprender significa la comprensión de una parte en su relación con el todo" (Ouspensky, *Psicología de la posible evolución del hombre*).*

**Cómo se leyó.** Se leyeron §4.2 entera de la v36 y, en `services/monitor_service.py`, el cuerpo de la evaluación de Monitor (l.300–360, donde se escribe Δ_r) y el de `_combine_W_Delta`, no sólo sus docstrings. No se corrió nada. Nada del paper se cambió: esto es para que delamor decida.

## 1. Lo que §4.2.2 dice, y lo que el todo hace
**El paper dice:** `Δ_r_pares` acumula los pares que σ_prompt declaró activos y que no sobrevivieron a la relajación, y *"persisten como deformación de W_eff — el campo los metaboliza"*.

**El código hace**, leído en el cuerpo de las funciones:
- por cada par rechazado en todas las fases de la órbita, `Δ_r[i, j] += 1` (l.341–343);
- W_eff = W + Δ_r, **crudo**, sin normalizar (`_combine_W_Delta`; decisión de delamor del 19 oct, después del CP1b).

**En relación con el todo:**
- W está en [−1, +1] y cada entrada de Δ_r es un entero ≥ 0. Con un solo rechazo, ese par pesa en W_eff al menos tanto como el mayor peso de W.
- La deformación es **positiva**: el par que el campo no sostuvo queda más acoplado en W_eff, no menos. Eso es *"rechaza y absorbe"* (§N de las DEFS) dicho en números.
- El paper no dice ni la dirección ni el tamaño de la deformación (el review frío lo marcó, ítem 43), y de eso dependen W_eff, D_ckm^Monitor y lo que COCO incorpora.

## 2. El párrafo que Opus agregó en la v36, en relación con el todo
- **Usa "autoconjugada" antes de que §4.3.1 la defina.** La parte llega antes que su lugar en el todo.
- **Mete números de la serie IAP en §4**, el modelo formal: *"in attempts 2–5… torsion was 0 in all 154 evaluations"*. Por la regla del 31 oct, IAP no respalda nada. En el outline nuevo, eso va en la serie IAP (§7); el conteo sobre las 14 W va en la sección de la suite y los drivers (§6).
- **No dice qué es la torsión para el concepto.** Si metabolizar es rechazar y absorber, y *"nada es expulsado"* (10 oct), entonces la torsión no se pierde (queda en `Δ_r_torsion`), pero tampoco se absorbe en W_eff. El paper no lo dice.

## 3. En el código, dentro de la misma función: tres textos que no dicen lo que el código hace
- **El comentario de la l.322–324** dice *"qué entra a Δ_r NO cambia todavía — eso es el CP3 y es de delamor"*. Diez líneas más abajo está el CP3 decidido e implementado (l.329–343).
- **El docstring de `_rejected_pairs`** dice *"relax expulsó"*. Es Babel contra *"nada es expulsado"*.
- **El panel reporta `rechazados`** desde la fase que cae en `max_iter`, que ya no es lo que entra a Δ_r (lo dice el comentario de la l.335–339). Es correcto y está declarado, pero un lector del panel que no lea ese comentario toma `rechazados` como lo que deformó W_eff.

Esto es lo que señala la OBS: una parte modificada sin actualizar el resto del todo.

## 4. Para delamor
- **§4.2.3 empieza diciendo:** *"[Descriptions taken from the module docstrings in `services/`.]"*. Por la regla de la OBS, eso es verificar contra docstrings. Es texto del v33 y no se tocó.
- **Si §4.2.2 tiene que decir** la dirección y el tamaño de la deformación (positiva, +1 por par, sin normalizar), y qué es la torsión para el concepto.
- **Si el párrafo de la torsión** se reparte según el outline nuevo: el mecanismo en §4, el conteo en §6 y la serie IAP en §7.
