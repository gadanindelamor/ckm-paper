Leídos los tres. Lo que el documento de bootstrap bayesiano aporta de concreto al paper:

**La conexión directa con P1-P4 que no estaba explicitada:**

El documento propone cuatro predicciones falsables del CKM como consecuencias matemáticas del híbrido BP/Hopfield/k-core. Tres de las cuatro ya tienen protocolo experimental en el proyecto:

- *P(s)∝s^{-τ} con τ∈[1.5, 2]* → es exactamente P2 (`run_P2`, MLE de τ sobre cascadas k-core)
- *Histéresis macroscópica e irreversible* → es P1 (`run_P1`, Wilcoxon UP vs DOWN)
- *Asimetría temporal remoción/adición* → es P3 (`run_P3`, add mode pendiente de implementar)
- *Ω* de propagación máxima* → es P4 (`run_P4`, densidad óptima interior)

El paper puede presentar P1-P4 no como protocolos de verificación sino como consecuencias empíricas de un marco formal unificado. Eso cambia el registro del §5.

**Lo nuevo que no está en NOTAS v12:**

- TGN (Temporal Graph Networks) como implementación computacional más cercana al runtime de services/
- q-voter con double hysteresis como análogo formal explícito de la asimetría CKM
- La equivalencia Bethe free energy que unifica BP/Hopfield/k-core bajo un mismo funcional — da base para el §2.3 que necesita Tema 2

**El Aiyappa et al. 2024 queda en su lugar:** sigue siendo el paper existente más cercano semánticamente. El documento confirma eso y agrega por qué: Ω* de modularidad óptima como concepto compartido.

**Para las DEFS:** nada nuevo que no esté ya en v7. El documento es input para el paper, no para las definiciones operacionales.

¿Empezamos por el abstract y §2.3 del paper, o por §5 donde viven P1-P4?