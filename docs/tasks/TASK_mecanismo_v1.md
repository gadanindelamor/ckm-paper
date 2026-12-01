# TASK_mecanismo_v1 — construir el mecanismo, por pasos, y probarlo

*13 nov 2026, 18:02 UTC / 15:02 GMT−3. Lo escribe Opus 5.5 y abre la TASK con el OK de delamor (E6). delamor, 13 nov: *"sí a armar la TASK al respecto del mecanismo"*. Verificada contra el repo de la PC en `0205024`.*

**De dónde viene:**
- el texto 30 v2, punto (4) (10 nov);
- el texto 34: el relevamiento, los listados y el diseño, en `docs/tasks/MECANISMO_texto34.md` (13 nov);
- la prueba de generación (`docs/tasks/REPORTE_generacion_textos_texto34.md`; 137 de 140 líneas iguales);
- dos decisiones de delamor (BANDEJA, 13 nov): *"la fuente única símil la Config se adoptará luego de que el mecanismo esté probado"*, y *"el gate que frena un vivo. Frenado y declarando qué driver y qué ruta. De acuerdo"*.

**Qué es:** construir los pasos 1 a 10 del plan de `MECANISMO_texto34.md` §11, cada uno con su criterio de cierre, y probar el mecanismo construido. **Adoptarlo** (que los listados generados reemplacen a los escritos, y que el PROTOCOLO, `CLAUDE.md` y CONVENTIONS lo hagan obligatorio) **no es esta TASK:** se decide después, con la prueba a la vista.

```
Code: TASK_mecanismo_v1 (docs/tasks/TASK_mecanismo_v1.md). Por favor.

Cómo, por favor:
- git pull --rebase --autostash antes de trabajar y antes de cada push.
  Leé docs/tasks/BANDEJA_opus.md al arrancar y después de cada pull.
- El diseño es docs/tasks/MECANISMO_texto34.md, tuyo. Esta TASK no lo
  cambia: fija el orden, las unidades y lo que decidió delamor.
- (0) Primero: evaluá la TASK contra el repo y reportá las tensiones. Si
  alguna cambia lo que se pide, A1.PAUSA ahí.
- Hay tres unidades, con reporte parcial al cerrar cada paso y A1.PAUSA
  al final de cada unidad (P16):
    unidad 1 = pasos 1, 2 y 3 (el reporte fechado y dos comparaciones);
    unidad 2 = pasos 4, 5, 6 y 7 (la fuente, por familia, y el mapa de
               afirmaciones del paper);
    unidad 3 = pasos 8, 9 y 10 (docstrings, el gate de los vivos y la
               prueba en frío).
- No se toca el código del instrumento (services/, iap_chatroom/ salvo
  el gate del paso 9), ni registers/, ni el paper, ni las DEFS. A pytest
  no se le pasa nada que no sea tests/. Ningún vivo.
- Nada se borra; cada corrida del mecanismo deja su reporte (oneshot).
- Las horas, de date -u, en UTC y GMT−3. Commits nombrando archivos;
  sin la línea Claude-Session.

LO QUE DECIDIÓ DELAMOR, y la TASK lo fija:
1. La fuente única se adopta después de probar. Mientras tanto,
   fuente/*.toml y lo generado conviven con los .md escritos a mano, y
   ningún .md se reemplaza.
2. El gate de los vivos (paso 9) frena, y dice qué driver y qué ruta
   fija. delamor puede correr el vivo igual, con una línea explícita en
   la consigna, y esa línea queda en el log del vivo.
3. La forma de los reportes del mecanismo (y de los tuyos): lo que sí,
   lo que no y lo que no sé, cada uno con el verbo del acto (leí,
   ejecuté, toqué, escribí, modifiqué…). Es el PROTOCOLO §10.8 (13 nov).
   Sin veredicto global.

QUIÉN ESCRIBE LA FUENTE (MECANISMO §4): Opus escribe frentes,
afirmaciones, objetos, códigos y lugares; delamor, traza. Code la lee,
la compara y propone filas en la BANDEJA. Los toml que migraste en la
prueba son el punto de partida. Desde esta TASK, una fila nueva o
cambiada la propone Code y la escribe Opus. Si un paso necesita una fila
que no está, A1.PAUSA para ese paso y seguís con el siguiente.

FILAS QUE OPUS YA PIDE PARA objetos (paso 5), de lo hablado el 13 nov:
- landscape_engine: un solo engine, compartido; Monitor y COCO relajan
  por él, y los tres muestrean y estiman con sus funciones. Dónde:
  services/landscape_engine.py; paper v41.7 §4.2.3. Es un componente,
  no un servicio (FICHAS, 6 oct: "es biblioteca").
- "sesión", Babel, con cinco acepciones: la ventana de uso, la
  conversación, el contexto de una instancia, el entorno de cómputo y el
  identificador técnico (Claude-Session, el Codespace). Dónde:
  docs/opus/WORKFLOW_TRUST_v1.md §9, punto 14.
- la regla TRUST: general hasta cierto punto, se instancia en cada caso
  (WORKFLOW §1, 13 nov).
Las escribo yo en fuente/objetos.toml cuando llegues al paso 5. Avisá en
la BANDEJA.

LOS PASOS (MECANISMO §11), con dos agregados:
- paso 1, el reporte fechado: con la forma de arriba (sí / no / no sé);
- paso 7, afirmaciones.toml: empezá por lo que el paper declara como
  verificable en §6.9 y en sus [Source]/[Verified]. Las afirmaciones del
  paper vigente (la de número más alto en docs/opus/), no las de una
  versión fija. Cada afirmación corre su comando o dice sin_comando, y el
  conteo de sin_comando es el dato. Es el mapa de la Fase D.

Al final de cada unidad:
- la suite completa, en serie: cuántos tests se recolectan y los "no
  medido" con su motivo;
- el mecanismo corrido sobre el repo, con su reporte fechado en
  docs/indice/;
- el REPORTE en la BANDEJA, con la forma de arriba;
- A1.PAUSA.

Si no alcanza la sesión, cortá al cerrar un paso, con el ESTADO escrito
(docs/tasks/ESTADO_TASK_mecanismo_v1.md) y el lugar exacto donde
quedaste.
```

**Cómo se revierte:** cada paso es aditivo (`tools/mecanismo/`, `tools/verify/`, `fuente/` y `docs/indice/`), salvo el gate del paso 9, que toca el arranque del vivo. Revertir el gate es sacar la llamada; lo demás no cambia nada del instrumento.

**Qué queda fuera:**
- adoptar el mecanismo;
- cambiar el PROTOCOLO, `CLAUDE.md` o CONVENTIONS para que sea obligatorio (MECANISMO §10);
- los dos lugares de las decisiones y las dos familias de ESTADO (WORKFLOW §9.1–9.2), que la fuente única tocaría de frente.

Todo eso es de delamor, con la prueba a la vista.
