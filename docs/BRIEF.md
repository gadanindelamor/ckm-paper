
## 📁 BE — Backend Execution Framework

Es el **framework de orquestación principal**. Implementa un loop **Observación → Decisión → Acción (ODA)** y tiene las siguientes características clave:

**Estructura:**
- `enviroment/` — Orquestador central
- `contexts/` — Contextos de ejecución (ej: `PeacePrayerGameContext`)
- `calls/` — Sistema de eventos, funciones y requests a APIs (OpenAI, ElevenLabs)
- `devices/` — Dispositivos abstractos (cámara, TTS, chatbot, videojuego)
- `dyncode/` — Gestión dinámica de clases y módulos
- `utils/` — Logging, math, env vars

**Tecnologías:** Pygame, OpenAI GPT-4o Vision, MediaPipe, OpenCV, ElevenLabs, Instructor

---

## 📁 BEGAME — Peace Prayer

Es el **juego 2D tipo space shooter** controlado por movimientos de cabeza y boca via webcam, construido sobre BE Framework.

**Estructura:**
- `peace_prayer/` — Módulo del juego (game loop, player, enemies, HUD, etc.)
- `be/` — Copia embebida del BE Framework

**Controles:**
- Inclinar cabeza → mover nave
- Abrir boca → disparar misil
- `ESC` / `ENTER` / `SPACE` → navegación

---

## 🔗 Relación entre ambos

`BE` es el **cerebro/orquestador**, `BEGAME` es la **aplicación concreta** que lo usa. El juego se puede lanzar de dos formas:
```bash
python -m begame.peace_prayer.app   # directo
python -m begame.berun              # vía BE Framework (con IA)
```

¿Qué necesitás hacer con estos proyectos?