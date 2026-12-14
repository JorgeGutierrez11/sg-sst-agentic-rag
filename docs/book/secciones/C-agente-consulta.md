# Bloque C — Agente de consulta normativa

**Estado:** brief y borrador v1, 2026-12-13. Pendiente de la validación de Jorge.
**Convención:** [V] verificado en código o en el libro; [I] interpretación; [P] pendiente.

## 1. Función y reparto

- **Función:** describir cómo funciona el agente (Metodología) y justificar sus técnicas con los resultados experimentales del libro (Resultados). Patrón de la guía §2.4 (componente) y §9 (un párrafo por marcador de la Figura 2).
- **Una sola casa por dato (guía §4):**

| Parte | Va en | Contenido |
|---|---|---|
| C-método (~650 palabras) | Metodología, «Agente de consulta normativa» | Seis etapas, cada una con qué hace, qué técnica usa y frente a qué se comparó. Sin cifras ARES. |
| C-resultados (~300 palabras + tabla) | Resultados, «Comparación de técnicas del agente de consulta» | Tabla con las 12 configuraciones (3 por dimensión) y su interpretación. Sustituye la Tabla 2 actual, que solo muestra las 4 técnicas ganadoras. |
| Montaje de ARES (conjuntos, juez) | «Diseño de la evaluación automatizada» (Nelson) | No se repite; C remite a esa sección. |

## 2. Evidencia [V]

### Flujo real (`langchain_rag/graph.py:70-163`) agrupado en las etapas de la Figura 2

| Etapa | Nodos | Parámetros |
|---|---|---|
| ① Contexto | `business_profile` (usa el LLM), `retrieval_long_term_memory` | Memoria: k = 3 (`retrieval_long_term_memory.py:19`); `InMemoryStore` con *embeddings* Qwen; `thread_id` por conversación |
| ② Comprensión | `expand_query` (usa el LLM) | Si falla, se usa la consulta original (libro, Etapa 2) |
| ③ Recuperación | `retrieve` → `normalize_documents` → `rerank` | 60 candidatos por índice (`hybrid_retrieval.py:33-34`); RRF con k = 60; salida de 16 (`config.py:53-55`); *reranker* ALIA-MrBERT con revisión fijada; salida de 8 (`config.py:58-65`) |
| ④ Contexto ampliado | `expand_parent_documents` | Los padres duplicados se incluyen una sola vez (libro, Etapa 3) |
| ⑤ Validación | `retrieval_relevance_grading` (usa el LLM) → `complement_linked_tables` → `evidence_route` | Si la clasificación falla, se conservan los documentos (libro, Etapa 5). La ruta depende de que queden documentos tras la clasificación. |
| ⑥ Respuesta y memoria | `format_context` → `build_messages` → `generate_answer` **o** `fallback_answer` (usa el LLM) → `save_conversation_turn` → `store_long_term_memory` | Citas `[n]` (`prompts.py:33`). El aviso de insuficiencia lo redacta el LLM y distingue entre consultas fuera del ámbito, válidas sin evidencia y ambiguas (`prompts.py:85-97`). |

**Nodos internos que no aparecen en la figura:** `normalize_documents`, `record_retrieval_trace`, `format_result` (guía §9).
**Orden real:** las tablas vinculadas se añaden **después** de la clasificación de relevancia, no antes.

### Resultados experimentales (Tablas 7–10 del libro; coinciden con `Tecnicas Elegidas.md`)

| Dimensión | Técnica | CR | AF | AR | Prom. |
|---|---|---:|---:|---:|---:|
| Comprensión | **Query Expansion** | 0,9500 | 1 | 0,9925 | **0,9808** |
| | Multi-Query Retrieval | 0,8475 | 1 | 0,9625 | 0,9367 |
| | Query Rewriting | 0,8025 | 1 | 0,8925 | 0,8983 |
| Recuperación | R1: Híbrida | 0,9300 | 0,9800 | 0,9400 | 0,9500 |
| | R2: R1 + reordenamiento | 0,9400 | 1 | 0,9875 | 0,9758 |
| | **R3: R2 + padre** | 0,9550 | 1 | 1 | **0,9850** |
| Contexto | Full Conversation Memory | 0,9475 | 1 | 0,9800 | 0,9758 |
| | Summarization-Based Memory | 0,8525 | 1 | 0,9900 | 0,9475 |
| | **Retrieval-Based Long-Term Memory** | 0,9575 | 1 | 0,9750 | **0,9775** |
| Validación | **Retrieval Relevance Grading** | 0,8550 | 1 | 0,9450 | **0,9333** |
| | Self-Refine | 0,8100 | 0,8220 | 0,9675 | 0,8665 |
| | Sufficient-Context Gate | 0,8825 | 1 | 0,8875 | 0,9233 |

