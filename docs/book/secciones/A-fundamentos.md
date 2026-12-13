# Bloque A — Fundamentos y trabajos relacionados

**Estado:** brief y borrador v1, 2026-12-13. Pendiente de la revisión de Jorge.
**Convención:** [V] verificado; [L] tomado del libro sin verificar en la fuente; [P] pendiente.

## 1. Decisiones

- **D-06 (Jorge, 2026-12-13):** el bloque sigue un patrón muy parecido al de la referencia. Será una sección propia, «Fundamentos y trabajos relacionados», entre la Introducción y la Metodología, como la §3 de LOD. Esto amplía en una sección la plantilla que se había decidido mantener.
- **Presupuesto:** ~300 palabras. En LOD los fundamentos ocupan el 7 % del cuerpo, unas 300 de 4 200. Ajusta la guía de 250 de D-04.
- **Patrón (guía §2.2):** definición con cita → trabajos relacionados (una frase cada uno) → vacío → puente a la arquitectura.

## 2. Qué entra y qué no

| Entra | No entra (va en otro bloque) |
|---|---|
| Qué es RAG y por qué conviene en normas que cambian | Las técnicas concretas (BM25, RRF, reranking, CRAG): bloque C |
| Qué es un agente basado en LLM y el RAG agéntico | La justificación del módulo de diagnóstico: bloque D (solo se remite) |
| Trabajos relacionados y vacío | Historia de los LLM, tutorial de *embeddings* |

**Coordinación con Nelson (comentario en el Word):** el segundo párrafo de la Introducción ya menciona a Tran [4] y Lewis [5]. Con esta sección, esa parte de la Introducción debe quedarse solo con el problema (Osorio-Vasco [3]) para no repetir (guía §4).

## 3. Borrador v1

> **Fundamentos y trabajos relacionados**
>
> La generación aumentada por recuperación (RAG) condiciona la respuesta de un modelo de lenguaje a pasajes recuperados de una colección documental externa, que pueden citarse [@lewis2020]. Sus variantes añaden etapas antes y después de la recuperación, como la reformulación de la consulta y el reordenamiento de candidatos [@gao2023]. En gestión de la seguridad, Kim encontró que RAG supera al ajuste fino (*fine-tuning*) en actualización del conocimiento y trazabilidad de las respuestas [@kim2024]. Ambas condiciones son necesarias en normas que cambian, como ocurrió en 2025 con las Resoluciones 1843 y 3461 [13], [14].
>
> Un agente basado en LLM usa el modelo como núcleo de decisión y lo complementa con módulos de perfil, memoria, planificación y acción [@wang2024]. Su incorporación al flujo de RAG da lugar al RAG agéntico, cuya autonomía va desde flujos orquestados con decisiones puntuales del modelo hasta sistemas que planifican su propio proceso [@singh2025]. NormIA se ubica en el primer extremo: su agente de consulta normativa juzga la relevancia de la evidencia y redacta la respuesta dentro de un flujo controlado. El diagnóstico, en cambio, se resuelve con un módulo determinista (sección D).
>
> En seguridad ocupacional, Tran et al. usaron LLM para extraer obligaciones de regulaciones de construcción, sin ofrecer consulta en lenguaje natural ni diagnóstico [@tran2024]. Videsjorden et al. proponen agentes LLM como apoyo a la auditoría legal y señalan como retos la confianza, la interpretación del contexto y la validez de las salidas [@videsjorden2025]. Magesh et al. midieron tasas de alucinación superiores al 17 % en herramientas jurídicas comerciales basadas en RAG [@magesh2025], lo que motiva validar la evidencia antes de responder.
>
> En Colombia, la digitalización de la SST se ha descrito en torno a plataformas de capacitación, monitoreo de riesgos y análisis predictivo [@pabon2025]. En la revisión realizada no se identificaron sistemas que combinen consulta normativa basada en RAG con diagnóstico de los Estándares Mínimos para MiPymes de riesgo I. Sobre esta base, la siguiente sección presenta la arquitectura de NormIA.

**Revisión contra la guía (§8)** (medida con script):
- **Prueba de borrado:** cada frase aporta una definición, un dato o un razonamiento.
- **Expresiones prohibidas:** no quedan muletillas, adjetivos de valor ni «permite».
- **Glosario:** se usan «agente de consulta normativa» y «módulo».
- **Extensión y frases:** 326 palabras, frases de 11 a 30 palabras.
- **Si hay que recortar:** el primer candidato es la frase de Videsjorden.

## 4. Referencias del bloque

| Clave | Referencia IEEE | Estado |
|---|---|---|
| lewis2020 | Ya es [5] en la ponencia | [V] |
| gao2023 | Y. Gao et al., "Retrieval-augmented generation for large language models: A survey," arXiv:2312.10997, 2023. | [L] Preprint muy citado; revisar si hay versión publicada |
| kim2024 | Y. Kim, "Performance comparison of retrieval-augmented generation and fine-tuned large language models for construction safety management knowledge retrieval," *Autom. Constr.*, vol. 168, Art. 105846, 2024, doi: 10.1016/j.autcon.2024.105846. | [L] Confirmar que el resumen respalda «actualización y trazabilidad» |
| wang2024 | L. Wang et al., "A survey on large language model based autonomous agents," *Front. Comput. Sci.*, vol. 18, no. 6, Art. 186345, 2024, doi: 10.1007/s11704-024-40231-1. | [L] |
| singh2025 | A. Singh, A. Ehtesham, S. Kumar, T. T. Khoei and A. V. Vasilakos, "Agentic retrieval-augmented generation: A survey on agentic RAG," arXiv:2501.09136, 2025. | [V] Preprint; v4 del 2026-04-01 con la taxonomía de autonomía y estructura de control |
| tran2024 | Ya es [4] en la ponencia | [V] |
| videsjorden2025 | A. N. Videsjorden, N. Nikolov, A. Goknil, S. Sen and D. Roman, "Positioning LLM-enabled agents as legal compliance aides for data pipelines," in *Proc. RuleML+RR 2025*, LNCS, Springer, 2026, doi: 10.1007/978-3-032-08887-1_14. | [V] Autores y DOI confirmados. Falta el volumen LNCS y las páginas. Ver la discrepancia 1 |
| magesh2025 | Ver `D-justificacion-modulo-diagnostico.md` | [V] |
| pabon2025 | H. Pabón Trujillo, S. A. Rojas Páez, D. J. Maldonado Barajas and W. A. Castellanos Vera, "The future of safety and health at work in Colombia. Innovation, digitalization and integral well-being," *Cienc. Lat. Rev. Cient. Multidiscip.*, vol. 9, no. 3, pp. 5095–5109, 2025, doi: 10.37811/cl_rcm.v9i3.18142. | [V] Ver la discrepancia 2 |

### Discrepancias con el libro [V]
1. **Videsjorden et al.:**
   - El libro lo cita en Antecedentes, pero **no aparece en su lista de referencias**.
   - El libro dice «regulaciones de datos, como el GDPR». El resumen del artículo habla de requisitos legales sobre artefactos de *pipelines* de datos con una lectura estructurada del **AI Act**.
   - Hay que corregirlo en el libro.
2. **Pabón Trujillo et al.:**
   - El libro lo fecha en 2026 y le pone seis autores. La fuente dice **2025, cuatro autores**.
   - El texto completo (extraído del PDF) no menciona inteligencia artificial ni LLM. Solo sirve para afirmar el enfoque de la digitalización (capacitación, monitoreo, análisis predictivo). El vacío se formula como resultado de nuestra revisión, no como afirmación de ese artículo.
