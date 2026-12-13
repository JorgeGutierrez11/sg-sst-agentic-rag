# Bloque B — Arquitectura general

**Estado:** borrador v1 validado por Jorge (2026-12-13) con ajustes por la figura; Figura 1 dibujada en `figuras/fig1-arquitectura-general.svg`.
**Convención:** [V] verificado en código; [I] interpretación; [P] pendiente.

## 1. Función del bloque y ubicación

- **Función:** dar al lector el mapa completo del sistema antes del detalle, como la §5 de LOD («Fig. 1 outlines the architecture, which consists of three layers»). Los bloques C y D son el detalle de dos componentes de este mapa; el bloque E, su despliegue físico.
- **Ubicación (v2, opción B):** segunda subsección de la Metodología, entre «Alcance y estrategia de desarrollo» y «Construcción del corpus normativo».
- **Comentario para la reunión:** proponer mover «Diseño de la evaluación automatizada» después de «Integración y despliegue». En LOD la validación va después de la arquitectura, y hoy esa subsección corta la descripción del sistema.
- **Presupuesto:** ~450 palabras (D-04).

## 1b. Representación de figuras

Se aplica la regla de la guía §9. En este bloque, la Figura 1 (arquitectura general) tiene las capas rotuladas con letras A–D, y cada párrafo del texto corresponde a una capa, en el mismo orden.

### Reparto con los otros bloques (antirredundancia, guía §4)

| Tema | Va en B | Va en otro bloque |
|---|---|---|
| Preparación del corpus | Su papel en el sistema, en una frase | El método: corpus (Nelson) |
| Flujo del agente de consulta | Qué entra y qué sale | Los pasos y técnicas: C |
| Reglas del diagnóstico | Qué entra y qué sale | El catálogo, la puntuación y la justificación: D |
| API e interfaz | Su papel (punto único de acceso) | Tecnologías y despliegue (FastAPI, Next.js, Docker, VPS): E |

## 2. Evidencia del código [V]

| Elemento | Evidencia |
|---|---|
| Preparación fuera de línea | `pipeline/offline_corpus` (`build`, `validate`): DOCX → Markdown (Pandoc) → fragmentos padre → fragmentos hijo → tablas → Chroma y BM25 |
| Índice vectorial | ChromaDB, colección `sg_sst_base_rag`, *embeddings* Qwen3-Embedding-0.6B. Indexa fragmentos hijo y documentos de tabla. |
| Índice léxico | BM25 (`bm25s==0.3.11`) sobre las mismas entradas |
| Fragmentos padre | `data/processed/chunks/parents.jsonl`, usados para expandir el contexto |
| Catálogos de requisitos | `agents/diagnostico_cumplimiento/catalog/data/`. La API usa **3 catálogos**: 1–10, 11–50 y 51 o más. Hay un cuarto (1–10 agropecuaria), pero la API nunca lo selecciona: `api/service.py:77` y `:536` fijan `is_agricultural_production_unit=False`. Por decisión de Jorge no se menciona; la ponencia acierta al decir «tres». |
| Tabla de valores del art. 27 | `reporting/data/res0312_art27_scoring_table.json` |
| Estado conversacional | `InMemorySaver` (hilo) e `InMemoryStore` con índice de 1024 dimensiones y *embeddings* Qwen (memoria de largo plazo). Vive **en la memoria del proceso** (`langchain_rag/main.py:222-285`). |
| Sesiones de diagnóstico | Diccionario en memoria del servicio (`api/service.py:116`) |
| LLM | DeepSeek (`deepseek-chat`, temperatura 0), construido por `core/llm.py` y compartido por ambos componentes |
| API única | `agents/api/main.py`: FastAPI con `POST /api/v1/query` y `/api/v1/diagnostics` (crear, consultar, responder, reiniciar requisito, informe, completar), además de `health` y `readiness` |
| Informe | PDF con ReportLab (`reporting/*_pdf.py`) |
| Despliegue | `deploy/compose.yaml`: servicios `backend`, `frontend` y `cloudflared` → bloque E |

**Hallazgo que hay que declarar [V]:** las conversaciones y los diagnósticos en curso no persisten si el servicio se reinicia. Es una limitación del prototipo. Se menciona en una frase en B o en las limitaciones, no se oculta.

## 3. Figura nueva: arquitectura general (SVG)

