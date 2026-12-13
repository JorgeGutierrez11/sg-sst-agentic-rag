# Bloque A — Fundamentos y trabajos relacionados

**Estado:** brief y borrador v2, 2026-12-13. Pendiente de la validación de Jorge.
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

## 3. Borrador v2 (lector externo)

**Cambios frente a v1** (regla de la guía §3.1). La estructura se mantiene (definición → trabajos relacionados → vacío → puente); cambia el contenido:
1. **Motivación de RAG:** se abre con la limitación del LLM (fuente y actualización). Sin ella, el lector no sabe qué problema resuelve RAG.
2. **Siglas:** LLM se desarrolla en su primera aparición, igual que «seguridad y salud en el trabajo». «Alucinación» se define en la misma frase.
3. **Normas:** las Resoluciones 1843 y 3461 se nombran por lo que regulan, no solo por su número.
4. **Sin rótulos internos:** desaparece «(sección D)».
5. **Los dos componentes se describen por su papel:** qué decide el LLM y qué deciden las reglas, en lugar de «flujo controlado» y «módulo determinista».
6. **Trabajos relacionados:** cada uno dice qué hizo y en qué se diferencia de NormIA.

> **Fundamentos y trabajos relacionados**
>
> Los modelos de lenguaje de gran escala (LLM) generan texto a partir del conocimiento adquirido durante su entrenamiento. Por ello, difícilmente indican la fuente de una afirmación, y actualizar su conocimiento exige reentrenarlos [@lewis2020]. La generación aumentada por recuperación (RAG) aborda ambas limitaciones. Antes de responder, recupera pasajes de una colección documental externa y condiciona la respuesta a ellos, de modo que cada afirmación puede remitirse a su fuente [@lewis2020]. Las variantes posteriores añaden etapas antes y después de la recuperación, como la reformulación de la consulta del usuario y el reordenamiento de los pasajes recuperados [@gao2023]. En gestión de la seguridad, Kim encontró que RAG supera al ajuste fino (*fine-tuning*) de un LLM en actualización del conocimiento y trazabilidad de las respuestas [@kim2024]. Ambas condiciones son necesarias en el SG-SST, cuyo marco normativo incorporó en 2025 nuevas resoluciones sobre evaluaciones médicas ocupacionales y comités de convivencia laboral [13], [14].
>
> Un agente basado en LLM es un sistema que usa el modelo como núcleo de decisión y lo complementa con módulos de perfil, memoria, planificación y acción [@wang2024]. Cuando un agente controla etapas del flujo de RAG, por ejemplo decidir si los pasajes recuperados bastan para responder, se habla de RAG agéntico. Su autonomía va desde flujos predefinidos con decisiones puntuales del modelo hasta sistemas que planifican su propio proceso [@singh2025]. NormIA se ubica en el primer extremo. Su agente de consulta normativa sigue un flujo predefinido en el que el LLM reformula la consulta, juzga la relevancia de los pasajes recuperados y redacta la respuesta. Su módulo de diagnóstico, en cambio, aplica reglas derivadas de la Resolución 0312 de 2019 y usa el LLM solo para interpretar respuestas abiertas y redactar las brechas encontradas.
>
> En seguridad ocupacional, Tran et al. usaron LLM para extraer obligaciones de regulaciones de seguridad en construcción, sin ofrecer consulta en lenguaje natural ni diagnóstico de cumplimiento [@tran2024]. Videsjorden et al. proponen agentes LLM para auditar el cumplimiento de requisitos legales y señalan como retos la confianza, la interpretación del contexto y la validez de las salidas [@videsjorden2025]. Magesh et al. midieron tasas de alucinación, es decir, afirmaciones sin respaldo en las fuentes, superiores al 17 % en herramientas jurídicas comerciales basadas en RAG [@magesh2025]. Este hallazgo motiva validar los pasajes recuperados antes de responder.
>
> En Colombia, la digitalización de la seguridad y salud en el trabajo se ha descrito en torno a plataformas de capacitación, monitoreo de riesgos y análisis predictivo [@pabon2025]. En la revisión realizada no se identificaron sistemas que combinen consulta normativa basada en RAG con diagnóstico de los Estándares Mínimos para MiPymes de riesgo I. Sobre esta base, la siguiente sección presenta la arquitectura de NormIA.

**Revisión contra la guía (§8, medida con script):** 445 palabras; frases de 7 a 30 palabras.
- **Presupuesto:** +145 palabras sobre las ~300. Es el costo de la regla del lector externo. Si la ponencia supera las 13 páginas, se deja un comentario de reducción (D-02). Los primeros candidatos a recortar son la frase de Videsjorden y la de Gao.
- **Pendiente [P]:** la frase sobre las limitaciones del LLM parafrasea la motivación del resumen de Lewis et al. (acceso a la procedencia y actualización del conocimiento como problemas abiertos). Hay que confirmarla contra el texto al integrar.

<details><summary>Borrador v1 (histórico)</summary>

Ver el commit `9b7d2e4`.
</details>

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
