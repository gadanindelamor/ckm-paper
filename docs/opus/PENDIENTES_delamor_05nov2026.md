# Pendientes, al 5 nov 2026 — lo que espera a delamor, lo que Code viene marcando, y lo barato (Opus 5.5)

*Pedido de delamor (5 nov): "ver en las BANDEJAS y decisiones si aparece algo [que Code viene señalando sin decisión o sin consideración], y sumarle pendientes míos". Fuentes: `docs/tasks/BANDEJA_code.md`, sobre todo los reportes del 29 oct al 5 nov; `docs/opus/decisiones_en_el_acto.md`; `PENDIENTES_delamor_30oct2026.md` (parte C); `REVISION_DEFS_v20_…_30oct2026.md` §7 y §11; el bloque de la v39; `KIMI_REVIEW_REPORT_PAPER_v39_print.md`. Reemplaza al del 30 oct, que queda como traza.*

---

## 1. Lo que Code viene marcando

| # | qué | desde | dónde | qué falta |
|---|---|---|---|---|
| 1 | **Los textos 17, 18 y 19 nunca se corrieron.** Implementan P17 (`--check` sin `--reset`), P18 (el vivo anclado a `process/`), P14 (IAP declara estado, puerto y host) y los docstrings del instrumento. Quedaron "hasta saber qué respaldo necesita el paper" (28 oct). | 28 oct | decisiones l.458; BANDEJA 4 nov (texto 22 v2: "No implementé P17, P18 ni los textos 17 y 19") | **delamor:** si se corren ahora. Antes, Opus los verifica contra el repo de hoy (cambió mucho). |
| 2 | **P19 A, la forma.** La regla de empate: el código cumple h = 0 ⇒ conserva, también con decimales. Decidida por delamor el 30 oct ("AMBAS A y B"); la forma la arma Opus desde CRITERIOS §4. | 30 oct | BANDEJA 5 nov (ARRANQUE de Code) | **Opus:** escribir el texto. Code midió el costo: 13–22 % de los estados toman otro camino en float64. |
| 3 | **P19 y P20 sin relevar a `docs/tasks/DECISIONES_opus.md`.** Code las ve decididas en `decisiones_en_el_acto.md` y no las releva sin pedido. | 5 nov | BANDEJA 5 nov | **Barato:** una línea en el próximo texto. Opus lo decide. |
| 4 | **El vivo** no se corre sin tu orden. Antes, el idle timeout del Codespace tiene que ser de 60 min o más. | 29 oct | BANDEJA 29 oct, A1.PAUSA | **delamor:** cuándo, y con qué. |
| 5 | **E1, el `state_dir`:** "lo que es traza se mueve a `process`… tal vez también SALTA el proyecto". Quedó como intuición abierta. | 27 oct | decisiones l.388 | **delamor.** |
| 6 | **§4.3.2 del paper (E3):** sus números son de `0e042ac` y no se reproducen con la extracción de hoy. La v36 ya trae los dos. Falta decidir la frase. | 29 oct | BANDEJA 29 oct | **delamor.** |
| 7 | **Un test intermitente:** `test_oda_continuo::test_una_decision_por_vuelta…` depende de 40 ms de reloj. Falló 1 de 3, una sola vez. | 4 nov | BANDEJA 4 nov | **Barato:** que dependa del clock del canal y no del reloj. Opus lo decide. |
| 8 | **`experiments/monitor_service.py`,** una copia del 8 jul, tapa a la de `services/` según el orden del `sys.path`. | 5 nov | BANDEJA 5 nov | **Barato:** moverla a `process/` como traza. Opus lo decide. |
| 9 | **El comentario de `monitor_service.py:322-324`** ("qué entra a Δ_r NO cambia todavía") ya no dice lo que hace el código. Anotado tres veces, sin tocar. | 31 oct | RELECTURA §3; BANDEJA 4 y 5 nov | **delamor:** si los docstrings y comentarios que divergen se corrigen ahora o en el plan de cierre ("no se emprolija" fue para PEP, no para lo que miente). |
| 10 | **Las W de §4.3.1 no están congeladas,** y las de hoy son otras: la tabla de validación del paper no se puede reproducir. | 4 nov | BANDEJA 4 nov (texto 23) | **delamor:** qué dice el paper de esa tabla (fecharla, NEWTON). |
| 11 | **`tests/run_tests.sh` está sin trackear a propósito** (`cda1ecd`), y el paper lo cita en §6 como la forma de correr la suite. | 3 nov | chat 3 nov | **Barato:** trackearlo o citar `python -m pytest tests`. **delamor.** |

## 2. Tuyos, por área (orden: instrumento, paper, IAP, infraestructura)

### Instrumento
12. **¿`services/analytics.py` pesa cada atractor por su masa?** (CRITERIOS C.4–C.5.) La recomendación de Opus es que sí.
13. **Los rótulos abiertos:** `expulsados` (desde el 8 oct; el paper dice *"expelled"*), `OPERADOR_STOP_COCO`, Gatekeeper, los verbos de "agregar un nodo" y los prefijos BABEL. ¿Vale para todos el "no se renombra nada" del 10 oct?
14. **La referencia de calibrate.** Ya está decidido medir la diversidad respecto del presente vertical (4 nov), y COCO ya lo mide (texto 24). Falta decidir si los umbrales de COCO pasan a ser una fracción del espacio hasta el piso, y cuándo.
15. **El gate que simula sin decidir** (el C2 del Gatekeeper, 4 nov): ¿se hace?

