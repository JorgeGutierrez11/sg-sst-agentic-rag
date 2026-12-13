# Lista de verificación de fuentes (recordatorio para el paso al Word)

**Regla (Jorge, 2026-12-13):** al implementar cada bloque en el Word (paso 4), Claude debe recordarle a Jorge revisar cada fuente de ese bloque y qué verificar en ella. Una fuente se marca [x] solo cuando Jorge la revisó.

**Leyenda:** [V] Claude la verificó en línea (metadatos o resumen); [L] viene del libro sin verificar; [P] falta un dato.

## Bloque A — Fundamentos y trabajos relacionados

| ✔ | Clave | Qué verificar | Estado |
|---|---|---|---|
| [ ] | lewis2020 ([5]) | Que el resumen respalde que los LLM «difícilmente indican la fuente» y que «actualizar su conocimiento exige reentrenarlos» (el resumen habla de *provenance* y de *updating their world knowledge* como problemas abiertos). | [P] |
| [ ] | gao2023 | Si existe versión publicada (revista o congreso) del preprint arXiv:2312.10997. Que describa etapas previas y posteriores a la recuperación (reformulación y reordenamiento). | [L] |
| [ ] | kim2024 | Que el resumen o las conclusiones respalden «RAG supera al ajuste fino en actualización del conocimiento y trazabilidad». DOI 10.1016/j.autcon.2024.105846. | [L] |
| [ ] | wang2024 | Los cuatro módulos (perfil, memoria, planificación, acción) en la sección de arquitectura del survey. DOI 10.1007/s11704-024-40231-1. | [L] |
| [ ] | singh2025 | Que la taxonomía describa la autonomía como un continuo, desde flujos con decisiones puntuales hasta sistemas que planifican. Usar la última versión de arXiv (v4, 2026-04-01). | [V] |
| [ ] | tran2024 ([4]) | Que el trabajo se limite a la extracción, sin consulta ni diagnóstico. | [L] |
| [ ] | videsjorden2025 | Autores, volumen LNCS y páginas en Springer (DOI 10.1007/978-3-032-08887-1_14). Que mencione los retos de confianza, interpretación del contexto y validez de las salidas. Ojo: el libro dice GDPR y el artículo trata del AI Act. | [V] metadatos; [P] volumen y páginas |
| [ ] | magesh2025 | La cifra «>17 %» y que se refiera a herramientas comerciales (LexisNexis, Thomson Reuters). | [V] |
| [ ] | pabon2025 | Año 2025 y 4 autores (el libro dice 2026 y 6). Que la frase sobre capacitación, monitoreo y análisis predictivo esté en el texto. | [V] |
| [ ] | [13], [14] | Que las Resoluciones 1843 y 3461 de 2025 regulen las evaluaciones médicas ocupacionales y el comité de convivencia laboral. | Ya están en la ponencia |

## Bloque D — Justificación del módulo de diagnóstico

| ✔ | Clave | Qué verificar | Estado |
|---|---|---|---|
| [ ] | anthropic2024agents | Las citas textuales sobre *workflows* y *agents* y la del principio de mínima complejidad. Es literatura gris: confirmar que el evento la acepta. | [V] |
| [ ] | sapkota2025 | Volumen y páginas en *Information Fusion* (doi 10.1016/j.inffus.2025.103599). | [V] metadatos |
| [ ] | kapoor2025 | Que respalde «agentes complejos no superan a líneas base simples cuando se controla el costo». | [V] publicación |
| [ ] | res0312 ([2]) | Arts. 27 (tabla de valores) y 28 (planes de mejora según puntaje). | Ya está en la ponencia |
| [ ] | russell2021, wooldridge1995 | Solo si se usan en el texto final: página de la definición y DOI. | Opcionales |

## Bloque B — Arquitectura general

| ✔ | Clave | Qué verificar | Estado |
|---|---|---|---|
| [ ] | chroma | Nombre oficial, URL del repositorio y versión usada (`chromadb==1.5.9`, en `requirements.txt`), con fecha de acceso. | [P] |
| [ ] | deepseek | Qué modelo servía `deepseek-chat` en las fechas de las pruebas (documentación o *changelog* de la API) y fecha de acceso. | [P] |
| [ ] | [7] Qwen3-Embedding | Que el enlace actual de la ponencia (`https://arXiv.2506.05176`) está mal formado; debe ser `https://arxiv.org/abs/2506.05176`. | Ya está en la ponencia |
| [ ] | [8] BM25 | Nada nuevo. | Ya está en la ponencia |

## Bloque C — Agente de consulta normativa

| ✔ | Clave | Qué verificar | Estado |
|---|---|---|---|
| [ ] | langgraph | URL oficial de la documentación, versión usada (`langgraph==1.0.4`) y fecha de acceso. | [P] |
| [ ] | zhang2025memory | Volumen, número y lista final de autores en ACM DL (doi 10.1145/3748302). Que el survey describa la memoria por recuperación. | [V] arXiv |
| [ ] | rackauckas2024 | Que describa la generación de varias consultas fusionadas con RRF (multiconsulta). IJNLC 13(1), 2024. | [V] |
| [ ] | ma2023 | Páginas 5303–5315 y que trate de la reescritura de la consulta. | [L] |
| [ ] | alia2026 | URL de la tarjeta del modelo `SINAI/ALIA-MrBERT-es-legal-administrative-reranker` y artículo base de MrBERT (arXiv 2602.21379): autores y título exactos. | [P] |
| [ ] | gao2023 | Que el survey describa la recuperación de fragmento pequeño a fragmento padre (*small-to-big*). | [P] |
| [ ] | yan2024 (CRAG) | Si existe versión publicada; que el evaluador de recuperación clasifique la relevancia de los documentos. | [L] |
| [ ] | madaan2023 | NeurIPS 36 (2023). | [L] |
| [ ] | joren2025 | ICLR 2025; que proponga evaluar la suficiencia del contexto. | [L] |
| [ ] | [10] Jagerman | Si hay versión publicada del preprint (arXiv:2305.03653). | Ya está en la ponencia |
| [ ] | [11] Nogueira | Nada nuevo; es la referencia clásica del reordenamiento con BERT. | Ya está en la ponencia |

## Bloque D — añadido 2026-12-13

| ✔ | Clave | Qué verificar | Estado |
|---|---|---|---|
| [ ] | barnett2024 | CAIN 2024, págs. 194–199, doi 10.1145/3644815.3644945. Que describa como fallos de RAG el contenido ausente y el documento correcto fuera de los primeros resultados. Sustituye a magesh2025 en el bloque D. | [P] |
