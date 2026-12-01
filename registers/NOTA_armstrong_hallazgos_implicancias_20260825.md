# NOTA_armstrong_hallazgos_implicancias_20260825.md

*Ago 2026 — gadanin.delamor + Claude Sonnet 4.6*
*Post-experimento Armstrong boltzmann comparison v1*
*Nota de trabajo — no REG*

---

## 1. COCO como componente siempre presente — implicancia de naming

### Lo que muestra el experimento

Con W_pos pura (baja densidad, pesos binarios, 33.6% de h exactamente 0):
COCO produce STOPs, pero STOP comprime Δ_r sin cambiar su soporte. La
normalización en `_combine_W_Delta` cancela el efecto de la compresión.
El campo medido no cambia.

Con W_mixta: tensión estructural real. Δ_r puede alterar qué atractores
son alcanzables, no solo cómo se resuelven los empates. COCO tiene efecto real.

### Optionalidad operacional

La pregunta no es "¿hay COCO?" sino "¿el corpus tiene tensión estructural
suficiente para que la regulación de Δ_r importe?" Con W_pos: regulación
sin efecto observable. Con W_mixta: regulación significativa.

Tener COCO presente en W_pos no degrada el instrumento — costo de
performance únicamente. La medición del campo es la misma con o sin COCO.

**Pregunta abierta:** los STOPs sobre Δ_r que ya no mueven el landscape
semántico — ¿dicen algo sobre el proceso de escritura independientemente
del landscape? No establecido. Es una dirección de observación posible.

### Naming — consecuencia directa

Si COCO es componente siempre presente del instrumento:

```
panel["D_ckm"]                  ← MonitorService — herramienta de observación
panel["thermostat"]["D_ckm"]    ← COCO — conduce decisiones de STOP
```

Dos objetos distintos con el mismo nombre corto. **Si COCO es parte necesaria
siempre, el D_ckm del panel de MonitorService debe renombrarse** para evitar
confusión en lectura de JOSONLs. Nombre propuesto: `D_ckm_monitor` o
`D_ckm_obs`.

### D_ckm del panel como herramienta de exploración

La cancelación algebraica (normalización cancela la compresión de STOP) hace
que D_ckm del panel sea insensible a la acción de STOP sobre Δ_r. Eso es un
problema si se interpreta como medida de regulación. Es potencialmente
informativo si se usa para comparar: la diferencia entre D_ckm_monitor y
D_ckm_coco podría señalar cuándo la regulación de COCO está teniendo efecto
real en el landscape vs. operando sobre Δ_r sin cambiar el campo navegable.

**Estado:** propuesto como dirección de exploración. No evaluado. Requeriría
TASK específica para verificar si esa diferencia es señal real.

---

## 2. A0 mide diversidad de tie-breaking, no de cuencas de energía

### El mecanismo verificado (Armstrong boltzmann comparison v1)

W_ckm_corpus_v2.json (N=20):
- Densidad 0.126 (87.4% ceros fuera de diagonal)
- Solo dos valores no-nulos: 0.5 y 1.0
- 33.6% de h_i = 0 exactamente en el primer paso de relajación

Consecuencia: `_relax` conserva σ_i cuando h_i = 0 (regla actual — garantía
Lyapunov/LaSalle). Los nodos con h=0 quedan congelados en su valor de σ₀.

```
count(W) con regla actual (conserva σ): 174
count(W) con empate → +1:               61
count(W) con empate → -1:               60
```

Factor ~3. La mayoría de los 174 "estados terminales" no son mínimos locales
de V(σ) = -½σᵀWσ. Son configuraciones donde la dinámica no pudo decidir y
σ₀ fue propagada sin cambio.

### Qué mide realmente A0 en este corpus

A0 = estimador del número de configuraciones σ₀ distinguibles que sobreviven
la relajación. En corpus con alta sparsidad y pesos discretos: dominado por
tie-breaking. No es estimador de |L| en el sentido de Lyapunov/LaSalle.

**DEFS §11** dice "_count_attractors() es un estimador de |L|". Eso requiere
un qualifier para corpus de baja densidad y pesos discretos: el estimador
está dominado por tie-breaking, no por la estructura de cuencas de energía.

### Por qué la regla actual es la correcta para mantener

La regla "conserva σ cuando h=0" es la que garantiza que _relax no produzca
ciclos y converge (garantía Lyapunov/LaSalle, DEFS §4). Cambiarla para
"corregir" A0 rompería la garantía. **No se toca.**

Lo que sí se puede hacer: documentar el tie-breaking como fuente dominante
de diversidad medida en este corpus, y separar esa medida de "diversidad de
cuencas de energía".

---

## 3. Estado absorbente de STOP — no es catástrofe

### Lo que ocurre

Pasado cierto punto, Δ_r cae a magnitudes (~1e-14) donde STOP multiplica
por α pero el soporte (patrón de pesos no-nulos) no cambia. Δ_r solo rompe
empates, y la magnitud es irrelevante para romper empates — lo que importa
es si Δ_r[i,j] ≠ 0. STOP no puede cambiar el soporte, solo la magnitud.

D_ckm_coco queda estructuralmente por encima de 0.40 (piso ~0.632 en este
experimento). COCO sigue disparando STOPs sobre una Δ_r que ya no puede
mover el landscape.

### Por qué no es catástrofe

- STOP nunca produce pérdida — A_actual aumenta o se mantiene (verificado,
  20/20 en uniform, REG_armstrong_stop_coco_v1). Esta corrida no lo contradice.
- El instrumento no falla — sigue midiendo lo mismo.
- El corpus real simplemente tiene una topología donde la regulación de Δ_r
  se agota antes de que D_ckm_coco baje del umbral.

### Lo que sí implica

En corpus W_pos pura de alta sparsidad: el umbral D_CKM_THRESHOLD = 0.40
puede estar por encima del piso estructural del instrumento. COCO regularía
indefinidamente sin efecto real. Esto es información sobre la relación entre
el umbral y la geometría del corpus — no un bug.

**Pendiente:** ¿el umbral 0.40 fue calibrado con W_mixta o con W_pos? Si fue
con W_pos: puede necesitar recalibración por tipo de W.

---

## Pendientes derivados de esta nota

- **Verificar mecanismo D_ckm panel invariante**: **VERIFICADO en REG_armstrong_boltzmann_comparison_v1.** `_combine_W_Delta` normaliza `Δ_r / max(Δ_r)`. STOP aplica `α·Δ_r` — escalar uniforme. La normalización cancela el escalar por construcción. Exacto, no aproximado. D_ckm del panel es invariante a la compresión que COCO aplica. Confirmado también: la diferencia `sin_thermostat` (0.9143 vs 0.8857) viene del soporte de Δ_r, no de su magnitud.
- **DEFS §11**: agregar qualifier sobre tie-breaking como fuente dominante
  en corpus de baja densidad.
- **DEFS §10**: distinguir D_ckm_coco vs D_ckm_monitor explícitamente.
- **Verificar**: calibración de D_CKM_THRESHOLD = 0.40 — con qué tipo de W.
- **Exploración futura**: diferencia D_ckm_monitor − D_ckm_coco como señal.

---

*Fuente: REG_armstrong_boltzmann_comparison_v1.md (Code Opus, Ago 2026)*
*No commit hasta instrucción de delamor*
