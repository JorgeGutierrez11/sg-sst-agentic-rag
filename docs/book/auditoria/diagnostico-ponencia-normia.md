# Diagnóstico académico de la ponencia NormIA

**Alcance:** comprensión y diagnóstico. No se modificó ningún documento ni código.
**Fecha:** 2026-12-12.
**Foco:** bloque «Jorge — Fundamentos, arquitectura y desarrollo del sistema» (`docs/book/writing-block.md`).

**Convención de evidencia**

- **[V] Verificado:** comprobado directamente en un documento, en el código o en el historial de git (se indica la ubicación).
- **[I] Interpretación:** inferencia razonada a partir de lo verificado. Debe confirmarse con el equipo.
- **[R] Recomendación:** línea de trabajo propuesta. No está ejecutada.

---

## 0. Resumen ejecutivo

La ponencia comunica bien *qué* se construyó, pero todavía no defiende *por qué* se construyó así ni *cuánto* se puede confiar en la evidencia. Por gravedad, estos son los cinco problemas principales:

1. **La evidencia ARES que respalda las Tablas 2 y 4 no coincide con los archivos de resultados del propio proyecto** [V].
   - La corrida de calibración registrada en git da 0,62 / 0,62 / 0,20. El libro reporta 0,94 / 0,95 / 0,96.
   - Los archivos llamados `b1_antes` y `b2_antes` contienen exactamente los valores que la ponencia presenta como «Después».
   - La fidelidad estimada es 1,19 y 1,22, valores imposibles para una proporción, y se reporta como 100 %.
   - Este es el principal riesgo de la sustentación.
2. **Los experimentos y la evaluación ARES se ejecutaron sobre un corpus distinto del que describe la ponencia** [V].
   - Corpus de los experimentos: 8 documentos, incluida la Res. 2346/2007, que ya está derogada. Produjo 99 fragmentos padre y 313 hijos.
   - Corpus que describe la ponencia: 12 documentos, 161 padres y 541 hijos.
   - Corpus que hoy está desplegado: 231 padres y 572 hijos.
3. **El término «agente» no se define ni se justifica en la ponencia** [V].
   - Lo implementado es un *workflow* determinista en LangGraph con una sola bifurcación condicional.
   - El «agente de diagnóstico» es un motor de reglas con apoyo puntual de un LLM.
   - El libro define agente con autonomía, planificación y ReAct, rasgos que la implementación no tiene.
4. **El diseño experimental de selección de técnicas tiene vacíos defendibles solo parcialmente** [V/I].
   - No se compara cada técnica contra la configuración previa (no hay ablación).
   - Las diferencias entre técnicas están dentro de los intervalos de confianza, que no se reportan.
   - El mismo Conjunto B se usó para seleccionar las técnicas y para la evaluación final.
   - El Conjunto A no fue anotado por el experto, como establecía la propuesta.
5. **Hay desviaciones metodológicas frente a la propuesta aprobada (EISI) que no se declaran**, por ejemplo:
   - el diagnóstico no usa RAG;
   - ARES no se aplicó a las interacciones reales con usuarios;
   - el experto no evaluó una muestra de esas interacciones;
   - no hay «resumen ejecutivo» separado.

Como estimación cualitativa, las secciones de Jorge (A–F) hoy cubren aproximadamente un 25 % de lo pedido en `writing-block.md`. La sección **A (fundamentos) no existe** en la ponencia.

---

## 1. Comprensión general de la investigación

**Problema** [V: ponencia §Introducción; libro §Introducción]
Las MiPymes colombianas tienen dificultades para interpretar y aplicar las obligaciones del SG-SST:

- el Decreto 1072/2015;
- los Estándares Mínimos de la Res. 0312/2019, cuyas exigencias dependen del número de trabajadores y de la clase de riesgo.

**Pregunta de investigación** [V: libro y EISI]
«¿Cuál es el desempeño de un sistema de agentes LLM con arquitectura RAG que asista a las MiPymes colombianas de nivel de riesgo I en la consulta y diagnóstico de cumplimiento del SG-SST?»

**Objetivo general** [V]
Desarrollar y evaluar un sistema basado en IA generativa para la consulta, comprensión, diagnóstico y cumplimiento del SG-SST.

**Solución: NormIA** [V: código]

- **Consulta normativa:** un pipeline RAG avanzado orquestado en LangGraph. Sus etapas son:
  - perfil empresarial;
  - memoria por recuperación;
  - expansión de consulta;
  - recuperación híbrida (Chroma + BM25) con fusión RRF;
  - reranking con cross-encoder;
  - expansión al fragmento padre;
  - evaluación de relevancia con LLM (*grading*);
  - complemento de tablas vinculadas;
  - bifurcación con evidencia / sin evidencia;
  - generación con citas.
- **Diagnóstico:** catálogos JSON por rango de trabajadores y reglas declarativas de aplicabilidad y estado. Se apoya en un LLM para dos cosas: interpretar respuestas abiertas como sí/no y redactar las brechas. Calcula el puntaje según los artículos 27 y 28 de la Res. 0312 y genera un informe PDF.
- **Acceso:** API FastAPI y frontend Next.js, desplegados en un VPS.

**Evaluación** [V]

- ARES con un juez LLM (DeepSeek), usado para seleccionar técnicas y para comparar el sistema antes y después de las mejoras.
- Validación por un experto: 7 casos diseñados por el equipo.
- Sesiones con 10 empresas y encuestas Likert.

**Contribución** [I]
La contribución defendible no es «un sistema que funciona». Es:

- (a) una adaptación documentada y evaluada de técnicas RAG a un corpus normativo colombiano, con segmentación que respeta la estructura jurídica y trazabilidad por offsets;
- (b) una **arquitectura híbrida deliberada**: el LLM recupera y redacta, pero no decide el cumplimiento, que queda a cargo de reglas auditables;
- (c) un protocolo de evaluación en tres capas (automática, experta y con usuarios).

La ponencia no formula esta contribución de forma explícita. Hoy el lector la tiene que inferir.

---

## 2. Fuentes consultadas