**Lo que hay que declarar [V/P]:**
1. **Ventaja de la técnica elegida sobre la segunda:** 4,4 puntos en comprensión, 0,9 en recuperación, 0,2 en contexto y 1,0 en validación. En tres dimensiones la diferencia es pequeña. La justificación debe apoyarse también en el comportamiento de cada técnica, como hace el libro.
2. **AF = 1 en 10 de las 12 configuraciones:** no es una propiedad de las técnicas. Es el resultado de recortar estimaciones mayores que 1 (ver punto 4). **No usar la frase «la fidelidad no discriminó» hasta aclararlo con Nelson.**
3. **Las candidatas de recuperación son acumulativas** (R1 ⊂ R2 ⊂ R3), no tres técnicas independientes.
4. **Corpus y procedencia de las cifras: REABIERTO (2026-12-13, análisis de la rama ARES).** Esto corrige la versión anterior de este punto.
   - Los TSV evaluados (`evaluation/results/ares_runs/**`, última modificación el 2026-09-04) y los de la Actividad 3 (2026-10-19) recuperan fragmentos de **solo 8 documentos fuente**: decreto 1072, decreto 768, ley 1010, ley 1562 y resoluciones 0312, 1401, 2013 y 2346. Ninguno de las normas añadidas.
   - El commit `b57c354` (2026-10-25) **no fue una nueva corrida**. Mantiene la misma ruta de TSV y las mismas predicciones de CR y AR, y edita los `.md`:
     - **AF > 1 recortada a 1,0** en 10 configuraciones (valores originales de 1,10 a 1,17);
     - **Self-Refine AF 1,11 → 0,8220**;
     - **R1: los tres valores cambian** (0,9525 / 1,165 / 1,0099 → 0,93 / 0,98 / 0,94).
   - Los dos últimos cambios no tienen traza de cálculo en el repositorio. Una AF mayor que 1 indica que la corrección PPI de esa dimensión no es fiable; es coherente con la advertencia de etiquetas `1/0`.
   - **Conclusión:** las Tablas 7–10 vienen de corridas de septiembre sobre el corpus de 8 normas, con ajustes posteriores. Puede existir una corrida con el corpus completo no subida al repositorio, como dijo Jorge, pero ningún archivo del repositorio la respalda.
5. **[P] Intervalos de confianza:** las tablas del libro dan solo estimaciones puntuales, aunque la EISI pide intervalos. Ligado al punto 2 del checklist (ARES, Nelson).
6. **Diseño experimental (resuelto 2026-12-13, según Jorge):** primero se evaluó el RAG base. Luego, en cada dimensión, cada candidata se probó **por separado sobre el RAG base**, no sobre las ganadoras anteriores, y se anotó la ganadora. Al final se evaluó el sistema con las cuatro ganadoras integradas.
   - **Documentación:** el libro lo dice explícitamente solo para la comprensión («sobre el sistema RAG base», Etapa 2). Para recuperación, contexto y validación (Etapas 3–5) no lo aclara. La evaluación final antes/después sí está documentada (Actividad 3, conjuntos B1/B2, Tabla 17), pero es la sección de Nelson. No hay tags git por etapa (solo `archive/*`) ni texto en `Tecnicas Elegidas.md` que lo diga.
   - **Implicación:** el diseño no mide interacciones entre técnicas. La ganancia del sistema integrado se reporta en la evaluación B1/B2 y no en la Tabla 2. Dentro de la recuperación, R1–R3 sí son acumulativas.
7. **Error del libro:** el texto de la Etapa 2 remite a la «Tabla 6», pero la tabla es la 7.

## 3. Figura 2 (dibujada con `figuras/fig2_agente_consulta.py`, 2026-12-13)

Estilo de la Figura 1: iconos, colores por tipo y formato en las etiquetas cuando aplique.
- **① Contexto:** usuario → caja con icono de usuario y memoria. Subtítulo: «perfil de la empresa + 3 memorias similares».
- **② Comprensión:** «Expansión de la consulta». El LLM se marca con un chip pequeño.
- **③ Recuperación:** «Vectorial + BM25 → RRF → reordenamiento» con el subtítulo «60 + 60 → 16 → 8».
- **④ Contexto ampliado:** «Fragmentos padre».
- **⑤ Validación:** «Juicio de relevancia (LLM)» → rombo «¿Queda evidencia?».
- **⑥ Respuesta y memoria:** en la rama Sí, «Respuesta citada [n]»; en la rama No, en discontinua, «Aviso de insuficiencia». Ambas terminan en «Memoria conversacional».
- **Uso del LLM:** se marca con el mismo chip violeta de la Figura 1 en ①, ②, ⑤ y ⑥. Deja ver de un vistazo dónde decide el modelo.

