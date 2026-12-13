# Paso 0 — Preparación

**Estado:** cerrado el 2026-12-13. D-02, D-03 y D-04 resueltas (§6).

## 1. Extensión actual [V]

La ponencia vigente ocupa 10 páginas en PDF y tiene unas 3 200 palabras de cuerpo (sin resumen, abstract ni referencias).

| Sección actual | Palabras | Responsable | Bloque `writing-block.md` |
|---|---:|---|---|
| Introducción | 248 | Nelson | B (Nelson) |
| Alcance y estrategia | 68 | — | — |
| Construcción del corpus | 217 | Nelson | C (Nelson) |
| Diseño de la evaluación automatizada | 123 | Nelson | F (pendiente) |
| Agente de consulta | 160 | **Jorge** | **C** |
| Agente de diagnóstico | 238 | **Jorge** | **D** |
| Integración y despliegue | 132 | **Jorge** | **E** |
| Evaluación del sistema (método) | 369 | Nelson | D (Nelson) / F |
| Resultados: procesamiento | 91 | Nelson | C (Nelson) |
| Resultados: comparación de técnicas | 115 | **Jorge** | **C** (experimentos) |
| Resultados: integración y aplicabilidad | 90 | **Jorge** | **D/E** |
| Resultados: evaluación del sistema | 665 | Nelson | D (Nelson) / F |
| Conclusiones | 260 | Nelson | E (Nelson) |
| **Fundamentos (A) y arquitectura (B)** | **0** | **Jorge** | **A, B** |

**Diagnóstico de la distribución:**

- Arquitectura, decisiones y desarrollo suman unas 1 050 palabras (corpus, los dos agentes, integración y comparación de técnicas). Es el **33 %** del cuerpo.
- La evaluación (método y resultados) suma unas 1 150 palabras, el **36 %**.
- La regla de `writing-block.md` §4 pide **80 / 20**. Además, ubica los *fundamentos* dentro del 20 %, junto con el contexto, la evaluación y las conclusiones.
- Consecuencias:
  - el bloque A debe ser **breve y funcional**;
  - la evaluación de Nelson debe **reducirse** (se le avisa con un comentario).

## 2. Presupuesto de palabras (aprobado, D-04)

Supuesto: cuerpo de unas 4 200 palabras, es decir, de 12 a 13 páginas con el formato actual.

| Grupo | Sección | Palabras | Responsable |
|---|---|---:|---|
| 20 % (~850) | Introducción | 250 | Nelson |
| | **A. Fundamentos (agentes + RAG)** | **250** | **Jorge** |
| | Evaluación y resultados (incluye F) | 250 | Nelson |
| | Conclusiones, limitaciones y trabajo futuro | 100 | Nelson |
| 80 % (~3 350) | Construcción del corpus | 700 | Nelson |
| | **B. Arquitectura general** | **450** | **Jorge** |
| | **C. Agente de consulta normativa** (incluye la justificación experimental) | **1 100** | **Jorge** |
| | **D. Módulo de diagnóstico** | **700** | **Jorge** |
| | **E. Integración del sistema** | **400** | **Jorge** |

Total para Jorge: unas **2 900 palabras**; hoy son unas 795.

## 3. Inventario de referencias

### 3.1 Referencias del libro reutilizables, por bloque [V: bibliografía del libro]