### Paper
16. **Lo que dejó el bloque de la v39:** §4.1.6 declara la extracción v1 y el código hace la v2; el docstring de `extremo_colapso` dice *"N_eff → 1"*; el test de Goles no fija la regla de desempate.
17. **El review de Kimi del v39:**
    - **M5**, el permiso del IAC: es la condición antes de publicar;
    - **M1**: ya medido, ver la fila 10;
    - **M2**: Simpson ya está en el panel; falta qué dice el paper;
    - **M3**: la ruta de escala, con N = 146 en el techo;
    - **M4**: una oración agregada sobre COCO;
    - la **meta-nota**: el ciclo de reviews como condición en §3.2, y Kimi en los Acknowledgments.
18. **El review frío del v34**, en lo tuyo: "field" con tres sentidos (ítem 1); §3.3 y §7.6 (ítems 18 y 28); contra qué estimadores se ubica el aporte, Chao1 o Good–Turing (ítem 34); la literatura de KR 2023–2026 (ítem 27 / R8).
19. **¿Entran SALAMANCA y Néel? ¿Entran los criterios de W sola (D.1–D.4)?**
20. **Los Acknowledgments,** que son tu voz: dicen *"verified all references"* con R9 pendiente, y no nombran a Claude Opus 5 (Code) ni a Kimi.

### IAP
21. **El vivo** (fila 4) y lo que se mide en él: el panel ya trae Simpson, el contexto de calibrate y el presente vertical.

### Infraestructura y cuenta
22. **La verificación en dos pasos de GitHub,** pendiente del celular.
23. **Del registro de seguridad, confirmar:** el login desde Android del 21 jun, la passkey borrada el 9 oct y el pago con cambio de plan del 21 oct.
24. **`contexto_claude/PENDIENTES_delamor_30oct2026_con_lo_pegado_del_chat_03nov2026.md`,** para revisar juntos.

## 3. Ya resuelto desde el 30 oct (no vuelve a pedirse)
- **El criterio de calibrate:** sigue el colapso; el del máximo, no (4 nov). Ahora se llama `se_para`.
- **El REG del intento 5** está en `registers/` (2 nov).
- **El Codespace** está activo.
- **P20, la noreply** (3 nov).
- **3 (a) y 4 (b) del texto 24,** aceptadas por Opus (5 nov).
- **Contra qué medir la diversidad:** el presente vertical (Opus, por delegación, 4 nov).
- **La estrategia de límites de uso,** derogada (4 nov).

## 4. Lo barato, que Opus decide y puede ir junto en un texto corto para Code
- Relevar P19 y P20 a `DECISIONES_opus.md` (fila 3).
- El test intermitente, con el clock del canal en vez del reloj (fila 7).
- Mover `experiments/monitor_service.py` a `process/`, como traza (fila 8).

**No se escribe ningún texto hasta que delamor lo diga** (4 nov: pensar y diseñar antes).

---

## 5. Lo que respondió delamor (5 nov), juntado por Opus
- **Textos 17, 18 y 19:** Opus los evalúa contra el repo de hoy y contra lo que el paper necesita ahora (*"las necesidades del paper ya deberían estar cumplidas, o casi"*), y dice qué sigue haciendo falta, qué ya está y qué sobra.
- **P19 A, la regla de empate:** *"problema de representación… se declara. Si el arreglo es barato en impacto lo considero"*. El arreglo barato es una tolerancia ε declarada en `relax_orbit`: una línea, y el impacto ya está medido (N_eff de −0,057 a +0,014, ningún margen cambia de signo). Falta el sí o el no.
- **El vivo:** espera.
- **`analytics.py`:** no es determinante, y el paper no lo usa. Se deja.
- **El review frío del v34:** suspendido. Opus mantiene una sola cosa, que no viene de ese review: §4.1.6 declara la extracción v1 y el código hace la v2.
- **Kimi:** queda M5, el permiso del IAC, como condición para publicar.
- **Acknowledgments:** de acuerdo. Opus arma un borrador con R9 (*"verified all references"*), Claude Opus 5 (Code) y Kimi. Es la voz de delamor.
- **Criterio para la capa de abajo** (las librerías, los decimales, el orden de las operaciones): *"un gap declarado no es un gap concedido… concederlo sería ocultarlo"*. Se declara una vez en el paper, no se persigue, y sólo se mira si una afirmación central depende de él. Hasta hoy, ninguna depende. Demostrar que el código cumple la matemática *"es un proyecto en sí mismo"* y queda fuera del alcance del paper, declarado en sus límites. El paper apunta a N_eff como estimador, a la validación numérica y a IAP como observación.
- **No abrir lo que no es determinante.**

## 6. Lo que queda de delamor, después de hoy
1. **P19 A:** sí o no a la tolerancia ε.
2. **M5:** el permiso del IAC (Data Availability).
3. **El borrador de los Acknowledgments,** cuando Opus lo arme: ajustarlo con tu voz.
4. **§4.1.6 (v1 contra v2) y la tabla de §4.3.1** (sus W ya no existen): el OK para que la próxima versión las feche y las corrija.
5. **La cuenta:** la verificación en dos pasos, y confirmar los tres eventos (Android del 21 jun, passkey del 9 oct, pago del 21 oct).
6. **`run_tests.sh`:** trackearlo, o que el paper cite `python -m pytest tests`.