## 4. Borrador v1 — C-método (Metodología)

> **Agente de consulta normativa**
>
> El agente de consulta normativa, ubicado en la capa de servicios (Figura 1, C), responde preguntas en lenguaje natural sobre el SG-SST a partir del corpus normativo. Su flujo se implementó como un grafo de estados en LangGraph [@langgraph]. Cada nodo del grafo actualiza un estado compartido con la pregunta, el perfil de la empresa, los fragmentos recuperados y la respuesta. La Figura 2 resume el flujo en seis etapas.
>
> Las técnicas del flujo se seleccionaron mediante experimentos en cuatro dimensiones: comprensión de la consulta, recuperación, contexto conversacional y validación de la evidencia. En cada una se compararon tres técnicas candidatas con ARES sobre las 80 consultas independientes del conjunto B1. La memoria conversacional se evaluó con las 80 consultas en hilos del conjunto B2, descritos en «Diseño de la evaluación automatizada». Cada candidata se incorporó por separado al sistema RAG base, y las seleccionadas se integraron después en el flujo final. Los resultados se presentan en la Tabla 2.
>
> En la etapa de contexto (Figura 2, ①), el agente reúne la información previa a la búsqueda. Un LLM extrae del mensaje los datos que el usuario declara de forma explícita sobre su empresa. Entre ellos están la actividad económica, su código de la Clasificación Industrial Internacional Uniforme (CIIU), el número de trabajadores y la clase de riesgo. Además, el agente recupera de la memoria conversacional las tres interacciones anteriores más similares a la pregunta, representadas con el mismo modelo de *embeddings* del corpus. Esta memoria por recuperación [@zhang2025memory] se comparó con el uso del historial completo y con una memoria basada en resúmenes. Cada conversación se identifica con un hilo propio, de modo que no se mezclan sesiones.
>
> En la comprensión de la consulta (Figura 2, ②), un LLM añade a la pregunta términos normativos y técnicos relacionados mediante expansión de la consulta (*query expansion*) [10]. Así se acerca el lenguaje del usuario al de las normas. La consulta ampliada solo se usa para buscar, y la respuesta se genera con la pregunta original. Si la expansión falla, el flujo continúa con la consulta sin ampliar. Esta técnica se comparó con la recuperación multiconsulta [@rackauckas2024] y con la reescritura de la consulta [@ma2023].
>
> En la recuperación (Figura 2, ③), la consulta ampliada se busca en el índice vectorial y en el índice BM25 [8], y cada uno aporta hasta 60 candidatos. Ambas listas se combinan mediante fusión por rango recíproco (RRF) [9] en una lista de 16 fragmentos. Después, un modelo de reordenamiento de tipo *cross-encoder* [11] evalúa cada par pregunta-fragmento y conserva los ocho más pertinentes. Para ello se usó ALIA-MrBERT, entrenado para textos jurídico-administrativos en español [@alia2026]. Esta configuración se comparó con la recuperación híbrida sin reordenamiento y con el reordenamiento sin la etapa siguiente.
>
> En el contexto ampliado (Figura 2, ④), cada fragmento hijo seleccionado se sustituye por su fragmento padre, que contiene el artículo o la sección completa a la que pertenece [@gao2023]. Si varios fragmentos hijo comparten padre, este se incluye una sola vez. De este modo, el modelo recibe la disposición normativa completa y no un pasaje aislado.
>
> En la validación de la evidencia (Figura 2, ⑤), un LLM clasifica cada fragmento como relevante o no relevante para la pregunta y justifica su decisión. Este paso sigue el principio de evaluación de la recuperación de la generación correctiva aumentada por recuperación (*Corrective Retrieval Augmented Generation*, CRAG) [@yan2024]. Los fragmentos no relevantes se descartan, y a los relevantes se les añaden las tablas normativas vinculadas. Si no queda ningún fragmento, el agente toma la rama sin evidencia, única bifurcación del flujo y dependiente del juicio del modelo. Si la clasificación falla por un error técnico, se conservan los fragmentos recuperados. La técnica se comparó con Self-Refine [@madaan2023] y con una compuerta de contexto suficiente [@joren2025].
>
> En la respuesta y la memoria (Figura 2, ⑥), cuando hay evidencia, el LLM genera la respuesta a partir de la pregunta original, los fragmentos validados y el perfil de la empresa. Cada afirmación lleva una referencia numérica al fragmento que la respalda. Cuando no la hay, el LLM no responde la pregunta. En su lugar, explica por qué no fue posible y distingue entre una consulta fuera del ámbito del SG-SST, una consulta válida sin evidencia recuperada y una consulta ambigua. En ambos casos, la interacción se guarda en la memoria conversacional.