| Fuente | Ubicación | Relevancia | Limitación |
|---|---|---|---|
| Ponencia en OneDrive | Enlace del encargo | Documento objeto de análisis | **Inaccesible:** HTTP 401 (requiere inicio de sesión). Ver §2.1. |
| Ponencia, copia local (.docx y .pdf, 4 nov 2026) | `docs/book/1. ENTREGABLES TG/NormIA consulta normativa…` | **Versión efectivamente analizada** | Puede no coincidir con la versión viva de OneDrive. La copia del directorio padre (20:36) tiene el mismo texto (verificado por diff). |
| Libro de trabajo de grado (.docx) | `docs/book/1. ENTREGABLES TG/Desarrollo de un sistema inteligente…docx` | Fuente detallada de método y resultados | El apartado de resultados de usuarios (Actividad 1) está vacío en el libro. Hay texto marcado en amarillo. |
| `writing-block.md` | `docs/book/` | Responsabilidades y estructura objetivo | — |
| Ponencia de referencia LOD-RoadTran18 | `docs/book/LOD_17julio_final.pdf` (12 pp.) | Modelo de estructura y estilo | Formato a dos columnas; la extracción de texto mezcla columnas. |
| Propuesta EISI | `../../EISI_2026-04-09_14-25-36_pg1409.pdf` (directorio padre del repo) | Compromisos metodológicos aprobados | En git figura como eliminado de su ruta anterior, pero existe en `Proyecto de grado/`. |
| `Analisis-plan-Jorge.md` | `Proyecto de grado/` | Observaciones sobre el diagnóstico (sept. 2026) | Es la única traza de observaciones de dirección. No hay actas de los directores. |
| Certificación de empresas | `1. ENTREGABLES TG/Certificación…docx` | Respaldo de la evaluación con empresas | No se analizó en profundidad (corresponde al bloque de Nelson). |
| Código | `agents/consulta_normativa/langchain_rag/graph.py`, `core/routes.py`, `agents/diagnostico_cumplimiento/**` | Contraste entre lo documentado y lo implementado | — |
| Corpus | `data/raw/`, `data/processed/chunks/*` e historial git (`f29b22f^`, `8c67da3`, `4c579b2`) | Cronología del corpus | — |
| Resultados ARES | Historial git, commit `b57c354` (rama remota): `evaluation/ares/resultados deepseek.md`, `evaluation/results/ares_outputs/**`, `evaluation/results/Actividad 3. Ares/**` | Verificación de cifras | **No están en la rama `dev` actual** (`evaluation/results/ares_runs/` solo tiene `.gitkeep`). El Conjunto A tampoco está versionado en `dev`. |
| `AGENTS.md` | Raíz del repo | Contratos del proyecto | Desactualizado: lista 8 normas, incluida la Res. 2346/2007. |

### 2.1 Permisos requeridos para OneDrive

- **Lectura:** el enlace devuelve 401 sin sesión iniciada. Hay dos opciones:
  - (a) compartirlo como «Cualquier persona con el vínculo puede ver»;
  - (b) exportar la versión vigente a `.docx` dentro de `docs/book/`. Es la opción recomendada, porque además queda versionada.
- **Escritura:** este entorno no tiene un conector de OneDrive ni de Microsoft Graph. Aunque el enlace se comparta con permiso de edición, la edición en línea no es viable desde aquí. La alternativa práctica es trabajar sobre `.docx` locales y que ustedes sincronicen.
- **Acción pendiente:** confirmar si la versión de OneDrive difiere de la copia del 4 de noviembre. Si difiere, algunos hallazgos de ubicación pueden haberse desplazado.

---

## 3. Análisis de la ponencia de referencia (LOD-RoadTran18)

**Estructura** [V]

1. Introducción: problema, proyecto y hoja de ruta de las secciones.
2. Contexto del dominio: puntos de acceso nacionales, regulación UE, combinación de datos.
3. Fundamentos: RDF, LOD, ontologías y trabajos relacionados, con identificación de una brecha.
4. El artefacto semántico central: la ontología DATEX II SRTI, con sus decisiones de diseño (completitud, modularidad, reutilización).
5. La arquitectura en tres capas, cada una con responsabilidad, componentes y justificación.
6. Resultados y discusión: validación frente a criterios de diseño, pruebas de carga con JMeter, ejemplo SPARQL, federación DCAT, potencial para IA.
7. Conclusiones.

Tiene 12 páginas, unas 9 000 palabras, 42 referencias y 5 figuras.

### 3.1 Prácticas aplicables a NormIA

| Práctica de la referencia | Evidencia | Aplicación a NormIA |
|---|---|---|
| Hoja de ruta explícita al final de la introducción | §1, último párrafo | La ponencia actual no la tiene. Es necesaria si se reorganiza según `writing-block.md` §2. |
| Fundamentos que *conducen* a la decisión: cada concepto termina explicando su papel en el proyecto | §3.1 cierra con la fragmentación de datos de tráfico; §3.3 cierra con la brecha y la ontología propia | Es el patrón que pide el bloque A: definir agente y RAG **en función de NormIA**. |
| El artefacto central tiene sección propia, con criterios de diseño numerados | §4: completitud, modularidad, reutilización | Equivalentes en NormIA: la segmentación restringida por regex (corpus) y la separación LLM/reglas (diagnóstico). |
| Arquitectura por capas, presentada con una figura y luego una subsección por capa (responsabilidad, componentes, por qué) | §5, Fig. 1, §5.1–5.3 | Responde directamente al bloque B (responsabilidad de cada componente y comunicación entre ellos). |
| Cada tecnología se introduce con su función y una referencia | FastAPI [45], Virtuoso [36], REST [49] | Hoy la ponencia menciona LangGraph, ChromaDB, FastAPI y Docker sin decir por qué (bloque C: «introducir LangGraph y explicar por qué»). |
| Subsección de «contribución» dentro de la arquitectura | §5.3.2 «Applied Research Contribution» | Útil para explicitar la contribución (ver §1). |
| Resultados ligados a los criterios de diseño | §6.1 enumera criterios y afirma que se cumplen | Es adaptable: contrastar cada decisión de NormIA con la evidencia que la respalda. |
| Se reconocen límites con cifras concretas | §6.2: degradación desde 75 usuarios, saturación en 200 | Equivale a reconocer los límites de ARES y del tamaño muestral. |

### 3.2 Prácticas que requieren adaptación

