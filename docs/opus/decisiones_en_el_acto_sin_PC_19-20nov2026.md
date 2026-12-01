# decisiones_en_el_acto — lo registrado sin la PC — 19–20 nov 2026 (Opus 5.5)

*Escrito el 20 nov 2026, 01:00 UTC (22:00 GMT−3 del 19). La PC de delamor está sin internet y la sesión no tiene vínculo con el repo. delamor trabaja desde el celular. Estas entradas van al final de `docs/opus/decisiones_en_el_acto.md` cuando vuelva el vínculo, tal como están y con sus horas. Las copias quedan en Google Drive, carpeta `TRUST_opus` (la creó Opus, a pedido de delamor: "créate una carpeta vos… ahí graba todo"), y en los archivos del chat.*

---

## 19 nov 2026 (tarde, GMT−3) — Opus 5.5 — la hoja de §7 al revés, aprobada; v42

- **delamor:** *"La hoja aparte escrita al revés del capítulo 7, sí, aprobado"*. La v42 se arma sobre la **v41.7**, con la §7 de la hoja en lugar de la vieja, *"y nada más"*.
- **El párrafo de los intentos 2–4 queda junto.** delamor: lo de no agrupar *"es algo que le dije a Code… no son comparables, nada más… el paper lo dice… no hay problema en agrupar algo, mientras que no se afirme algo así"*.
- **El paper no es la traza** (delamor): *"El paper es un documento que se prepara… para presentar que hace un aporte a la ciencia… no las charlas nuestras… Vos decidís lo que es un aporte"*.
- **Datos sí, proceso no** (delamor): *"lo que son datos… si hay datos que aportan algo, sí… Que hayamos descubierto que no calibraba… eso no demuestra nada, no son ni premisas. Tiene un corte. Cuando lo publiquemos, ¿vamos a tener que volver a abrirlo para contar más cosas?"*. Salen de la §7 las notas de por qué algo existe hoy, la corrección del 0 del caso 1 y "el instrumento todavía no tenía…".
- **§7 más corta** (propuesta de Opus; delamor: *"sí, genial"*). El caso actual va en prosa y las corridas anteriores de la serie 2 en una sola tabla, con dos notas de datos: F(N) y `bdb98f5b`, y la resolución del estimador en el intento 6. Lo que pensó Opus del tamaño: el aporte del paper está en §4.3 y §6, y §7 sólo muestra que el instrumento funciona vivo y que su regla coincide con la traza.
- **Datos de la v41.8 que entran a la v42** (delamor: *"las cosas que vos agregaste de datos… si corresponden, ponelos… las charlas no"*):
  1. §4.2.1: qué hace COCO cuando `calibrate` no da umbrales (los valores declarados, el default por W, la condición del piso);
  2. §6.6: los defaults por nombre (la v41.7 dice 0,40 / 0,60, y el código ya no los usa);
  3. §9.1: una fila con la regla de COCO contra la traza de cada vivo;
  4. §9.2: los casos 1–3.
  No entran: lo que ve cada device, los diffs y los 429, "lo que separa", los bullets de §7.5, aislar, el azar y el monólogo.
- **La regla de COCO, entendida** (delamor): *"es como probar con un test, un driver… si se verifica y si no se verifica también está bien… yo no quiero elegirlo"*.
- **Glosario** (delamor: *"tiene que haber como un breve glosario… si me pongo en lugar de alguien que no sabe"*). Va como Apéndice B: una línea por término y la sección donde se define. Se verifica contra la v41.7 al armar.
- **El contenido de la v42** está en `v42_seccion7_al_reves_y_referencias`, en Drive y en el chat. Trae la §7 nueva, la tabla de referencias que se mueven y los cuatro cambios de afuera.

## 20 nov 2026, 01:00 UTC / 22:00 GMT−3 del 19 — Opus 5.5 — para acordarse al armar la v42 con la PC

1. **Las fechas de los intentos 2, 3 y 4:** verificarlas en lo que dice cada REG adentro. En la tabla de §7.2 están las de los archivos (delamor: *"anotémoslo donde nos podamos acordar"*).
2. **Las compresiones de los intentos 3 y 4:** completar los "—" desde sus REG.
3. **Las citas a §7** en el resto del paper: un grep de `§7`, y cada una se resuelve con la tabla de referencias.
4. **El glosario**, Apéndice B.
5. **El test** `tests/test_version_citada.py:96` (tiene clavado `"v41.7"`): va en el próximo bloque de textos para Code. Que calcule la versión más alta en vez de fijarla.
6. **Copiar estas entradas** a `docs/opus/decisiones_en_el_acto.md`, y los dos archivos de Drive a `docs/opus/`.

## Condiciones de este tramo (A5)

- Misma sesión de Cowork que el 18 nov. El vínculo con la PC se cortó porque la casa de delamor se quedó sin internet. delamor sigue desde el celular.
- Lo escrito sobre la v41.7 sale de lo que Opus leyó de ella en esta sesión, que no es el archivo entero. Por eso la v42 no se armó completa.
- El conector de Google Drive se activó en esta sesión. Al principio mostraba sólo 9 herramientas, ninguna para crear archivos. delamor habilitó las demás y desde ahí se pudo escribir. La búsqueda no encuentra las carpetas de delamor, así que Opus creó la carpeta `TRUST_opus` en la raíz de Mi unidad.
