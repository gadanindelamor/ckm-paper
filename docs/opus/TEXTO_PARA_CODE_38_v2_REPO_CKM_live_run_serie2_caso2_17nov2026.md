# Texto para Code — 38 v2 — repo ckm — el vivo serie2_caso2 — 17 nov 2026 (Opus 5.5)

*De dónde viene:*
- ***Reemplaza entero al texto 38** (22:21 UTC / 19:21 GMT−3). Agrega el punto 0, que pidió delamor: verificar antes del vivo los puertos y las URLs de las dos GUI. El 38 queda como traza.*
- *delamor, 17 nov (19:1x GMT−3): *"vamos a correr un vivo, y luego actualizamos el paper"*.*
- *Es el primer vivo con las métricas del texto 37 adentro y con la GUI de seguimiento (texto 36). Qwen no va: delamor, 16 nov, *"si a Qwen no lo incluimos más, es mi opinión; si no hay más opciones, bueno, veremos"* (BANDEJA_opus, 16 nov).*
- *El nombre: el del 16 nov fue `serie2_caso1`, así que éste es `serie2_caso2`. Los artefactos van a decir `caso0` / `S2-C0` como el anterior: la constante vive en el instrumento, y renombrar es otra TASK.*
- *Escrito a las 22:11 UTC / 19:11 GMT−3.*

```
Code: texto 38 v2 (reemplaza al 38). El vivo serie2_caso2, ahora. Por favor.

- En el Codespace, el git pull --rebase --autostash y el push los hacés
  vos. Nada de git mientras el vivo corre.
- Leé docs/tasks/BANDEJA_opus.md antes de arrancar.

0. Antes del vivo, las dos GUI (delamor): que la del device humano
   responda en el 7860, ruta /ui/ (server.py la monta ahí), y la de
   seguimiento en su puerto (7861 por default en tracking/app.py); que no
   choquen, y que las dos URLs reenviadas por el Codespace se abran desde
   afuera. Pasale a delamor las dos URLs en la BANDEJA antes de disparar.
   Cómo lo verificás (el server arranca adentro de correr_caso0.sh) lo
   decidís vos y lo declarás. Si deja una carpeta oneshot, queda. Durante
   el vivo nadie publica desde la UI del device humano.
1. El caso es iap_chatroom/tests/test_caso_serie2_caso0.py, con
   iap_chatroom/correr_caso0.sh. Nombre del vivo: serie2_caso2 (el
   anterior, serie2_caso1, fue el del 16 nov). No toques código para el
   nombre: los artefactos dicen caso0, y se declara en el registro.
2. Qwen no va (delamor). El device D conserva su perspectiva: elegí un
   modelo gratuito que responda en el --check y no sea Qwen, y declaralo
   en el comentario de DEVICES, con fecha y razón. Es operativo, lo
   decidís vos. Si ninguno responde, no corras: avisá en la BANDEJA y
   A1.PAUSA.
3. Lo demás, como el 16 nov: los otros tres devices sin cambios, la línea
   del campo del device sin cambios, ninguna intervención durante el
   vivo. El gate corre: si frena, no lo atravieses, reportá y A1.PAUSA.
4. --check (4 llamadas) y después el vivo.
5. La GUI de seguimiento, en modo en vivo, mientras corre: es su primera
   prueba contra un vivo de verdad. Sólo lee. Si falla, no toques el vivo:
   anotalo y seguí.
6. Al terminar:
   - la verificación de los disparos de COCO (la regla de
     coco._classify_zone contra la traza, evaluación por evaluación): si
     ya existe como comando, correla; si no, medila como el 17 nov y
     dejala en el registro;
   - la exportación estática de la GUI para este vivo, en docs/tasks/;
   - el registro: el commit, el diff medido desde el vivo del 16 nov
     (6d21c49), las versiones del stack y los modelos con sus
     proveedores. Lo que el código del repo cumpla no vale como verdad
     de la corrida: el stack no es nuestro.
7. El reporte va a la BANDEJA con lo que sí, lo que no y lo que no sé.
   Commits nombrando archivos, sin la línea Claude-Session.
```