- **Extensión:** es un artículo de revista de 12 páginas. La ponencia es un «informe corto»: debe conservarse la lógica, no la extensión.
- **Peso del contexto de dominio:** las §2 y §2.1 ocupan mucho espacio. En NormIA, el contexto normativo es del bloque de Nelson y el 80 % debe ir a arquitectura y decisiones (`writing-block.md` §4).
- **Listas con viñetas en el cuerpo:** la referencia las usa mucho. En ponencias en español conviene usarlas solo para criterios numerados.

### 3.3 Prácticas no pertinentes o que no deben imitarse [I]

- Afirmaciones sin evidencia: «seamless interoperability», «AI-ready», «significantly enhances» (§1, §6.5, §7). La §6.1 declara que los criterios «se cumplieron», pero solo mide rendimiento (§6.2). Un evaluador exigente lo objetaría, y NormIA ya tiene un riesgo análogo con ARES.
- La §6.5 («Potential…») es especulativa. No conviene replicar una sección de potencial sin datos.
- Varias referencias del tipo «tools» son URLs genéricas. Sirve como recordatorio de priorizar literatura revisada por pares.

---

## 4. Diagnóstico general de la ponencia actual

**Distribución actual** [V: conteo aproximado sobre `ponencia.md`]

| Sección | Palabras (aprox.) |
|---|---|
| Resumen y abstract | ~350 |
| Introducción | ~270 |
| Metodología | ~1 500 |
| Resultados | ~1 100 |
| Conclusiones | ~330 |

Las secciones de Jorge (agente de consulta, diagnóstico e integración) suman unas 700 palabras. **No hay sección de fundamentos.**

### 4.1 Fortalezas [V]

- La delimitación a riesgo I está justificada por la aplicabilidad de la Res. 0312 (§Alcance).
- Hay advertencias honestas:
  - el informe «no constituye auditoría»;
  - el corpus «no es exhaustivo»;
  - se distingue «Información insuficiente» de «No cumple».
- La separación LLM/reglas en el diagnóstico está bien planteada como principio (§Agente de diagnóstico, párr. 1).
- El diseño de evaluación en tres capas coincide con la propuesta.
- La segmentación tiene una justificación técnica concreta: offsets exactos y límite de 350 tokens.

### 4.2 Debilidades e inconsistencias transversales

| # | Inconsistencia | Evidencia |
|---|---|---|
| G1 | Hilos de B2: «conversaciones de diez hilos» (ponencia, §Evaluación del sistema, 3.ª actividad) frente a «ocho hilos de diez interacciones» (libro) | Dataset: 8 hilos (T01–T08) × 10 [V] |
| G2 | Fragmentos hijo: 541 (ponencia, Tabla 1 y resumen) frente a 572 (libro, Tabla 3 y conclusiones). Padres: 161 en ambos, pero el corpus actual tiene 231. | Ver H-02 |
| G3 | Validación experta: «un profesional y un experto» (ponencia, Introducción) frente a un solo experto en resultados. El libro tiene marcada en amarillo «una segunda profesional». | Libro §Actividad 2 |
| G4 | El resumen y la introducción presentan NormIA como «aplicación web»; `writing-block.md` pide centrarlo en el sistema inteligente | Resumen, párr. 1; Conclusiones, párr. 1 |
| G5 | La palabra clave en inglés «generation-based recovery» es una traducción errónea de *retrieval-augmented generation* | Keywords |
| G6 | La referencia [7] tiene una URL mal formada: `https://arXiv.2506.05176` | Referencias |
| G7 | La Tabla 3 repite el encabezado en la última fila | Tabla 3 |
| G8 | Hay frases mal redactadas: «cuando fue posible, por se construyó por artículos normativos» | §Construcción del corpus, párr. 2 |
| G9 | Las conclusiones repiten resultados y no responden explícitamente la pregunta de investigación («¿cuál es el desempeño?») | §Conclusiones |
| G10 | Las técnicas se citan en bloque ([8]–[11] para seis técnicas). No hay referencias para Parent-Document Retrieval, Relevance Grading, memoria ni LangGraph. | §Agente de consulta, párr. 1 |

---

## 5. Diagnóstico detallado de las responsabilidades de Jorge

Leyenda de estado: ❌ ausente · ◐ parcial · ✅ cubierto.

### A. Fundamentos conceptuales — estado global ❌

| Ítem de `writing-block.md` | Estado | Contenido existente | Problema específico |
|---|---|---|---|
| Qué es un agente inteligente | ❌ | Ninguno en la ponencia. El libro (§Agentes basados en LLM) usa IBM (2024), Wang et al. (2024) y Yao et al. (ReAct). | La definición del libro (percibir, planificar, invocar herramientas, actuar de forma autónoma o semiautónoma) **no corresponde** a lo implementado. Ver H-03. |
| Por qué el componente de consulta es un agente | ❌ | El libro dice que «el agente puede descomponer una pregunta en subproblemas (qué norma aplica, qué artículos…)». | **[V] Falso para el código actual:** el grafo es lineal (`graph.py:126-163`) y su única condición es `evidence_route` (`core/routes.py:6-9`), que comprueba si quedan documentos. No hay descomposición, planificación ni selección de herramientas por el LLM. |
| El diagnóstico como agente o como módulo basado en reglas | ❌ | El libro lo llama «agente» y a la vez «basado en reglas». | Las decisiones las toman reglas (`domain/declarative_assessment.py`, `requirement_applicability.py`). El LLM interpreta respuestas abiertas como booleanos (`questionnaire/llm_boolean_interpreter.py`) y redacta las brechas (`reporting/normative_gap_enrichment.py`: «El modelo no decide cumplimiento…»). **No es un agente en ningún sentido técnico habitual.** |
| Qué es RAG | ❌ (en la ponencia) | Una sola frase con la cita [5] Lewis et al. en la Introducción. El libro sí lo desarrolla (Gao et al., 2023). | — |
| Elementos de la arquitectura RAG | ❌ | — | El libro describe un RAG «ingenuo» en 3 etapas. NormIA es un RAG **avanzado o modular** (pre-recuperación, recuperación, post-recuperación). La taxonomía de Gao et al. (2023), que ya está en la bibliografía del libro, es el marco natural y no se usa. |
| Definiciones adaptadas a NormIA | ❌ | — | Requiere reescribir desde cero, anclado en el código real. |

### B. Arquitectura general — estado global ◐ (bajo)

