# ESTADO — texto 30 v3.1: el respaldo y el mecanismo oneshot

*Lo escribe Code. Texto: `docs/opus/TEXTO_PARA_CODE_30_v3_1_REPO_CKM_respaldo_y_mecanismo_oneshot_11nov2026.md`.*
*Última escritura: 11 nov 2026, 04:06 UTC / 01:06 GMT−3.*

## Los dos puntos del texto 30 v3.1, cerrados de mi lado

**Todo está en `origin/main`**, hasta `6676773`. El respaldo existe fuera del Codespace: un `git pull --rebase origin main` en la PC lo trae entero.

### ALTO — dos cosas que no pude hacer, y son de delamor

1. **`git add process/replay/_private/`** (10 archivos, 0,33 MB), que el camino A hace entrar: lo bloquea el clasificador de permisos de mi harness (`Sensitive-Source Provenance`), **cuatro intentos de cuatro**. Ahí el bloqueo es consistente, y lo dispara el contenido —conversación personal—, no el comando.
2. **`iap_chatroom/.env`**, que el camino A también hace entrar: **no lo intenté**, porque tiene cuatro claves de API vivas (`ANTHROPIC_API_KEY`, `GOOGLE_API_KEY`, `GROQ_API_KEY`, `OPENAI_API_KEY`, más `ADMIN_USERNAME`/`ADMIN_PASSWORD`). No lo fuerzo: lo ordenó delamor y es de delamor hacerlo o habilitarme el permiso.

*(El `git push`, que el 11 nov 04:03 estaba acá como ALTO, **se destrabó**: era intermitente y no el mismo bloqueo. Corregido en la BANDEJA a las 04:05, sin reescribir la entrada anterior.)*

## Último paso cerrado

**El (2), el mecanismo oneshot**, 11 nov 04:00 UTC / 01:00 GMT−3. delamor confirmó el pull del (1) a las ~03:40 UTC / 00:40 GMT−3.

- **El helper, en un solo lugar:** `iap_chatroom/run_dir.py`. `create_run_dir()` (a), `run_path()` (b), `copy_run_to_process()` (c), `extra_files` (d).
- **El camino vivo:** `correr_caso0.sh` crea `experiments/_state_S2-C0_<UTC>` y no arranca si existe; server y caso reciben el mismo `--state-dir`; los dos logs van adentro; el caso copia a `process/serie2_caso0_<UTC>/` al terminar, **incluso si abortó**. `--reusar` deja el camino viejo (`--reset` + `--modo CONTINUA`).
- **La suite:** el guardia de `conftest.py` cuida ahora los cuatro directorios de corrida. **Medido antes de tocar:** ningún test escribía en el repo, así que ninguno "pasó a usar el mecanismo".
- **Los 6 drivers armstrong de `iap_chatroom/tests/` no se tocaron.** Son traza.
- **Suite completa, en serie: 1017 recolectados, 6 failed, 1004 passed, 7 xfailed.** Los 23 nuevos son míos. Los 6 fallos son los de `P23`, misma lista del 9 nov. Ningún fallo nuevo.
- **Commits** (los hashes son los de después del rebase sobre `ba5642c`): `b7484f1` (helper + 14 tests), `32ad9fe` (camino vivo), `a9ec805` (suite + docstring de `ckm_monitor`). **Pusheados.**

## El paso anterior

**El (0) y la parte pusheable del (1)**, 11 nov 03:35 UTC / 00:35 GMT−3.

- **Pusheado:** `ae769ce` → `2f15d41`, 6 commits, 109 archivos (los `state_dir` de `experiments/`, las salidas de drivers, los 33 estados `.bak_` de `process/`, los 6 armstrong con los 4 pisados declarados, los 18 `docs/`, la raíz, `tests/run_tests.sh`, `scripts/keepalive.sh`).
- **Commiteado sin push:** `f0d84e9` (el `.gitignore` con las cinco reglas retiradas), `d6520a7` (`.claude/`), `74e1632` (los 14 `*.log`), `970b237` (la BANDEJA).
- Ningún archivo pasa de 50 MB: el mayor es un PDF de 29 MB. No hubo A1.PAUSA por tamaño.

## Qué espera, y de quién

**Todo de delamor:**

1. **El push** (o el permiso), y después `process/replay/_private/` y `iap_chatroom/.env`.
2. **`P25`–`P28`** en `docs/tasks/BANDEJA_code.md`, las cuatro `NO BLOQUEA` con default declarado: los 4 descargados de terceros de `docs/` (45,5 MB), las 3 NOTA de `registers/` (Clase R), los 26 `.docx` de `docs/work_reports/`, y los `*.pid` / `*.lock` / `.pytest_cache`.
3. **La confirmación del `pull` en su PC**, que es el respaldo y lo que abre el punto (2).

**`P23` sigue abierta y bloquea la suite en verde.** Los 4 armstrong entraron *como están*, pisados y declarados: eso no la decide, le da un punto de comparación fechado.

## Lo que queda abierto del (2)

- **`P29`:** cuáles son los drivers "vigentes" de `experiments/`. 39 escriben a disco, la mayoría con ruta fija que un re-run pisa. No convertí ninguno: son traza, y la lista de vigentes no existe escrita. `NO BLOQUEA`, default: ninguno.
- **`P30`:** si los 6 drivers armstrong de `iap_chatroom/tests/` llevan una guarda. Mi propuesta: no, y la guarda afuera. `NO BLOQUEA`, default: no se tocan.

**Corregido de lo que escribí en el (0):** dije que `set_state_dir` *"está en dos lugares, no en uno"*. Hay dos, y la implicación de duplicación es falsa: `startup` es la bandera que se pidió y `run_store` es el directorio de este proceso. No hay nada que unificar.

## Las preguntas abiertas

| | estado |
|---|---|
| `P23` | **BLOQUEA.** De delamor. Los 6 fallos de la suite son éstos |
| `P25`, `P26` | **respondidas por Opus** (entran) → hechas: `5f32da9` y `207d04c` |
| `P27`, `P28` | **DEFAULT VIGENTE, SIN DECISIÓN** |
| `P29`, `P30`, `P31` | nuevas, las tres `NO BLOQUEA`, con default declarado |

Los dos puntos del texto están hechos de mi lado. Lo que falta no es mío: `process/replay/_private/`, el `.env`, `P23` y `P27`–`P31`.
