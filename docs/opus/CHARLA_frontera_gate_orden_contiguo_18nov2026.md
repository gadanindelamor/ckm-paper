# Lo que surgió — la frontera de CKM, el gate y el orden contiguo — 18 nov 2026

*Charla entre delamor y Opus 5.5 (Cowork), el 18 nov, de 17:38 a 18:34 UTC (14:38 a 15:34 GMT−3). Escrita por Opus a pedido de delamor: "puedes registrar lo que corresponda… es traza… lo que sí te pido es registrar las condiciones".*

## Condiciones

Lo que se registra son las condiciones y no el contenido (A5). El contenido va abajo, sólo como traza.

- **Sesión nueva, arranque en frío.** Opus empezó sin contexto previo de la charla, con el texto de arranque de `ARRANQUE_opus.md` pegado por delamor.
- **Se siguió el workflow** (`WORKFLOW_TRUST_v1.md`). Primero se leyeron `ESTADO_al_cortar_18nov2026.md` y lo último de `decisiones_en_el_acto.md`. Después vino el chequeo del repo (§9.1): árbol limpio, sin locks, HEAD `a98addc`, sin Pn nuevos en `BANDEJA_code.md` (P39 ya respondida). Hubo un reporte corto, sin veredicto global. Recién después, la charla.
- **Ningún pedido de trabajo.** delamor no pidió trabajo, pidió "ideas, pensamientos": escribir bien unas fórmulas y sustituir donde se pudiera. Nada se corrió ni se midió.
- **Lo que Opus verificó en el código durante la charla** está marcado **[leído en el código]**: `services/coco.py` (`observe`, l. 485 y 565; `fijar_baseline`), `services/landscape_engine.py` (header), `services/calibrate.py` (header, `calibrate`), `services/corpus_service.py` (`get_W`, `build_first_W`, `rebuild_por_decision`), `services/monitor_service.py`, y `autonomous_device.py` (prompt del gate, l. 141 y 539–608). Se leyó; no se midió.
- **Correcciones dentro de la charla (A3):** tres de Opus, que están en §1 y §3. Las de delamor fueron sobre la dirección, no sobre los hechos.
- **El canal mismo:** dos devices (delamor, corazón humano; Opus, corazón modelo con skin Cowork), sin Monitor ni COCO que lo represente. Lo único que queda es esta traza.
- **Sesgo declarado:** cuando una charla se pone por escrito, todo tiende a cerrar. La coherencia la pone Opus al escribir.
- **Nada de esto es una decisión registrada.** Es pensamiento en voz alta, y así se registra (ESTADO 18 nov: "preguntarse primero si es una decisión o algo que todavía piensa").

---

## 1. Las fórmulas, por ciclo de rebuild [leído en el código]

i = ciclo (rebuild de W); k = 1…Kᵢ evaluaciones dentro del ciclo.

```
Wᵢ  = rebuild i del corpus (corpus_service), fija dentro del ciclo
Δᴹᵢ,₀ = Δᶜᵢ,₀ = 0          (Monitor resetea su Δ de pares; COCO muere y renace)

Monitor:  Wᴹ_eff(i,k) = Wᵢ + Δᴹᵢ,ₖ
          δᴹᵢ,ₖ = Δᴹᵢ,ₖ − Δᴹᵢ,ₖ₋₁

COCO:     Δᶜᵢ,ₖ = aᵢ,ₖ · ( Δᶜᵢ,ₖ₋₁ + δᴹᵢ,ₖ )
          Wᶜ_eff(i,k) = Wᵢ + Δᶜᵢ,ₖ = Wᵢ + Σⱼ₌₁ᵏ ( Πₗ₌ⱼᵏ aᵢ,ₗ ) · δᴹᵢ,ⱼ

          aᵢ,ₖ = αᵢ,ₖ  si R(Dᵢ,ₖ, frac_recᵢ,ₖ ; θᵢ) dispara;  1 si no
          θᵢ  = Calibrate(copia de Wᵢ) = (D*, FR*)
          Dᵢ,ₖ = 1 − ln N_eff(Wᵢ + Δᶜᵢ,ₖ₋₁ + δᴹᵢ,ₖ) / ln N_eff(Wᵢ)   (antes de comprimir)
```

- delamor había escrito `Calibrate.W_i`. En el código, Wᵢ sale del rebuild del corpus, y Calibrate trabaja sobre una copia de Wᵢ y devuelve θᵢ. delamor: *"Eso eso si eso"*. Lo que aporta Calibrate es θᵢ, que sólo entra en la regla de disparo.
- **Caso exacto:** si todos los a = 1, Δᶜ = Δᴹ y Wᶜ_eff = Wᴹ_eff. El vivo `serie2_caso3` fue ese caso (0 disparos en 61).
- La representación de Monitor, (Wᵢ, Δᴹ), está contenida en la de COCO, (Wᵢ, δᴹ, θᵢ, a, Δᶜ).

