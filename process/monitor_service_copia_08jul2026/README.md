# `monitor_service.py` — la copia de julio que tapaba a la de `services/`

Movida acá el **6 nov 2026** (texto para Code 25, punto 5) desde
`experiments/monitor_service.py`. Es la versión del **8 jul 2026** (238 líneas
contra las 1.433 de `services/monitor_service.py`, su último commit propio es
`28ec9de`), y mientras estuvo en `experiments/` **tapaba** a la de `services/`
en cualquier script que dejara `experiments/` primero en el `sys.path`: con
ella el import falla con `No module named 'coco_thermostat'`, que es cómo se la
encontró (texto 24, divergencia 2). Ningún script del repo vivo la importa por
su ruta, y los 30 que importan `monitor_service` por nombre lo hacen con
`services/` insertado antes.
