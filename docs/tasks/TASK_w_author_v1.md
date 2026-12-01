# TASK_w_author_v1 — el autor en el corpus

*13 nov 2026, 18:27 UTC / 15:27 GMT−3. La abre Opus 5.5 con el OK de delamor (E6), contra el repo de la PC en `4c7354d`. delamor, 13 nov: *"author W confirmo si es que está pendiente, incluirlo en la próxima TASK o como vos lo organices"*. Es E3, porque cambia lo que el instrumento guarda, y delamor lo confirmó.*

**Cuándo corre:** después de la unidad 1 de `TASK_mecanismo_v1`, para que el mecanismo ya pueda mirar el cambio. Antes del próximo vivo, `serie2_caso1` (en la conversación del 12 nov, "caso 01" y "caso 02"), que la necesita para distinguir a los devices (`decisiones_en_el_acto.md`, 12 nov).

**De dónde viene:**
- `docs/opus/COMPOSICION_de_perspectivas_10nov2026.md` §4–§6: hoy el corpus no guarda autor (`CorpusService.ingest(texts: List[str], …)`), y las representaciones no ven las voces de los devices;
- delamor, 13 nov: *"saber el origen de un mensaje, ie: device_B en IAP, es necesario para diferenciar esquizofrenia, diálogo interior, diálogo con otros devices"*. WORKFLOW §5.1.

```
Code: TASK_w_author_v1 (docs/tasks/TASK_w_author_v1.md). Por favor.

Cómo, por favor: como en las TASK anteriores (pull --rebase --autostash,
BANDEJA_opus, (0) primero, la forma de reportar del PROTOCOLO §10.8, sin
Claude-Session). Una unidad con A1.PAUSA al final.

(0) Evaluá la TASK contra el repo. En particular: por dónde entra hoy un
texto al corpus, en el canal y en los drivers, y si el autor ya viaja
hasta ahí (el canal sabe qué device publicó cada mensaje).

(1) Diseño, y A1.PAUSA antes de construir si toca algo de lo que sigue:
- el corpus guarda, al lado de cada texto, su autor tal como lo da quien
  lo ingesta, o UNKNOWN si no lo da. Un texto sin autor declarado es
  UNKNOWN, nunca un autor por defecto. Es la lección del 13 nov: la
  ausencia de una marca no es la marca de alguien (WORKFLOW §5.1);
- W NO cambia. Se sigue construyendo de las co-ocurrencias de los
  textos, sin autor. El autor es traza al lado, no un peso;
- lo único que se mide con él: el presente vertical por autor, es decir
  en qué órbitas del todo caen los textos de cada autor (COMPOSICION
  §4). Reportado, usado_para_regular = False, como el presente vertical;
- los corpus ya guardados no tienen autor: se leen como UNKNOWN y no se
  reescriben;
- qué se declara como sesgo: partido por autor, cada parte es más
  gruesa (con 40 textos y 4 devices, unos 10 por autor).

(2) Construcción, si el diseño no pausó: el cambio en CorpusService, el
paso del autor desde el canal, el reporte por autor en el panel de
Monitor, y los tests: uno que falle si un texto sin autor sale con un
autor que no es UNKNOWN, y uno que falle si W cambia por el autor (la
misma W con y sin autores, bit a bit).

Al final: la suite completa, en serie; el mecanismo corrido, si ya está
la unidad 1; el REPORTE en la BANDEJA; A1.PAUSA.
```

**Qué queda fuera:** W_A propia y G[V_A] (COMPOSICION §5), las perspectivas dentro de un device (el orden k_i, que delamor dejó para después), y cualquier cosa que regule.
