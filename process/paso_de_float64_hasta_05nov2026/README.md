# Los números del paso de float64, hasta el 5 nov 2026

Copia fechada de los JSON de `experiments/` **tal como quedaron con el paso de
float64 sin ε**, antes de P19 A (texto para Code 25, punto 1, 6 nov 2026).

Hasta el 5 nov 2026 inclusive, el paso de `relax_orbit` comparaba `h = W @ s`
con 0 en float64. El `h` exacto 0 —el empate que la regla escrita conserva—
casi nunca salía 0 en float64: salía ±1e-17 y el nodo se **volteaba**. Medido
sobre las 16 W de la serie 2: entre 140.250 y 225.510 de los 1.048.576 estados
de cada W (13 % a 22 %) caían en un sucesor distinto del exacto.

Desde el 6 nov 2026 el paso es `|h_i| ≤ ε ⇒ conserva σ_i`, con
`ε = landscape_engine.epsilon_empate(W)`, y el hueco donde cabe ε está medido
en `experiments/epsilon_del_empate_16W_resultado.json`: con ε, el paso del
código coincide con el paso exacto en los 2^20 estados de las 16 W, 16 de 16.

**Estos archivos no se reescriben.** Lo que está en `experiments/` es lo medido
con el paso de hoy; lo de acá es lo medido con el paso de entonces, y es con
qué se comparan los números que el paper cita fechados como "paso de float64".

| archivo | commit de su corrida |
|---|---|
| `curva_exacta_calibrate_16W_resultado.json` | `6d6d33af` |
| `espacio_hasta_el_piso_16W_resultado.json` | `5560f503` |
| `margen_exacto_14W_resultado.json` | sin clave `commit` |
| `piso_del_colapso_resultado.json` | sin clave `commit` |
| `registro_intento5_resultado_v2.json` | ver su propia clave |
| `simetria_neff_dos_resultado.json` | ver su propia clave |
| `validacion_bajo_la_medida_de_referencia_resultado.json` | ver su propia clave |
