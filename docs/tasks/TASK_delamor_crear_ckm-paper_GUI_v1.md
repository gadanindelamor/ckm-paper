# TASK — delamor: crear `ckm-paper` y llegar al DOI, por la GUI

*Escrita el 1 dic 2026, 06:22 UTC / 03:22 GMT−3, por Code (Opus 5), **a pedido explícito de
delamor** (*"quizá si me das una TASK y voy haciendo yo, por la GUI, para que vayamos chequeando"*).
Normalmente las TASK las escribe Opus (PROTOCOLO §1); esta queda marcada como excepción pedida.*

**Para quién:** delamor, en el navegador. Cada paso son unos pocos clics y los valores están para
copiar. **Después de cada CP, me decís "listo" y yo chequeo desde el Codespace** antes de seguir.

**Lo que ya está decidido y no se vuelve a abrir:** el repo se llama `gadanindelamor/ckm-paper`; el
contenido **pasa como está**, menos los cinco archivos de terceros; MIT para el código y CC BY 4.0
para el paper y los documentos; los metadatos de la pregunta 3 del 29 nov. **El release sale de este
Codespace** (delamor, 1 dic).

**Lo único que falta decidir, y es tuyo:** cuál versión del paper se publica. Eso se elige en el CP4,
no antes.

---

## CP1 — crear el repo, privado

1. Entrá a **https://github.com/new**
2. **Repository name:** `ckm-paper`
3. **Description:** dejalo **vacío** (el README ya lo dice).
4. Elegí **Private**.
5. **No** marques nada de *Initialize this repository with*: ni **Add a README file**, ni
   **.gitignore**, ni **Choose a license**. La copia ya trae los tres.
6. **Create repository**.

**Por qué privado:** lo público es el release. Mientras sea privado podés mirar todo y nada queda
indexado afuera.

**Lo que chequeo yo:** que el repo exista, que esté vacío y que diga *Private*. Si el token del
Codespace no lo ve (es un token prestado, alcanza sólo para `ckm`), te pido que me pegues la URL y lo
chequeo con eso.

---

## CP2 — darle al Codespace permiso para pushear a ese repo

El token de este Codespace sirve **sólo** para `ckm`. Para que yo pueda pushear la copia hace falta un
token tuyo, guardado como **secret del Codespace** (nunca en el repo: es la regla del `.env`).

### CP2.a — crear el token

1. Entrá a **https://github.com/settings/personal-access-tokens/new**
   (es *Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new*).
2. **Token name:** `ckm-paper push`
3. **Expiration:** 30 días alcanza; se puede renovar.
4. **Repository access:** elegí **Only select repositories** → `ckm-paper`.
   **Sólo ese repo.** Que no pueda tocar nada más es la mitad del punto.
5. **Repository permissions** → **Contents**: **Read and write**.
   (**Metadata: Read** se marca solo. Nada más hace falta.)
6. **Generate token** y **copiá** el valor. Se muestra una sola vez.

### CP2.b — guardarlo como secret del Codespace

1. Entrá a **https://github.com/settings/codespaces**
2. En **Codespaces secrets** → **New secret**.
3. **Name:** `CKM_PAPER_TOKEN`
4. **Value:** el token que copiaste.
5. **Repository access:** marcá **`gadanindelamor/ckm`** (este Codespace).
6. **Add secret**.

### CP2.c — reiniciar el Codespace

Un secret nuevo **no aparece en una sesión ya abierta**. Hay que **parar y volver a arrancar** el
Codespace (no *Rebuild*): *Codespaces → … → **Stop codespace***, y volver a abrirlo.
**`/workspaces/ckm-paper` sobrevive** a un stop/start, y de todos modos la copia se rehace en el CP3.

**Lo que chequeo yo:** que la variable esté (`CKM_PAPER_TOKEN`, sin imprimir el valor) y que el push
de prueba funcione. **El valor no lo leo, no lo copio y no lo escribo en ningún archivo.**

> **Si preferís no crear ningún token:** se puede hacer al revés — yo armo la copia acá, la dejo
> comprimida, la bajás y la subís desde la PC. Son más pasos tuyos y por eso no es lo que recomiendo,
> pero es igual de válido y no depende de ninguna clave.

---

## CP3 — la copia, al repo (esto lo hago yo)

Con el CP2 listo, yo:

1. rehago `/workspaces/ckm-paper` desde el HEAD de ese momento (hoy `e4221c2`), menos los cinco de
   terceros, con `README`, `LICENSE`, `LICENSE-CC-BY-4.0`, `.zenodo.json` y `CITATION.cff`;