| Ítem | Estado | Problema |
|---|---|---|
| Arquitectura general | ❌ | No hay una figura ni una sección que muestre el sistema completo: corpus offline → índices → agente de consulta / módulo de diagnóstico → API → interfaz. La Figura 10 del libro (despliegue) mezcla infraestructura con lógica. |
| Responsabilidad de cada componente | ◐ | Está disperso entre §Construcción del corpus, §Agentes y §Integración. Falta la separación entre el pipeline offline (`pipeline/`) y el runtime online, que es una decisión arquitectónica real y defendible. |
| Comunicación entre componentes | ◐ | Solo se dice «solicitudes HTTP y mensajes JSON». Faltan: el estado del grafo (`RagGraphState`), el `thread_id` y la frontera entre el núcleo y la API. |
| Diagramas y nodos redundantes | ◐ | En la Figura 1 (ponencia), «Recuperación híbrida», «Fusión RRF» y «Normalización de documentos» son tres cajas para un mismo paso conceptual. «Guardar conversación» y «Actualizar memoria a largo plazo» pueden unificarse. El nodo «¿Hay evidencia suficiente?» induce a error (ver H-08). El reranker aparece como «ALA-MBERT»; el modelo real es `SINAI/ALIA-MrBERT-es-legal-administrative-reranker`. |
| Figuras referenciadas en el texto | ◐ | La Figura 1 y la Figura 2 aparecen sin que el párrafo las introduzca («como muestra la Figura 1…»). |

### C. Agente de consulta normativa — estado global ◐

Existe un párrafo de técnicas y otro de flujo, unas 230 palabras.

| Ítem | Estado | Problema |
|---|---|---|
| LangGraph: qué es y por qué | ❌ | Solo «La ejecución está orquestada en LangGraph». Hay que justificarlo: estado tipado compartido, bifurcaciones condicionales, *checkpointer* por `thread_id` y trazabilidad por nodo. Deben mencionarse alternativas (cadena LCEL, código imperativo) con criterio. |
| Flujo de consulta | ◐ | Es correcto en lo esencial. Omite el complemento de tablas vinculadas (`complement_linked_tables`), una decisión propia relevante para la Res. 0312 (tablas del art. 27). |
| Técnicas y procedencia bibliográfica | ◐ | Hay citas en bloque. Falta asociar técnica con referencia: Query Expansion → Jagerman et al. 2023; RRF → Cormack et al. 2009; BM25 → Robertson y Zaragoza 2009; cross-encoder → Nogueira y Cho 2019. Para Relevance Grading no hay cita en la ponencia (el libro tiene Yan et al. 2024, CRAG). Para Parent-Document y la memoria solo hay fuentes grises (MongoDB, LangChain). |
| Query Expansion: propósito y aplicación | ◐ | Se dice que amplía los términos sin reemplazar la pregunta. No se explica el problema (desajuste léxico entre el lenguaje del empleador y el jurídico) ni el control aplicado (filtrado de referencias normativas no mencionadas, según el libro, Etapa 2). |
| Recuperación híbrida, RRF y reranking | ◐ | Solo se enuncian. Falta el porqué: los términos exactos («artículo 2.2.4.6.8», «COPASST») favorecen la búsqueda léxica; las paráfrasis favorecen la densa; RRF evita calibrar puntajes heterogéneos. |
| Parent-Document Retrieval | ◐ | «Obtiene el contexto padre». No se discute el compromiso entre la precisión del hijo y el contexto del padre, ni el tamaño máximo del padre. En el corpus de evaluación llegaba a **21 048 tokens** según el libro, por fallos de detección de artículos. |
| Validación de fuentes y contexto conversacional | ◐ | Se mencionan sin explicar qué decide el LLM ni qué ocurre si falla. El libro sí lo explica: si el *grading* falla, conserva los documentos. |
| Justificación con los experimentos | ◐ | La Tabla 2 muestra solo la técnica ganadora, sin las alternativas, sin intervalos de confianza y sin comparación contra la configuración previa. Ver H-04. |
| Herramientas y alternativas | ❌ | No se justifican ChromaDB, Qwen3-Embedding-0.6B, el reranker ni DeepSeek. La revisión fijada del modelo (`DEFAULT_EMBEDDING_MODEL_REVISION`) es un argumento de reproducibilidad que no se usa. |

### D. Módulo de diagnóstico — estado global ◐ (el más avanzado)

| Ítem | Estado | Problema |
|---|---|---|
| Por qué un enfoque basado en reglas | ◐ | «En lugar de delegar las decisiones normativas a la generación libre de un LLM». Es correcto pero escueto. Falta el argumento central: determinismo, auditabilidad, reproducibilidad del puntaje del art. 27 y que el puntaje es aritmética normada, no interpretación. |
| Representación y evaluación de requisitos | ◐ | Se mencionan los catálogos JSON. No se describe la estructura (requisito → preguntas → condiciones), el enrutamiento con `depends_on` ni la versión del catálogo (v2.1). |
| Aplicabilidad | ◐ | Hay dos mecanismos que no se distinguen: (a) qué estándares aplican según el rango de trabajadores (art. 27) y (b) qué preguntas aplican según respuestas previas. |
| Papel del LLM | ◐ | Solo se menciona la interpretación de respuestas abiertas. **Omite** que el LLM también redacta la explicación de las brechas (`normative_gap_enrichment.py`). Hay que declarar ambas funciones y su límite. |
| Generación y presentación de resultados | ✅/◐ | Está bien descrita. Hay una tensión metodológica sin discutir: «Información insuficiente» se muestra como 0 en la columna «No cumple». El experto lo observó (DG-02, DG-03: 2/3 en cálculo). |
| Por qué difiere del agente de consulta | ◐ | Se insinúa («adopta un enfoque distinto»). Falta argumentarlo como decisión de diseño: tareas de clasificación normada frente a tareas de comprensión abierta. |
| Desviación respecto de la propuesta | ❌ | En la EISI, el diagnóstico «consultará el corpus mediante el pipeline RAG» y generará «un reporte… y un resumen ejecutivo». **[V]** El módulo no importa nada de recuperación (solo `core.llm`). La desviación no se declara. |

### E. Integración del sistema — estado global ◐ (con sesgo)

