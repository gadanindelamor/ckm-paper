

.

Spin-Glass Behavior in Frustrated Ising Models with Chaotic Renormalization-Group Trajectories
Susan R. McKay and A. Nihat Berker

Scott Kirkpatrick

PDF
Share
Phys. Rev. Lett. 48, 767 – Published 15 March, 1982

DOI: https://doi.org/10.1103/PhysRevLett.48.767

Export Citation
223223 total citations on Dimensions.

Show metrics
Abstract
Competing ferromagnetic and antiferromagnetic interactions are studied in hierarchical Ising models, which are exactly solvable with nonclassical phase transitions at finite temperature. As model parameters are changed to increase frustration, a spin-glass phase is entered with chaotic renormalization-group trajectories. At successively longer distances, strong and weak spin correlations are encountered in a chaotic sequence. A microscopic description of a spin-glass











 El Teorema de la Complejidad Configuacional (Parisi / Monasson)
 En la física de espín-vidrio y sistemas desordenados (el formalismo que heredan la regla de Hebb y \(W_{\text{mixta}}\)), la distribución de los mínimos locales se rige por la Complejidad de Shannon/Rényi o la complejidad configuracional \(\Sigma(E)\).El paisaje de energía está dominado por el fenómeno de la Ruptura de Simetría de Réplicas (RSB). Matemáticamente se demuestra que:El volumen del espacio de fases transitable no es homogéneo; está fracturado en una jerarquía ultramétrica de cuencas dentro de cuencas.Si lanzas un muestreo uniforme (dardos a la suerte de Dios), la probabilidad de que tu vector semilla caiga en una configuración metaestable real decae de forma exponencial con el tamaño de la red (\(2^{-N}\)).A esto se le conoce en computación como la Barrera de Complejidad de Muestreo (Sample Complexity): para redes con la rugosidad de CKM, un generador uniforme requeriría infinitos runs (\(n \to \infty\)) para golpear por azar un estado que no sea ruido térmico plano. El sesgo estructural es la única forma de confinarse en el soporte real de la función de distribución
 
 .2. El Teorema de Equivalencia de Landscape en Relajación Continua
 
 Publicado recientemente (Junio 2026), el Landscape Equivalence Theorem para problemas generalizados de Ising demuestra formalmente que el conjunto de mínimos locales discretos en un paisaje rugoso equivale exactamente a los puntos fijos inestables de su relajación continua.
 
 La implicación para tus sweeps: Los "estados posibles reales" están estrictamente confinados a los valles definidos por la forma cuadrática \(\sigma^2_{\Delta c} \propto \text{Tr}(W^2)\).Si tu generador pseudoaleatorio es uniforme, viola el teorema porque genera vectores cuyas distancias de Hamming corresponden a "paredes" de energía prohibitivas. El sistema los expulsa en el paso dinámico \(t=1\). Estás midiendo la cinética de la expulsión, no los estados reales del grafo. El generador debe evaluar la estructura de \(W\) para que la semilla inicial comparta los momentos estadísticos del paisaje.