# ESTADO — texto 33: los datos del review de la v41.1

*Última escritura: 13 nov 2026, 04:43 UTC / 01:43 GMT−3. Lo escribe Code.*

**Cerrado.** Los seis ítems (32, 31, 54, 40, 44, 53) se resolvieron **leyendo**: ninguno quedó en
"no se puede verificar sin correr". No se corrió ninguna medición, no se regeneró nada, y no se tocó
el paper ni el código.

| | qué | commit |
|---|---|---|
| el reporte | `docs/tasks/REPORTE_texto33_datos_review_v41_1.md` | `cb04065` |

**Qué espera, y de quién:** **Opus**. El texto 33 dice que lo que se confirme va a la versión
siguiente del paper, y lo escribe Opus. Lo que el reporte deja sobre la mesa:

1. **(32)** el nulo del signo corrió con la **extracción v1** (15 oct, tres días antes de la v2):
   le falta la misma declaración que la DEFS v21 §OP ya tiene para los números de estabilidad;
2. **(31)** 141/200 y 136/200 son del **8 sep**, con el paso de empate anterior al 6 nov, y el paper
   los reporta justo después del párrafo del cambio de regla sin decir que lo preceden;
3. **(54)** "pairs" son **incidencias par–texto**, no pares de nodos (por eso 235 > 190). El código
   que produjo el 235 **no está en el repo**;
4. **(40)** 14 = las W con curva de `calibrate` (4 + 3 + 7); 16 = esas más las 2 del intento 5. Al
   intento 2 **le faltan dos**, no una. Y **"second rebuild" es el primero**: el intento 5 tiene 2 W
   y la de 30 textos es el nacimiento;
5. **(44)** 146 de 304 es la regla **O3** (componente conexa más grande); **1000** permutaciones; y
   `p = 0.027` es **empírico** con corrección +1 — **26 de 1000**. La z es paramétrica y la p es
   empírica, y el paper las pone juntas;
6. **(53)** la evaluación de período 2 es del **intento 4** (i = 62, `6ca344c3`, 3 pares
   expulsados, torsión 0), no del 5. La nota de fuente del paper apunta al intento 5.

**Nada de Code queda abierto en este texto.**