- Unas 180 palabras, centradas en el stack y la infraestructura: Next.js, Tailwind, Docker, Cloudflare, GHCR, 2 vCPU y 8 GB.
- `writing-block.md` pide justo lo contrario: describir la interacción entre usuario y sistema inteligente y presentar la web solo como medio de acceso.
- **No hay** descripción de la interacción: cómo un turno conversacional recorre el sistema, qué ve el usuario (citas, fragmentos) y cómo eso apoya la confianza.
- Hay detalles de infraestructura sin valor académico para una ponencia: CPU y RAM del VPS, GHCR, Tailwind.

### F. Evaluación técnica (ARES) — estado global ◐ con riesgo crítico

| Ítem | Estado | Problema |
|---|---|---|
| Describir la evaluación con ARES | ◐ | No se explica qué hace ARES: juez LLM más PPI con conjunto anotado. Tampoco se dice que el juez se calibró con ejemplos *few-shot* sobre un conjunto mayoritariamente sintético. |
| Resultados B1 y B2 | ◐ | **Las cifras no coinciden con los archivos fuente.** Ver H-01. |
| Significado e interpretación de las métricas | ❌ | No se definen la relevancia del contexto, la fidelidad ni la relevancia de la respuesta. |
| Reducir decimales | ◐ | La Tabla 2 usa 4 decimales; la Tabla 4 usa «98,75 %» y «+63,75 p. p.». |
| ARES como estimación de un juez, no verificación jurídica | ◐ | La nota de la Tabla 4 dice «predicciones obtenidas mediante ARES». No hay advertencia explícita y la discusión afirma «evidencia un mejor comportamiento». |

---

## 6. Análisis argumentativo y conceptual

### 6.1 «Agente», «sistema inteligente», «autonomía» y «confiabilidad»

- **Agente** [V/I]
  - En la literatura que el propio libro cita (Wang et al. 2024; Yao et al. 2023), un agente LLM decide dinámicamente qué acción o herramienta usar. LangChain, que también se cita, distingue *workflows* (caminos predefinidos) de *agents*.
  - El agente de consulta sigue un camino fijo de 13 nodos con una bifurcación basada en una condición vacía o no vacía. Las decisiones del LLM son locales (expandir, juzgar relevancia, generar) y no alteran el flujo, salvo indirectamente cuando el *grading* descarta todo.
  - Por eso, la denominación más precisa es «**flujo RAG agéntico de baja autonomía**» o «**workflow RAG con componentes decisorios basados en LLM**».
  - Puede defenderse como *agente* solo bajo una definición mínima (percibir el entorno, que incluye la consulta, el perfil y la memoria; actuar; mantener estado), por ejemplo la clásica de Russell y Norvig. Esa definición debe declararse explícitamente y reconocer el nivel de autonomía.
  - Que la autonomía sea baja **es una virtud defendible en un dominio normativo**: predecibilidad y trazabilidad. Hoy el documento no hace ese argumento.
- **Módulo de diagnóstico**
  - Es un sistema basado en reglas con asistencia de LLM. Llamarlo «agente» expone al equipo a una objeción directa.
  - `writing-block.md` ya lo intuye: «Revisar si … es más preciso denominarlo módulo de diagnóstico basado en reglas».
  - La evidencia del código lo confirma.
- **Sistema inteligente:** el término está en el título del libro, pero nunca se define. El argumento natural es la combinación de componentes de IA (recuperación semántica, LLM) con conocimiento experto codificado (reglas).
- **Confiabilidad:** la Introducción del libro y la EISI dicen que «su confiabilidad es evaluada…».
  - Ninguna de las tres evaluaciones mide confiabilidad en un sentido técnico: ni consistencia entre ejecuciones ni corrección jurídica sistemática.
  - Miden pertinencia y fundamentación estimadas, el juicio experto en 7 casos y la percepción de los usuarios.
  - Conviene sustituir el término o acotarlo.

### 6.2 Decisiones insuficientemente justificadas

| Decisión | Justificación actual | Lo que falta |
|---|---|---|
| Elegir la técnica por el promedio simple de 3 métricas ARES | «Para resumir la comparación se calculó el promedio» (libro) | Por qué pesan igual. Las diferencias están dentro de los intervalos: QE CR 0,95 con IC [0,875; 1,00] frente a MQ 0,8475 [V: `query_expansion.md`]. No hay prueba de significancia. |
| Relevance Grading como «mejora» | Ganó dentro de su grupo (0,9333) | Su relevancia del contexto (0,855) es **menor** que la de la configuración anterior R3 (0,955). Nunca se compara contra «no añadir validación». Un evaluador puede preguntar si empeoró el sistema. |
| Etapas acumulativas o aisladas | La EISI dice «cada etapa introducirá una mejora sobre el agente completo de la etapa anterior»; el libro, Fase 1, dice «se incorporan de forma aislada» | Contradicción sin resolver. Determina cómo se interpretan las Tablas 7–10. |
| 350 tokens como máximo del hijo; 250 y 1 500 para el padre | Ninguna | Es un parámetro sin fundamento. Puede apoyarse en la ventana del embedder y del reranker, en Ferraris et al. (2024) o en una prueba empírica. |
| Elección de Qwen3-Embedding-0.6B | MTEB y soporte multilingüe | No se dice por qué la variante de 0,6B: costo y CPU en el despliegue. Es un argumento legítimo no expresado. |
| DeepSeek como generador **y** como juez | Contexto de 1M y soporte del español | **Sesgo de autoevaluación:** el mismo proveedor genera y juzga. No se discute. |
| Puntaje 0 para «Información insuficiente» y máximo para «No aplica» | Art. 27 | La regla de «No aplica» con puntaje máximo debe citarse textualmente de la Res. 0312. La de «insuficiente = 0» es una decisión del equipo y debe declararse como tal. |
| El diagnóstico no usa RAG, en contra de la EISI | Ninguna | Hay que declarar la desviación y justificarla. El argumento natural es que la aplicabilidad y el puntaje son deterministas. |

### 6.3 Afirmaciones cuestionables o sin respaldo

1. «Si no identifica evidencia adecuada, devuelve un mensaje de insuficiencia en lugar de producir una respuesta normativa sin respaldo» (ponencia, Agente de consulta).
   - [V] `evidence_route` solo comprueba `state.get("documents")`.
   - El mensaje de *fallback* lo **genera el LLM** (`fallback_answer_node(llm)`, `graph.py:215`).
   - La afirmación es correcta en espíritu, pero «evidencia adecuada» sobrestima el mecanismo: no hay verificación de suficiencia, que era justamente la técnica descartada (Sufficient-Context Gate).