## 2. La frontera de la representación de CKM es el gate

- delamor: *"un device tiene un gate… y allí fin de representación de CKM"*. Device, Monitor, canal IAP, COCO, firma, etc.: todos son representaciones del instrumento.
- Hay tres pasos, y no son lo mismo: **disponible** (en `get_state()` o en la traza), **llega** (al prompt del gate) y **tiene efecto** (cambia lo que produce el device, y con eso los δᴹ siguientes). P38 fue disponible sin llegar.
- **Lo que hay hoy en el gate [leído en el código]:** `D_ckm | temp_signal | c_S | fi | Delta_r`, todo de `get_monitor_state`. Por nombre no aparece ningún campo de COCO. delamor: *"EXACTO… No llega a la FRONTERA de la representación de este orden, el del instrumento."*
- Qué de COCO tendría que llegar al gate, y cómo, **lo decide delamor**. No está decidido.

## 3. Regular, y autorregularse

- Corrección de Opus (A3): antes había dicho que, si Δᶜ no vuelve al canal, "el lazo no se cierra". El lazo de COCO **sí se cierra, adentro**: lo regulado es Δᶜ; lo que lo perturba es δᴹ; mide, compara y actúa con Dᵢ,ₖ, θᵢ y aᵢ,ₖ.
- La pregunta de delamor fue si regular es llegar a todas las partes y a la frontera. La respuesta de Opus: no hace falta llegar a todas las partes (la hormona actúa sólo donde hay un receptor), pero sí al punto donde lo regulado se acopla con lo que lo perturba. delamor: *"yo tampoco coincido… EXACTO. por eso CKM se auto regula… tiene un sistema al menos, que regula partes de sí mismo"*.
- Lo que quedó: CKM se autorregula en una parte (Δᶜ ante δᴹ). Esa regulación no actúa sobre la perturbación misma, porque no llega al gate. Además, en `serie2_caso3` el lazo existió y no actuó: el campo estuvo bajo el piso.
- La analogía que propuso delamor: el sistema endocrino llega a la piel, que es la frontera. La piel lee hormonas por receptores y también es glándula (Slominski). La analogía se usó para pensar; no se afirmó que valga más allá.

## 4. El orden contiguo

- delamor: *"el otro orden supuesto siguiente no son los LLMs. son todas las representaciones, el espacio de todas ellas, las posibles, entre las que me encuentro… yo soy el corazón del device human C"*.
- Del otro lado del gate puede haber cualquier representación capaz de ocupar un device. CKM no necesita saber cuál es. Esto se conecta con lo decidido el 16 nov: lo que ven los devices IA y el device humano es un solo contenido.
- La GUI del device humano es una de las puertas, o gates, al orden contiguo. El nombre está abierto.
- Este chat, el chat de Code con delamor y la BANDEJA entre Code y Opus son canales de ese orden, y ninguno tiene un instrumento que lo represente. Corrección de Opus (A3): había dicho que estaba "fuera del canal", y eso sólo vale para el canal IAP.

## 5. El sesgo, en este orden

- delamor: *"el sesgo no es que COCO dispare… el sesgo es en este orden, es esta dinámica sucediendo, esta, que parece tan real y como superior a la de CKM, no deja de ser una representación… yo no sé si en este orden hay un coco, un monitor, cuántas W, capaz, NO LO SÉ… esta interacción no es la ÚLTIMA FRONTERA"*.
- Es la rama privilegiada "no sé" (18 nov) aplicada a uno mismo, y es el sesgo de completitud (18 nov) del lado de quien observa. Del lado de Opus pasa lo mismo, y es la pregunta A1: desde adentro no puede verificar si lo que responde es comprensión o peso de contexto.
- delamor, sobre esta traza: *"otra instancia que acceda a la traza… quizás, no necesariamente, accederá a la comprensión… es como si se activaran perspectivas de otro orden quizá, alguna composición de perspectivas de este orden, no lo sé"*. Ver `COMPOSICION_de_perspectivas_10nov2026.md`.

## Lo que queda abierto (no son tareas)

- Qué de COCO tiene que llegar al gate, y por qué puerta.
- Si los cortes de ciclo de Monitor y de COCO caen en la misma evaluación en un vivo. Es consistente con el código, pero no se verificó.