| Bloque | Necesidad | Referencia del libro | ¿Sirve? |
|---|---|---|---|
| A | Definición de agente LLM | Wang et al. (2024), *A survey on LLM based autonomous agents*, Front. Comput. Sci. | Sí (revisada por pares) |
| A | Agentes que razonan y actúan | Yao et al. (2023), *ReAct*, ICLR | Sí, como contraste (NormIA no es ReAct) |
| A | RAG agéntico | Singh et al. (2025), *Agentic RAG: A survey*, arXiv | Sí (preprint; sirve para el espectro de autonomía) |
| A | Workflow frente a agente | LangChain (s. f.) | Débil (fuente gris) |
| A | Definición de agente | IBM (2024) | **No** (divulgación); hay que sustituirla |
| A | RAG (origen) | Lewis et al. (2020), NeurIPS | Sí (ya es [5] en la ponencia) |
| A | Taxonomía de RAG básico / avanzado / modular | Gao et al. (2023), *RAG for LLMs: A survey*, arXiv | Sí |
| A | Revisión de RAG | Oche et al. (2025), arXiv | Opcional |
| A | LLM | Minaee et al. (2024); Zhao et al. (2023) | Opcional |
| C | Query Expansion | Jagerman et al. (2023) | Sí (ya es [10]) |
| C | BM25 | Robertson y Zaragoza (2009) | Sí (ya es [8]) |
| C | RRF | Cormack et al. (2009), SIGIR | Sí (ya es [9]) |
| C | Reranking con cross-encoder | Nogueira y Cho (2019) | Sí (ya es [11]) |
| C | Relevance Grading | Yan et al. (2024), *Corrective RAG*, arXiv | Sí; falta en la ponencia |
| C | Alternativas descartadas | Ma et al. (2023), Query Rewriting, EMNLP; Madaan et al. (2023), Self-Refine; Joren et al. (2025), Sufficient Context, ICLR | Sí, si se mencionan las alternativas |
| C | Embeddings | Zhang et al. (2025), Qwen3 Embedding | Sí (ya es [7]; URL a corregir) |
| C | Segmentación jurídica | Ferraris et al. (2024), JURIX | Sí (también la usa Nelson) |
| C | RAG en seguridad laboral | Kim (2024), Autom. Constr.; Tran et al. (2024) | Sí, para contextualizar decisiones |
| C | Parent-Document Retrieval | MongoDB (s. f.) | **No** (documentación de proveedor); hay que buscar |
| C | Memoria conversacional | LangChain (s. f.), *Memory overview* | Débil; hay que buscar |
| C | LangGraph | — | **Falta**; la documentación oficial es aceptable como cita de herramienta |
| C | Reranker ALIA-MrBERT | — | **Falta**; ficha del modelo o artículo del grupo SINAI |
| D | Sistemas basados en reglas / separación de decisiones | — | **Falta** |
| D | Marco normativo (Res. 0312 arts. 27–28) | Res. 0312/2019 | Sí (ya es [2]) |
| E | — | — | No requiere literatura especializada |

### 3.2 Vacíos que requieren búsqueda (siguiente paso, cuando se trabaje cada bloque)

| # | Vacío | Bloque | Ejemplos de candidatos a verificar (no confirmados) |
|---|---|---|---|
| R1 | Definición clásica de agente | A | Russell y Norvig, *Artificial Intelligence: A Modern Approach*; Wooldridge y Jennings (1995), *Intelligent agents: theory and practice* |
| R2 | Recuperación jerárquica (de fragmento pequeño a grande) / Parent-Document | C | Por buscar |
| R3 | Memoria conversacional por recuperación | C | Por buscar |
| R4 | Recuperación híbrida léxica + densa en dominio legal | C | Por buscar |
| R5 | Reglas deterministas o neuro-simbólicas frente a LLM en cumplimiento normativo | D | Por buscar; Videsjorden et al. (2025), del libro, puede servir de antecedente |
| R6 | LangGraph (cita de herramienta) | C | Documentación oficial |
| R7 | ALIA-MrBERT (reranker) | C | Ficha del modelo en Hugging Face o publicación asociada |

## 4. Figuras

| Figura | Estado | Acción |
|---|---|---|
| Nueva: arquitectura general | No existe | Crear (bloque B) |
| Fig. 1: flujo del agente de consulta | Existe; tiene redundancias y el error «ALA-MBERT» | Simplificar (bloque B/C) |
| Fig. 2: flujo del diagnóstico | Existe; es correcta y le falta el LLM en la redacción de brechas | Ajustar (bloque D) |
| Fig. 3: encuestas | Nelson | — |

Herramienta: **SVG**, dibujado a partir de la arquitectura implementada (código) y de las figuras existentes (D-03).

## 5. Regla de citación IEEE

- **En los borradores Markdown:** citas por clave, por ejemplo `[@lewis2020]`. No se usan números para evitar renumerar mientras se trabaja.
- **Al pasar al Word:** se asigna el número por orden de primera aparición en todo el documento. Se respetan los números existentes de Nelson hasta la integración.
- **Integración final:** una sola renumeración global del texto y de la lista, revisada por ambos.
- **Formato de la entrada:** el de la lista actual (`[n] A. Autor et al., "Título", Revista/Conferencia, vol., pp., año. URL/DOI`).

## 6. Decisiones abiertas del paso 0

| ID | Pregunta | Estado |
|---|---|---|
| D-02 | Extensión máxima de la ponencia | **Cerrada:** de 12 a 13 páginas como máximo. Si el borrador las supera, se dejan comentarios en las secciones que deben reducirse y se acuerda en la reunión con los compañeros. |
| D-03 | Herramienta de las figuras | **Cerrada:** SVG, basado en la arquitectura implementada y en las figuras existentes. |
| D-04 | Presupuesto de palabras (§2) | **Cerrada:** se adopta como guía, no como límite rígido; el exceso se resuelve con comentarios de reducción (D-02). |
| D-05 | Antigüedad de las referencias nuevas | **Cerrada:** se buscan las más recientes posibles al llegar a cada bloque. |