2. corro otra vez la suite y gitleaks sobre la copia, y te paso los números;
3. pusheo **un solo commit** a `main`, sin historia de `ckm`;
4. te digo qué quedó arriba, con el sha.

**Vos chequeás en la GUI:** que el repo tenga un commit, que el README se vea bien, y que GitHub
muestre el botón **Cite this repository** (lo da el `CITATION.cff`).

---

## CP4 — tu revisión y la versión del paper

**Acá decidís vos**, y es lo único que falta: **cuál versión del paper se publica.** La última
aprobada es la **v46**; el README y los metadatos de la copia ya apuntan a ella. Si elegís otra, yo
cambio tres líneas del README, el título y el abstract del `.zenodo.json` y del `CITATION.cff`, y
pusheo de nuevo.

Mirá el repo privado con calma. Lo que me marques lo corrijo antes de hacerlo público.

---

## CP5 — hacerlo público

1. En el repo: **Settings** → abajo de todo, **Danger Zone** → **Change repository visibility** →
   **Make public** → confirmás escribiendo el nombre.

**Por qué recién acá:** una vez público, queda indexable. De este paso para atrás todo es reversible;
de acá para adelante, menos.

**Lo que chequeo yo:** que el repo público tenga exactamente los archivos que medimos, y ningún
archivo de terceros.

---

## CP6 — Zenodo

1. Entrá a **https://zenodo.org/** con tu cuenta.
2. Arriba a la derecha, tu nombre → **GitHub** (el panel de la integración).
3. Buscá `ckm-paper` en la lista de repositorios y **prendé el interruptor** (*On*).
   - Si no aparece: **Sync now**. Si sigue sin aparecer, decime y lo miramos; **no sé si Zenodo lista
     repos privados**, y por eso este paso va después del CP5 — lo vamos a ver en pantalla, no lo doy
     por sabido.
4. **No toques los metadatos a mano todavía.** Los va a leer del `.zenodo.json` cuando hagas el
   release.

**Dato verificado hoy en la ayuda de Zenodo:** si el repo tiene `.zenodo.json` **y** `CITATION.cff`,
**Zenodo usa sólo el `.zenodo.json`**; el `.cff` queda para el botón de citar de GitHub. Los dos
nuestros están validados y dicen lo mismo, así que no hay nada que elegir ahí.

---

## CP7 — el release, y el DOI

1. En el repo: **Releases** → **Create a new release**.
2. **Choose a tag** → escribí `v1.0.0` → **Create new tag on publish**.
3. **Release title:** `v1.0.0`
4. **Describe this release:** una línea alcanza, por ejemplo *"First public release: paper v46 and the
   CKM instrument."* (ajustá la versión si en el CP4 elegiste otra).
5. **Publish release**.
6. Volvé al panel de Zenodo: en unos minutos aparece el DOI.
   - Si el release **falla**, Zenodo muestra el error en la pestaña **Errors** del panel. Los dos
     errores típicos son *"Extra metadata load failed"* (el `.zenodo.json` inválido) y *"Citation
     metadata load failed"* (el `.cff` inválido). Los nuestros están validados; si igual falla,
     pasame el texto del error.

**Lo que chequeo yo:** que el DOI resuelva, y que el registro diga autor, ORCID, título, palabras
clave y **CC BY 4.0** como quedó decidido.

---

## CP8 — el DOI, de vuelta al paper (esto lo hago yo)

Con el DOI: la sección **Code Availability** del paper y el PDF. Es la Fase D del plan de cierre.

---

## Lo que no hace esta TASK

- No vuelve a revisar qué archivos entran: **eso está cerrado** desde el 29 nov.
- No toca el repo privado `ckm`: ahí no se mueve nada.
- No borra la copia de la PC (`ckm___source\ckm-paper`): queda como traza del 29 nov.

---

## Dónde quedó — 1 dic 2026, 07:41 UTC / 04:41 GMT−3

**CP1 a CP7: cerrados.** El repo es público, el release `v1.0.0` está publicado sobre `36cab7b`, y
Zenodo emitió el DOI `10.5281/zenodo.24709992` con concept DOI `10.5281/zenodo.24709991`.
Registro: `DRAFT_REG_release_publico_ckm-paper_v1.md`.

**El CP8 cambió de manos** (delamor, 1 dic): el paper lo corrige **Opus**, no Code, porque
`docs/opus/` es de Opus. Code rehace la copia y la mide después, y delamor publica el `v1.0.1`.
Lo que Opus necesita saber está en la entrada del 1 dic 07:41 de `BANDEJA_code.md`.
