# Bloque D — Justificación: por qué el diagnóstico es un módulo y no un agente

**Estado:** brief, 2026-12-13. Cierra D-01: «agente de consulta» + «módulo de diagnóstico».
**Convención:** [V] = verificado en código, git o documento fuente; [I] = interpretación argumentada; [T] = testimonio del autor; [P] = pendiente de confirmar.

## 1. Lo que prometía la propuesta (EISI) [V]

- Objetivo específico 3 (§3.2): «Diseñar e implementar un agente de diagnóstico y cumplimiento de la normativa que permita a las MiPymes evaluar su nivel de cumplimiento del SG-SST».
- Fase 4, Bloque B: «Se implementará un agente conversacional que, a través de un flujo de diálogo estructurado, recopilará información sobre la situación actual de la empresa […]. El agente consultará el corpus mediante el pipeline RAG para verificar y contrastar cada punto del diagnóstico con las fuentes oficiales».
- Entregables: un reporte del estado de cumplimiento por requisito y un resumen ejecutivo con las brechas críticas y las acciones prioritarias.

## 2. Criterio para llamar «agente» a un componente

La justificación necesita un criterio explícito. Además, ese criterio **no puede descalificar también al agente de consulta**.

| Fuente | Definición o criterio | Uso aquí |
|---|---|---|
| Russell y Norvig [@russell2021] | Agente: lo que percibe su entorno y actúa sobre él. | Definición clásica. Es demasiado amplia: hasta un formulario cabría. No basta sola. |
| Wooldridge y Jennings [@wooldridge1995] | Autonomía, reactividad, proactividad y habilidad social. | Rasgos que distinguen a un agente de un programa. |
| Wang et al. [@wang2024] (ya en el libro) | Agente basado en LLM: el LLM es el núcleo de decisión, con módulos de perfil, memoria, planificación y acción. | **Criterio operativo principal.** |
| Anthropic [@anthropic2024agents] | *Workflows*: «LLMs and tools are orchestrated through predefined code paths». *Agents*: el LLM dirige dinámicamente su proceso y su uso de herramientas. Recomienda «finding the simplest solution possible, and only increasing complexity when needed». | Separa el flujo predefinido del agente y respalda el principio de mínima complejidad. |
| Sapkota et al. [@sapkota2025] | Taxonomía de agentes de IA (LLM + herramientas, tarea acotada) frente a IA agéntica (multiagente, autonomía amplia). | Permite ubicar la consulta como «agente de IA» de tarea específica sin pretender autonomía amplia. |

**Criterio propuesto [I]:** un componente es un agente basado en LLM cuando el modelo **determina el resultado sustantivo** de la tarea (qué se responde y con qué evidencia) a partir de una entrada abierta, apoyado en memoria y herramientas. Si el resultado lo fijan reglas y el LLM solo transforma texto, el componente es un módulo determinista asistido por LLM.

## 3. Evidencia del módulo implementado [V]

| Aspecto | Evidencia | Quién decide |
|---|---|---|
| Qué se pregunta | Catálogos JSON v2.1 por tamaño y actividad (`catalog/data/res0312_riesgo_i_*.json`, 4 catálogos) | Catálogo |
| Orden y ramificación | `depends_on` en `questionnaire/requirement_answer_processor.py:77-90, 160-200`: una pregunta se activa, se omite o queda bloqueada según la respuesta interpretada de la pregunta padre | Regla del catálogo |
| Calificación | `reporting/art27_scoring_matrix.py` con la tabla `res0312_art27_scoring_table.json` (Res. 0312, art. 27) | Tabla normativa |
| LLM, uso 1: interpretar respuestas abiertas | `questionnaire/answer_interpreter.py:79-120`: primero se aplican reglas deterministas y solo si devuelven `NEEDS_CLARIFICATION` se llama al LLM. Si falla, se conserva el resultado determinista y se pide aclaración. `llm_boolean_interpreter.py:39-40`: «No determina cumplimiento normativo, aplicabilidad ni puntajes». La salida se valida con un esquema estricto (`_parse_llm_response`). | LLM como clasificador sí/no, acotado y con respaldo |
| LLM, uso 2: redactar brechas | `reporting/normative_gap_enrichment.py:25-30`: «El modelo no decide cumplimiento, no interpreta normativa nueva y no genera fuentes». Hace una sola llamada (`:56-64`) y, si falla, usa `_build_fallback_analysis` (`:87-95`). | LLM como redactor |
| RAG | El módulo solo importa `consulta_normativa.langchain_rag.core.llm` (el constructor del LLM). No importa recuperación, Chroma ni BM25. | No hay RAG |
| Diseño inicial | `arquitectura.txt` (commit `2ad31fb`, 2026-09-18) planeaba `graph/` (LangGraph) e `integrations/normative_retrieval.py`. Ningún commit de la historia crea esos archivos. | Se planeó un agente; se implementó un módulo |