2. «Retrieval Relevance Grading» se presenta como «validación de evidencia». Es un filtro de relevancia por fragmento. No valida la exactitud ni la vigencia normativa.
3. «Los resultados muestran incrementos… lo que evidencia un mejor comportamiento del agente» (Tabla 4).
   - El juez evalúa campos `Document` construidos de forma distinta antes y después (el libro, Actividad 3: en B2 «se incorporó el contexto empresarial… cuando este había sido generado»).
   - La comparación está confundida. Ver además H-01.
4. «La evaluación se realizó utilizando un modelo de lenguaje como juez, previamente calibrado.» La corrida de calibración registrada muestra advertencias de formato de etiquetas (`Incorrect label '1'… use [[Yes]]`) y advertencias de PPI (`Mean of empty slice`) [V: `resultados deepseek.md`].
5. Conclusiones del libro: «Estos resultados validaron con éxito el conjunto A». La calibración valida al **juez** contra el conjunto A, no al conjunto.
6. El agente puede «descomponer una pregunta en subproblemas» (libro, Marco referencial). No está implementado.

### 6.4 Brecha entre lo implementado y lo demostrado

- **Implementado pero no evaluado:**
  - el complemento de tablas;
  - el perfil empresarial (CIIU, clase de riesgo);
  - el comportamiento con normativa derogada (solo el caso CN-04, parcialmente cumplido);
  - el diagnóstico con ARES. No aplica porque no es RAG; el diagnóstico solo tiene 3 casos expertos.
- **Evaluado sobre otro sistema:** los experimentos (ago.–sept.) y las corridas «antes/después» (commit del 2026-10-19) se hicieron con el corpus de 8 normas. El sistema desplegado y descrito usa 12 normas y un corpus reconstruido el 24–25 de octubre [V]. Debe confirmarse sobre qué versión interactuaron el experto y las empresas.
- **Prometido en la EISI y no ejecutado sin declararlo:**
  - Conjunto A anotado por el experto;
  - ARES sobre las interacciones reales;
  - el experto evaluando una muestra de esas interacciones;
  - intervalos de confianza reportados;
  - cinco etapas (hay cuatro dimensiones).

---

## 7. Preguntas potenciales de los evaluadores

**Sobre conceptos**

1. ¿Qué hace «agente» a su componente de consulta? ¿Qué decide el sistema por sí mismo que no esté fijado por ustedes?
2. Si el diagnóstico decide con reglas, ¿por qué llamarlo agente? ¿Qué aporta el LLM que no aportaría un formulario?
3. ¿Qué entienden por «sistema inteligente» y por «confiabilidad»? ¿Cómo midieron esta última?

**Sobre ARES**

4. Su tabla de calibración reporta 0,94–0,96, pero en el Conjunto A solo el 20 % de los registros tiene relevancia de respuesta positiva. ¿Cómo puede la estimación ser 0,96?
5. ¿Cómo una fidelidad de 1,19 se convierte en 100 %?
6. ¿Quién anotó el Conjunto A? ¿Cómo se validaron los 160 ejemplos sintéticos? ¿Se midió el acuerdo entre anotadores?
7. ¿Por qué usar el mismo proveedor para generar y para juzgar?
8. ¿Las diferencias entre técnicas (por ejemplo 0,9775 frente a 0,9758) son estadísticamente significativas? ¿Cuáles son los intervalos?
9. Seleccionaron las técnicas con el Conjunto B y luego evaluaron el sistema final con el mismo Conjunto B. ¿No sobreestima eso el desempeño?
10. ¿Por qué el *grading* reduce la relevancia del contexto frente a R3 y aun así se incorporó?

**Sobre el corpus y la versión evaluada**

11. ¿Sobre qué corpus se ejecutaron los experimentos? ¿Incluía la Res. 2346/2007, derogada?
12. ¿Las cifras de la Tabla 1 corresponden al sistema evaluado o al desplegado?

**Sobre el diagnóstico**

13. ¿Por qué un «No sé» o una respuesta insuficiente vale 0 y no se excluye? ¿Está en la norma o es una decisión suya?
14. ¿Cómo se garantiza que la interpretación del LLM de respuestas abiertas no cambia el estado de un requisito de forma inconsistente? ¿Se probó la estabilidad?

**Sobre la contribución**

15. ¿Cuál es la contribución investigativa más allá de ensamblar técnicas existentes?

---

## 8. Inventario priorizado de hallazgos

### Crítica

#### H-01 — Las cifras ARES de la ponencia no son trazables a los resultados registrados y contienen estimaciones inválidas

- **Ubicación:**
  - ponencia: Tabla 2, Tabla 4 y §Evaluación automatizada;
  - libro: Tabla 6 (calibración), Tabla 17 y Conclusiones.
- **Problema:** hay tres discrepancias verificables.
  - (a) **Calibración.** El libro reporta ARES 0,94 [0,910; 0,970], 0,95 y 0,96, con exactitud del juez de 0,935 / 0,955 / 1,000.
    - La corrida registrada da 0,62 [0,542; 0,698], 0,62 [0,530; 0,710] y 0,20 [0,145; 0,255], con exactitud de 0,935 / **0,805** / 1,000.
    - La distribución real de etiquetas del Conjunto A (40 × 111, 40 × 110, 40 × 100, 40 × 010, 40 × 000) da prevalencias de 0,60 / 0,60 / 0,20, coherentes con la corrida registrada e **incompatibles** con 0,94–0,96.
  - (b) **Antes/después.** Los archivos `b1_antes_ares.md` y `b2_antes_ares.md` contienen CR 0,93 / AF 1,1925 / AR 1,00 (B1) y 0,94 / 1,2225 / 0,9875 (B2). Son exactamente los valores «Después» de la Tabla 4.
    - No se encontró ningún archivo con los valores «Antes» (72/87/68 y 38/81/35).
    - Además, el contexto recuperado en los TSV «antes» (mediana de ~13 000 caracteres) es similar al de «después» (~12 000) y no al de una línea base de 5 fragmentos hijo (~1 200 tokens) [I].
  - (c) **Fidelidad > 1.** 1,1925 y 1,2225 se reportan como 100 %. El propio informe interno lo advertía: «Una predicción de ARES mayor que 1.0 en fidelidad, lo que sugiere revisar calibración/PPI».
