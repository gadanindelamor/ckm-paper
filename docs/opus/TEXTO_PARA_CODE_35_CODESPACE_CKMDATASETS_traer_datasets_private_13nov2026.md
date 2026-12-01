> **RETIRADO el 14 nov 2026 (05:42 UTC / 02:42 GMT−3). No se pega.** delamor: *"no irá a ver a ninguna instancia"*. El texto nació de un error de Opus, la línea de `CLAUDE.md` del 11 nov, y no de algo que faltara en `ckmdatasets`. Allá la operación fue entrar y terminar, y su traza son los sha256 del REG. Lo que se corrigió es la línea (`CLAUDE.md`, 14 nov). Este texto queda como traza.

# Texto para Code — 35 — Codespace ckmdatasets — traer process/datasets_private/ al repo ckm — 13 nov 2026 (Opus 5.5)

*De dónde viene:*
- *`CLAUDE.md` (11 nov, camino A) dice que `process/datasets_private/` entra al repo, pero la carpeta nunca estuvo en el Codespace de `ckm`.*
- *Nació el 23 oct en el Codespace `ckmdatasets`, dentro de su clon de `ckm` (`/workspaces/ckm`), con las 8 W de fourforums v8n, su manifest y el JSON de resultados. La fuente es `registers/REG_ckm_W_fourforums_v8n_2026-10-23.md`, l. 8–22, con los sha256.*
- *delamor, 13 nov: *"ckmdatasets existe. sí"*. Opus lo lee así: por el camino A, lo que se generó se trackea, y el repo es privado para siempre. Si delamor quiso decir otra cosa, este texto no se pega.*
- *Lo verificó Opus contra el repo de la PC en `7a481db`, a las 04:42 UTC / 01:42 GMT−3.*

```
Code: texto 35. Esta vez en el Codespace ckmdatasets, sobre su clon de
ckm (/workspaces/ckm). Traer process/datasets_private/ al repo ckm, que
es privado. Por favor.

Cómo, por favor:
- Trabajás sólo en /workspaces/ckm. El repo ckmdatasets no se toca.
- Las horas, de date -u, en UTC y GMT−3. Commits nombrando los archivos;
  sin la línea Claude-Session.
- No se corre nada: ni drivers, ni la suite, ni ninguna medición.

(0) Antes de tocar nada, y reportalo:
- ls -la process/datasets_private/ y todo lo que haya adentro, con
  tamaños.
- git status -sb y git log --oneline -3 del clon. Es de octubre, y
  puede tener cambios o commits locales que nunca subieron.
- Si hay commits locales sin push, o cambios sin commitear fuera de
  process/datasets_private/, A1.PAUSA: listalos y no hagas nada más.
  Pueden ser traza de esa sesión, y decidir qué hacer con ellos es de
  delamor.

(1) Verificar antes de traer:
- el sha256 de cada W contra manifest_v8n.json, y los de
  registers/REG_ckm_W_fourforums_v8n_2026-10-23.md (los vas a tener
  después del pull). Si alguno no coincide, A1.PAUSA;
- que no haya adentro nada que no sea W, manifest o resultados: el mapa
  de ids (nodes_map_v8n.json) no se copió nunca (REG l. 9). Si aparece,
  A1.PAUSA, porque eso sí identifica autores del IAC.

(2) Traer:
- git pull --rebase --autostash origin main. La regla del .gitignore que
  ignoraba la carpeta ya se retiró en main (d910f74, 11 nov).
- git add process/datasets_private/ (sólo eso), commit nombrando los
  archivos, y push.
- Una entrada en docs/tasks/BANDEJA_code.md: lo que había, los sha256,
  el commit. Si el pull trae conflictos en la BANDEJA: git rebase
  --abort, A1.PAUSA.

Al final: A1.PAUSA. Este Codespace no vuelve a usarse para ckm después de
esto, salvo que delamor diga otra cosa.
```

**Para el repo público:** esta carpeta no entra nunca. Es un derivado del IAC, igual que `process/replay/_private/`.