Cuatro capas horizontales, de abajo arriba, con flechas de datos:
1. **Preparación del conocimiento (fuera de línea):** normas DOCX → conversión y limpieza → fragmentación padre/hijo y tablas → indexación.
2. **Persistencia:** índice vectorial | índice léxico BM25 | fragmentos padre | catálogos de requisitos | tabla de valores del art. 27.
3. **Servicios:** agente de consulta normativa | módulo de diagnóstico | LLM externo (DeepSeek), como caja lateral que usan ambos.
4. **Aplicación:** API REST única → interfaz web; el informe PDF sale del módulo de diagnóstico.

Una nota en la figura indicará que el estado de las conversaciones y de las sesiones está en memoria. No lleva nombres de archivos, solo componentes. **Dibujada:** `figuras/fig1-arquitectura-general.svg` (y `.png` de respaldo), generada con `figuras/fig1_arquitectura.py`, con iconos de línea al estilo de las figuras originales y un color por capa. Comprobación en ambos sentidos: cada capa A–D tiene su párrafo y cada elemento del texto aparece en la figura.

## 4. Borrador v1

> **Arquitectura general**
>
> Sobre este alcance, NormIA se organizó en cuatro capas que separan la preparación del conocimiento normativo, su almacenamiento, los componentes que responden al usuario y el acceso a ellos (Figura 1). Esta separación persigue tres propiedades. La primera es la trazabilidad: cada respuesta del agente de consulta y cada resultado del diagnóstico remiten a una norma y a un artículo. La segunda es la independencia entre procesamiento y uso: el corpus se procesa una sola vez, y durante la operación el sistema solo consulta índices ya construidos. La tercera es un acceso único: ambos componentes se exponen a través de la misma interfaz de programación.
>
> La capa de preparación (Figura 1, A) transforma los documentos normativos en unidades recuperables de dos tamaños. Los fragmentos padre conservan artículos completos, y los fragmentos hijo, más breves, son las unidades sobre las que se busca. Las tablas se extraen como unidades independientes. Este proceso se ejecuta fuera de línea, se valida antes de publicar su resultado y se detalla en «Construcción del corpus normativo». Por separado, los requisitos de los Estándares Mínimos y su tabla de valores se codificaron en catálogos elaborados a partir de la Resolución 0312 de 2019 [2].
>
> La capa de persistencia (Figura 1, B) almacena cinco recursos. Un índice vectorial en ChromaDB [@chroma] guarda la representación semántica de los fragmentos hijo y de las tablas. Un índice léxico BM25 [8] indexa las mismas unidades para recuperar coincidencias exactas de términos jurídicos. Los fragmentos padre se conservan aparte para devolver al modelo el artículo completo. Los catálogos de requisitos y la tabla de valores del artículo 27 contienen las reglas del diagnóstico.
>
> La capa de servicios (Figura 1, C) contiene los dos componentes. El agente de consulta normativa recibe una pregunta en lenguaje natural, recupera evidencia de ambos índices y genera una respuesta citada. El módulo de diagnóstico recibe las respuestas de la empresa a un cuestionario y devuelve el estado de cada requisito, el puntaje y un informe en PDF. Ambos usan el mismo LLM, consumido como servicio externo [@deepseek]: el agente para razonar y redactar, y el módulo solo para interpretar respuestas abiertas y redactar brechas. El estado de las conversaciones y de los diagnósticos en curso se mantiene en la memoria del servicio, por lo que no persiste entre reinicios. Su funcionamiento se detalla en «Agente de consulta normativa» y en «Módulo de diagnóstico de cumplimiento».
>
> La capa de aplicación (Figura 1, D) expone ambos componentes mediante una API REST y una interfaz web. Su construcción y su puesta en servicio se describen en «Integración y despliegue».

**v2 (2026-12-13, opción B):** la sección se ubica entre «Alcance y estrategia de desarrollo» y «Construcción del corpus normativo». Funciona como mapa: cada capa remite a la sección que la detalla. Se quitaron el límite de 350 tokens y Qwen3-Embedding [7], que tienen su casa en el corpus, y la frase final de metacomentario.

**Revisión contra la guía (medida con script):** 429 palabras; frases de hasta 29 palabras. Sin rótulos internos; las remisiones usan títulos reales de la ponencia.

## 5. Referencias nuevas del bloque

| Clave | Propuesta | Estado |
|---|---|---|
| chroma | Chroma, «Chroma: the AI-native open-source embedding database», software, 2026. URL del repositorio, con fecha de acceso | [P] Referencia de software, al estilo de las [36] y [45] de LOD |
| deepseek | DeepSeek API Docs (modelo `deepseek-chat`), con fecha de acceso | [P] Confirmar qué versión de modelo servía `deepseek-chat` en las fechas de las pruebas. No citar un informe técnico de una versión sin confirmarla. |
| [2], [7], [8] | Ya están en la ponencia | — |
