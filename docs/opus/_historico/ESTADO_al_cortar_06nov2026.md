# ESTADO al cortar — 6 nov 2026 (Opus 5.5, Cowork)

La traza está en `docs/opus/decisiones_en_el_acto.md`, del 5 nov (tarde) y del 6 nov. El ESTADO anterior es el del 5 nov.

## Lo que vale ahora
- **El paper es la v41, confirmada por delamor** (`docs/opus/PAPER_Landscape_Driven_Device_v41_borrador_opus.md` y `…_print_opus.md`). Viene de la v40.1 de delamor y suma:
  - los Acknowledgments pulidos, con delamor al final y "experiences";
  - lo que se tomó del review de GPT: la convergencia de los conteos dicha con su velocidad, y el 0,6 % del abstract con sus condiciones;
  - el −21,8 % del abstract declarado como de una sola semilla, con el sesgo esperado por la identidad del plug-in;
  - los números del texto 25: el empate con ε, y ningún signo cambió.
- **El texto 25 está cerrado por Code** (6 nov, 972 passed): ε en el empate, los docstrings, P18, el intermitente con vueltas declaradas, la copia de `monitor_service` en `process/` y la regla de CONVENTIONS ("una anomalía conocida se declara donde se observa, fechada").
- **P19, P20 y P21** están relevadas a `docs/tasks/DECISIONES_opus.md`.
- **Hay una regla nueva para Opus** (5 nov): todo estado (repo, BANDEJA, archivos) se reporta con la hora y con cómo se miró, y antes de actuar sobre un estado heredado se vuelve a mirar.

## En curso
- **El vivo: texto 26**, serie2_caso0 intento 6, con orden de delamor (6 nov). Lo corre Code. Antes del vivo preserva y trackea los estados de los intentos 4 y 5; después, el del 6. Va a n_runs = 200. El REG borrador irá a `docs/REG_borrador_serie2_caso0_intento6.md`, y el reporte a la BANDEJA.

## Lo que sigue
- **Leer el reporte del vivo** cuando llegue: es información, no se interpreta.
- **Lo que queda del texto 19:** `cases/`, el state_dir propio, la regla amarrete y los 11 archivos. No frena nada; se escribe cuando haga falta.
- **El review frío de la v41**, si delamor lo quiere.

## Raro
- **En `.git` hay más de 150 bloqueos `stale-*`** (el permiso de borrado no dura entre turnos). Son inofensivos.
- **En `ckm___source/_to_delete/` hay seis archivos:** los cuatro `.tmp` de la v40, `ckm_index.lock` y `ckmdatasets_index.lock`. Los dos `.lock` no se sabe de qué sesión son.
- **El 5 nov Opus hizo amend de un commit ya pusheado,** y por un momento la rama divergió. Se arregló. Desde entonces no se usa amend.