**Matiz que hay que declarar [V]:** cuando el LLM interpreta una respuesta abierta, su sí/no puede activar una rama `depends_on`. El LLM no elige la ruta: solo clasifica lo que dijo el usuario, y las ramas posibles las define el catálogo. Conviene decirlo en el texto; si se oculta, un evaluador puede encontrarlo.

## 4. Razones técnicas

1. **La norma fija el espacio de decisión [V/I].** La Res. 0312/2019 define los estándares mínimos por tamaño de empresa, la tabla de valores (art. 27) y los planes de mejora según el puntaje (art. 28). No queda una decisión abierta que la autonomía de un LLM pueda optimizar: el resultado correcto ya está prescrito. Un agente solo añadiría variabilidad. [@res0312]
2. **Trazabilidad y reproducibilidad [I].** Un diagnóstico de cumplimiento debe poder auditarse: la misma entrada debe dar el mismo puntaje y cada brecha debe remitir a un requisito y su fuente. En el módulo, el estado, el requisito, el criterio y la fuente salen siempre del catálogo (`normative_gap_enrichment.py:59-60`).
3. **Riesgo de alucinación en el dominio jurídico [V, fuente externa].** Incluso las herramientas jurídicas comerciales con RAG alucinan en más del 17 % de las consultas [@magesh2025]. En un diagnóstico, una alucinación es un falso cumplimiento o una brecha inventada. Por eso el LLM queda fuera de la decisión.
4. **El diagnóstico es declarativo [I].** El sistema solo conoce lo que la empresa declara; no puede inspeccionar su evidencia documental. Contrastar cada punto con el corpus mediante RAG, como preveía la EISI, devolvería el texto de la norma que el catálogo ya codifica. No verificaría la situación real de la empresa.
5. **Principio de mínima complejidad [V, fuentes externas].** Anthropic recomienda empezar por la solución más simple y añadir complejidad solo cuando mejore los resultados de forma demostrable [@anthropic2024agents]. Kapoor et al. muestran que agentes complejos no superan a líneas base simples cuando se controla el costo [@kapoor2025].
6. **La decisión de diseño fue temprana y explícita [V].** El documento `docs/decisiones/respuesta-propuesta-agente-diagnostico-sg-sst.md` (añadido en el commit `690d594` del 2026-09-27; ya no está en el árbol actual) respondió a la propuesta del compañero y a los comentarios de revisión:
   - definió un «Motor determinístico» para «Evaluar entradas tipadas de forma reproducible, sin LLM ni retrieval»;
   - definió un «Puerto de evidencia» para «Obtener citas y trazas del RAG sin influir en la decisión»;
   - estableció que la salida sería una «autoevaluación orientativa basada en declaraciones», porque sin documentos el sistema «no puede afirmar cumplimiento»;
   - fijó un orden en el que el paso 5 («Integrar el RAG únicamente como evidencia y explicación») y el paso 6 («Construir la orquestación LangGraph») venían después del motor y nunca se implementaron.

   La decisión de usar solo la autodeclaración de la empresa como evidencia es anterior (memoria del proyecto, 2026-09-07).
7. **Motivos de no implementar el RAG ni la orquestación LangGraph [T: testimonio de Jorge, 2026-12-13].**
   1. **Latencia:** la recuperación añadiría tiempo a cada paso de un cuestionario interactivo. Es un motivo de diseño; no hay medición en este proyecto, así que en la ponencia no se acompaña de cifras.
   2. **Redundancia:** las reglas y la clasificación de cada empresa ya están definidas en el catálogo. Un RAG recuperaría siempre el mismo documento para el mismo requisito, sin aportar información nueva (coincide con la §4.4).
   3. **Salidas predefinidas:** como las respuestas posibles y las salidas ya están definidas, no hace falta que el sistema decida su propio flujo. Por eso tampoco se necesitó la orquestación agéntica (el paso 6 del diseño de septiembre).

## 5. Coherencia con el «agente de consulta» (riesgo H-03)

Con la definición estricta de Anthropic, la consulta también es un flujo predefinido: un grafo LangGraph lineal con una sola bifurcación. Si el texto se apoya solo en esa definición, la consulta deja de ser agente. Por eso el criterio principal es el de Wang et al. (§2), con el que la diferencia sí se sostiene:

| Módulo de Wang et al. | Consulta | Diagnóstico |
|---|---|---|
| Perfil | `business_profile` | Datos de la empresa para elegir el catálogo (regla) |
| Memoria | Memoria conversacional de largo plazo (`retrieval_long_term_memory`, `store_long_term_memory`) | No tiene |
| Planificación / razonamiento | El LLM reformula la consulta (`expand_query`) y juzga la relevancia de la evidencia, lo que decide la ruta (`retrieval_relevance_grading` → `evidence_route`) | La fijan las reglas `depends_on` |
| Acción / herramientas | Recuperación híbrida, reranking, expansión al documento padre, generación fundamentada | No hay herramientas; la salida la producen las reglas |
| Resultado sustantivo | **Lo produce el LLM** (la respuesta) | **Lo producen las reglas** (estado y puntaje) |

**Redacción recomendada:** «agente de consulta normativa basado en LLM, orquestado como flujo controlado en LangGraph». Hay que declarar que no es un agente de autonomía amplia. Esto se desarrolla en los bloques A y C.

## 6. Desviación frente a la EISI (para el bloque D y las limitaciones)

| EISI | Implementado | Estado |
|---|---|---|
| Agente conversacional | Módulo con formulario guiado y retroalimentación final | Desviación justificada (§4) |
| Contraste de cada punto con RAG | Sin RAG; el catálogo codifica los requisitos y sus fuentes | Desviación justificada (§4.4, §4.6, §4.7) |
| Reporte por requisito y resumen ejecutivo | Reporte orientativo, matriz del art. 27 y análisis de brechas | [P] Verificar en el bloque D que exista el resumen ejecutivo |

## 7. Borrador de párrafo para la ponencia (~120 palabras, sujeto al presupuesto del bloque D)

> El objetivo inicial contemplaba un agente de diagnóstico que contrastara cada requisito con el corpus mediante RAG. Durante la implementación se optó por un módulo de diagnóstico determinista, por tres razones. Primero, la Resolución 0312 de 2019 prescribe los estándares, su ponderación y los planes de mejora [n], de modo que no existe una decisión abierta que la autonomía de un LLM pueda optimizar. Segundo, un diagnóstico de cumplimiento exige trazabilidad y reproducibilidad, y aun las herramientas jurídicas con RAG presentan tasas de alucinación superiores al 17 % [n]. Tercero, el diagnóstico es declarativo: el sistema no puede verificar la evidencia de la empresa. El LLM se limita a interpretar respuestas abiertas y a redactar las brechas; el estado de cumplimiento, el puntaje y las fuentes provienen siempre de reglas y del catálogo normativo.

## 8. Referencias de este brief

| Clave | Referencia (formato IEEE, a numerar al integrar) | Verificación |
|---|---|---|
| russell2021 | S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson, 2021. | Clásica; confirmar la página de la definición |
| wooldridge1995 | M. Wooldridge and N. R. Jennings, "Intelligent agents: Theory and practice," *Knowl. Eng. Rev.*, vol. 10, no. 2, pp. 115–152, 1995. | Clásica; confirmar el DOI |
| wang2024 | L. Wang et al., "A survey on large language model based autonomous agents," *Front. Comput. Sci.*, vol. 18, no. 6, 2024. | Está en el libro |
| anthropic2024agents | E. Schluntz and B. Zhang, "Building effective agents," Anthropic Engineering, Dec. 19, 2024. https://www.anthropic.com/engineering/building-effective-agents | [V] fecha, autores y citas leídos el 2026-12-13. Es literatura gris: usarla como apoyo, no como base |
| sapkota2025 | R. Sapkota, K. I. Roumeliotis and M. Karkee, "AI agents vs. agentic AI: A conceptual taxonomy, applications and challenges," *Inf. Fusion*, 2025, doi: 10.1016/j.inffus.2025.103599. | [V] metadatos en arXiv 2505.10468; falta volumen y páginas |
| magesh2025 | V. Magesh et al., "Hallucination-free? Assessing the reliability of leading AI legal research tools," *J. Empir. Leg. Stud.*, vol. 22, no. 2, pp. 216–242, 2025, doi: 10.1111/jels.12413. | [V] |
| kapoor2025 | S. Kapoor et al., "AI agents that matter," *Trans. Mach. Learn. Res.*, 2025. | [V] publicación en TMLR; confirmar que el texto respalda la afirmación sobre líneas base |
| res0312 | Ministerio del Trabajo, Resolución 0312 de 2019. | Revisar si ya está en la lista de la ponencia |