- **Evidencia:** `git show b57c354:"evaluation/ares/resultados deepseek.md"`; `b57c354:"evaluation/results/Actividad 3. Ares/ares results/b1_antes_ares.md"`; libro, Tabla 5 (distribución del Conjunto A).
- **Impacto académico:** compromete la principal evidencia cuantitativa del agente de consulta y la integridad percibida del trabajo. Una sola pregunta del jurado puede invalidar la sección F.
- **Línea de solución:**
  - reconstruir la trazabilidad de cada cifra hasta un archivo de corrida;
  - si existen corridas posteriores no versionadas, recuperarlas;
  - si no existen, recalcular o reportar las cifras reales;
  - reportar los intervalos de confianza;
  - truncar o explicar las estimaciones fuera de [0, 1];
  - corregir el formato de etiquetas (`[[Yes]]`/`[[No]]`) y volver a correr si es necesario.
- **Información requerida:**
  - salidas originales de todas las corridas, incluidas las de otras máquinas (la ruta `/home/pavlov/...` indica otro equipo);
  - el Conjunto A final;
  - confirmación de qué archivo es «antes» y cuál «después».

#### H-02 — El corpus descrito no es el corpus evaluado

- **Ubicación:** ponencia, §Construcción del corpus, Tabla 1 y Resumen; libro, Tabla 3 y Fase 2.
- **Problema:** hay al menos tres corpus distintos y el documento mezcla sus cifras.

| Momento | Commit | Normas | Padres | Hijos | Observación |
|---|---|---|---|---|---|
| Hasta el 23-oct | `f29b22f^` | 8 (incluida la Res. 2346/2007, derogada) | 99 | 313 | Corpus usado en los experimentos ARES (ago.–sept.) y en las corridas «antes/después» (19-oct) [V por fechas] |
| 24-oct | `8c67da3` | 12 | 161 | 541 | Cifras de la ponencia. Previo a la corrección de títulos en negrita-cursiva (padre máximo de 21 048 tokens) |
| 25-oct (actual) | `4c579b2` | 12 | 231 | 572 | Desplegado. Padre máximo de 4 252 tokens. El libro mezcla 161 padres con 572 hijos |

- **Impacto:** los resultados experimentales no corresponden al sistema que se describe; la reproducibilidad queda comprometida.
- **Línea de solución:**
  - declarar la versión del corpus por cada evaluación;
  - actualizar la Tabla 1 al corpus vigente;
  - discutir el efecto como limitación o re-ejecutar la evaluación.
- **Información requerida:** fecha y versión desplegada durante las sesiones con las empresas y con el experto.

#### H-03 — «Agente» sin definir y no correspondiente a la implementación

- **Ubicación:** título de las secciones §Agente de consulta y §Agente de diagnóstico, Resumen y Conclusiones. No hay sección de fundamentos.
- **Evidencia:** `graph.py:124-163` (flujo lineal), `core/routes.py:6-9`, `reporting/normative_gap_enrichment.py:26-29`; libro, §Agentes basados en LLM.
- **Impacto:** es una objeción conceptual predecible y directamente señalada en `writing-block.md` A.
- **Línea de solución:**
  - sección 2.1 con una definición declarada y un espectro de autonomía (workflow ↔ agente);
  - ubicar el componente de consulta como RAG agéntico de baja autonomía, y argumentarlo como ventaja;
  - renombrar el diagnóstico como «módulo de diagnóstico basado en reglas asistido por LLM»;
  - ajustar la pregunta de investigación o su interpretación. Esto es transversal con Nelson (resumen) y con el libro.
- **Información requerida:** la decisión del equipo y de los directores sobre la terminología, porque afecta el título del libro y la pregunta de investigación.

### Alta

#### H-04 — Diseño de selección de técnicas sin control ni significancia

- **Ubicación:** ponencia, Tabla 2 y §Comparación de técnicas; libro, Tablas 7–10.
- **Problemas:**
  - no hay comparación contra la configuración previa;
  - la selección se hace por un promedio no justificado;
  - no se reportan los IC, aunque se solaparían: QE CR [0,875; 1,00];
  - el *grading* reduce CR frente a R3;
  - el Conjunto B se usó para seleccionar y para evaluar;
  - la fidelidad tiene techo (1,0 en 11 de 12 corridas), por lo que no discrimina.
- **Evidencia:** `b57c354:evaluation/results/ares_outputs/**`.
- **Impacto:** el argumento «técnicas seleccionadas mediante comparaciones con ARES» queda débil.
- **Solución:**
  - presentar las tres alternativas con sus IC;
  - declarar las limitaciones (n = 80, juez único, efecto techo);
  - justificar con criterios mixtos (desempeño, costo, latencia, riesgo) explícitamente;
  - discutir el caso del *grading*.
- **Requerido:** IC de todas las corridas; confirmar si las etapas fueron acumulativas.

#### H-05 — Conjunto A no anotado por el experto y mayoritariamente sintético

- **Ubicación:** ponencia, §Diseño de la evaluación automatizada; libro, Fase 3. EISI: «tripletas anotadas manualmente por el experto».
- **Problema:**
  - el 80 % son negativos construidos por modificación intencional;
  - el juez probablemente reconoce negativos obvios, lo que puede inflar su exactitud;
  - no se declara quién anotó.
- **Solución:** declarar la autoría y el procedimiento, reconocer la desviación y discutir el sesgo hacia negativos fáciles.
- **Requerido:** quién redactó y validó las 40 preguntas base.

#### H-06 — Desviaciones no declaradas respecto de la propuesta (EISI)

Diagnóstico sin RAG; sin resumen ejecutivo separado; ARES sobre B y no sobre las interacciones con usuarios; experto sobre 7 casos diseñados y no sobre una muestra de interacciones; despliegue en VPS en lugar de Vercel/Render; cuatro dimensiones en lugar de cinco etapas.

- **Impacto:** un evaluador que conozca la propuesta lo detectará.
- **Solución:** un párrafo de «ajustes metodológicos respecto de la propuesta» con la razón de cada ajuste.
- **Requerido:** las razones reales de cada cambio.

#### H-07 — No hay arquitectura general ni explicación de componentes

- **Ubicación:** ausente. `writing-block.md` B.
- **Solución:** una figura de arquitectura lógica (offline/online, núcleo/API/interfaz), con una subsección por componente (patrón LOD §5).
- **Requerido:** acuerdo sobre el nivel de abstracción.