## 5. Borrador v1 — C-resultados (Resultados)

> **Comparación de técnicas del agente de consulta**
>
> La Tabla 2 presenta las estimaciones de ARES para las tres técnicas candidatas de cada dimensión. En las cuatro dimensiones se seleccionó la técnica con mayor promedio.
>
> *Tabla 2. Estimaciones de ARES por técnica candidata (en negrita, la seleccionada). CR: relevancia del contexto; AF: fidelidad de la respuesta; AR: relevancia de la respuesta.* (la tabla de la §2)
>
> La ventaja de la técnica seleccionada sobre la segunda fue de 4,4 puntos en comprensión de la consulta, 0,9 en recuperación, 0,2 en contexto conversacional y 1,0 en validación. Como en las tres últimas dimensiones la diferencia es reducida, la elección consideró también el comportamiento de cada alternativa. El historial completo crece con cada turno y puede superar la ventana de contexto del modelo. La memoria por resúmenes puede omitir datos que el usuario declaró antes. Self-Refine corrige la respuesta después de generarla, sin filtrar la evidencia. La compuerta de contexto suficiente decide sobre el conjunto de fragmentos sin evaluar cada uno. En recuperación, las candidatas fueron configuraciones acumulativas, de modo que la mejora de R3 se atribuye a la incorporación del fragmento padre. Como cada dimensión se evaluó sobre el sistema base, la Tabla 2 no mide la interacción entre técnicas; el efecto del flujo integrado se reporta en la evaluación con los conjuntos B1 y B2. La fidelidad alcanzó el valor máximo en 10 de las 12 configuraciones, por lo que no discriminó entre técnicas.
>
> [P: declaración sobre los intervalos de confianza, según lo que se decida con Nelson.]

**Medición (script):** C-método 641 palabras, frase máxima de 33; C-resultados 170 palabras, frase máxima de 29. Total ≈ 811 palabras más la tabla (presupuesto: 1 100).

## 6. Referencias del bloque

| Clave | Referencia | Estado |
|---|---|---|
| [8], [9], [10], [11] | BM25, RRF, Jagerman, Nogueira (ya en la ponencia) | — |
| langgraph | LangChain, «LangGraph», documentación oficial, con fecha de acceso | [P] Referencia de software |
| zhang2025memory | Z. Zhang et al., "A survey on the memory mechanism of large language model based agents," *ACM Trans. Inf. Syst.*, 2025, doi: 10.1145/3748302. | [V] arXiv 2404.13501; falta confirmar volumen y autores en ACM DL |
| rackauckas2024 | Z. Rackauckas, "RAG-Fusion: A new take on retrieval-augmented generation," *Int. J. Nat. Lang. Comput.*, vol. 13, no. 1, 2024, doi: 10.5121/ijnlc.2024.13103. | [V] |
| ma2023 | X. Ma et al., "Query rewriting in retrieval-augmented large language models," in *Proc. EMNLP 2023*, pp. 5303–5315. | [L] libro |
| alia2026 | Model card `SINAI/ALIA-MrBERT-es-legal-administrative-reranker` (Hugging Face) y artículo de MrBERT (arXiv 2602.21379, 2026) | [P] La tarjeta no apareció en el buscador; el modelo existe porque el código lo carga con revisión fijada. Confirmar la URL y el artículo base. |
| gao2023 | Ver bloque A. Respalda la recuperación del documento padre (*small-to-big*). | [P] Confirmar que el survey describe la técnica |
| yan2024 | S.-Q. Yan et al., "Corrective retrieval augmented generation," arXiv:2401.15884, 2024. | [L] libro; revisar si hay versión publicada |
| madaan2023 | A. Madaan et al., "Self-refine: Iterative refinement with self-feedback," *NeurIPS* 36, 2023. | [L] libro |
| joren2025 | H. Joren et al., "Sufficient context: A new lens on retrieval augmented generation systems," *ICLR 2025*. | [L] libro |