#### H-08 — El mecanismo de evidencia se describe con más alcance del que tiene

- **Ubicación:** ponencia, §Agente de consulta, párr. 2 («Si no identifica evidencia adecuada…»); Figura 1 («¿Hay evidencia suficiente?»).
- **Evidencia:** `core/routes.py:9` (lista vacía o no); `graph.py:215` (el fallback lo redacta el LLM).
- **Solución:** describirlo como «si el filtro de relevancia descarta todos los fragmentos…» y renombrar el nodo.

#### H-09 — Sección F: métricas sin definir y sin advertencia de juez

- **Ubicación:** ponencia, §Evaluación automatizada y Tabla 4.
- **Solución:**
  - definir las tres métricas;
  - declarar que son estimaciones de un juez LLM, no una verificación jurídica;
  - reducir los decimales;
  - discutir la construcción distinta de `Document` antes y después.

### Media

| ID | Hallazgo | Ubicación | Solución |
|---|---|---|---|
| H-10 | LangGraph, ChromaDB, Qwen3, el reranker y DeepSeek se mencionan sin justificación ni alternativas | §Agente de consulta; §Corpus (indexación) | Una tabla de decisión por herramienta (función, alternativa, criterio) |
| H-11 | El papel del LLM en el diagnóstico está incompleto: omite la redacción de brechas | §Agente de diagnóstico, párr. 1 | Declarar ambas funciones y su límite |
| H-12 | «Información insuficiente = 0» presentado como regla normativa; es una decisión del equipo | §Agente de diagnóstico, párr. 2 | Justificar (enfoque conservador) y citar el art. 27 para «No aplica» |
| H-13 | Integración centrada en infraestructura: vCPU, RAM, GHCR, Tailwind | §Integración y despliegue | Reorientar a la interacción usuario–sistema; mover la infraestructura a una frase |
| H-14 | Bibliografía técnica débil: gris y de divulgación (Medium, IBM, blogs; varios enlaces con `utm_source=chatgpt.com`); sin fuentes para Parent-Document, memoria ni LangGraph | Libro, Referencias; ponencia [8]–[11] | Sustituir por literatura revisada; limpiar los parámetros de rastreo de las URL |
| H-15 | Inconsistencias numéricas y de redacción: B2 de 8 o de 10 hilos; 541 o 572 hijos; uno o dos expertos; Tabla 3 con encabezado duplicado | Ver §4.2 G1–G8 | Unificar las cifras con una única fuente de verdad |
| H-16 | Figura 1 con nodos redundantes y error de nombre («ALA-MBERT») | Figura 1 | Unificar nodos (recuperación híbrida + RRF + normalización; guardado + memoria); corregir el nombre |
| H-17 | No se explicita la contribución investigativa | Introducción y Conclusiones | Párrafo de contribución (ver §1) |

### Baja

| ID | Hallazgo | Solución |
|---|---|---|
| H-18 | Keyword «generation-based recovery» | «retrieval-augmented generation» (coordinar con Nelson) |
| H-19 | URL mal formada en la referencia [7] | `https://arxiv.org/abs/2506.05176` |
| H-20 | Una pregunta de B2 (hilo T02) plantea una empresa de riesgo II, fuera de alcance | Mencionarlo o justificarlo como caso de borde |
| H-21 | `AGENTS.md` lista un corpus de 8 normas, desactualizado | Actualizar fuera de la ponencia (no es parte del entregable) |

---

## 9. Recomendaciones preliminares (sin ejecutar)

1. **Antes de redactar, resolver la base de evidencia (H-01, H-02).**
   - Inventariar cada cifra cuantitativa de la ponencia y vincularla a un archivo de corrida y a una versión del corpus.
   - Sin esto, cualquier reescritura de F, C o de la Tabla 1 se apoya en datos posiblemente incorrectos.
   - Decidir entre dos caminos: (a) re-ejecutar ARES sobre el sistema vigente con etiquetas corregidas y reportar los IC, o (b) reportar las corridas existentes con su versión y sus limitaciones.
2. **Fijar la terminología (H-03) con los directores**, porque se propaga al título, a la pregunta, al resumen y al libro. Propuesta inicial: «sistema inteligente» compuesto por un «agente RAG de consulta (autonomía acotada)» y un «módulo de diagnóstico basado en reglas asistido por LLM».
3. **Construir la sección 2 (fundamentos)** con el patrón de LOD §3: cada concepto termina en su papel en NormIA.
   - Para agentes: definición mínima, espectro de autonomía y posición de NormIA.
   - Para RAG: taxonomía naive/avanzado/modular (Gao et al., 2023) y mapeo de cada técnica de NormIA a pre-recuperación, recuperación o post-recuperación.
4. **Arquitectura (B)** como eje de la ponencia (80 %): una figura de arquitectura lógica, responsabilidades y comunicación, y diagramas simplificados.
5. **Agente de consulta (C)** narrado como problema → técnica → evidencia → decisión. La tabla de experimentos debe mostrar las alternativas con sus IC y discutir honestamente los casos ambiguos (*grading*, efecto techo).
6. **Diagnóstico (D)** argumentado como decisión de diseño: aritmética normada → reglas; interpretación de lenguaje libre → LLM acotado. Declarar la desviación de la EISI.
7. **Integración (E)** reorientada a la interacción y la trazabilidad visible para el usuario (citas y fragmentos).
8. **Párrafo de ajustes respecto de la propuesta (H-06)** y de limitaciones de validez: juez único y mismo proveedor, n = 80, conjunto sintético, selección y prueba sobre B, corpus evaluado ≠ desplegado. Coordinar con Nelson (cierre).
9. **Consolidar la bibliografía:** sustituir las fuentes grises por literatura revisada por pares para cada técnica.

### Información que el equipo debe aportar para continuar

- Acceso a la versión vigente de OneDrive (ver §2.1).
- Salidas originales de ARES no versionadas, si las hay, y el Conjunto A final.
- La versión del sistema y del corpus usada con las empresas y con el experto.
- Quién construyó y anotó el Conjunto A.
- Si las etapas experimentales fueron acumulativas o aisladas.
- Las razones de cada desviación respecto de la EISI.
- Observaciones escritas de los directores, si existen, más allá de `Analisis-plan-Jorge.md`.
