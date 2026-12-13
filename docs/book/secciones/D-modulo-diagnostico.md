# Bloque D — Módulo de diagnóstico de cumplimiento

**Estado:** brief y borrador v1, 2026-12-13. Pendiente de la validación de Jorge.
**Convención:** [V] verificado en código; [I] interpretación; [P] pendiente.
**Base:** la justificación de por qué es un módulo y no un agente está en `D-justificacion-modulo-diagnostico.md` (D-01). Este archivo no la repite; solo la resume en un párrafo.

## 1. Función y reparto

- **Función:** describir cómo funciona el módulo (Metodología) con el patrón de componente de la guía (§2.4), un párrafo por marcador de la Figura 3 (§9) y un párrafo final de decisión de diseño.
- **Ubicación:** sustituye a la subsección «Agente de diagnóstico y cumplimiento» de la Metodología, que pasa a llamarse «Módulo de diagnóstico de cumplimiento».
- **Fuera de este bloque:** la revisión experta de las tablas de aplicabilidad (7 y 21 estándares) está en Resultados, «Integración del sistema», y la integración web va en el bloque E.

## 2. Evidencia [V]

| Paso (Figura 3) | Evidencia | Datos |
|---|---|---|
| ① Perfil y catálogo | `catalog/selector.py:23-90`: rechaza las clases de riesgo distintas de I y elige el catálogo por número de trabajadores | Catálogos en uso: 1–10 (7 requisitos, 40 preguntas), 11–50 (21; 88), más de 50 (60; 125). Medido sobre los JSON. |
| ② Cuestionario | `questionnaire/requirement_answer_processor.py:77-90, 160-200`; tipos `boolean`, `integer`, `text`, `single_choice`, `multiple_choice` (`domain/enums.py`) | Preguntas con `depends_on`: 31/40, 61/88, 65/125 |
| ③ Interpretación | `answer_interpreter.py:79-120`: primero reglas; el LLM solo actúa con `NEEDS_CLARIFICATION`, con esquema estricto; si falla, se pide aclaración | El sí/no del LLM puede activar una rama `depends_on` (se declara) |
| ④ Evaluación | Reglas de decisión por requisito (`rules/assessment/*`) | Cuatro estados: cumple según lo declarado, no cumple según lo declarado, información insuficiente, no aplica (`domain/enums.py`) |
| ⑤ Puntaje e informe | `reporting/art27_scoring_matrix.py:186-197, 360-392`: proyecta los resultados sobre las 60 filas del art. 27 mediante un mapeo por catálogo; información insuficiente = 0 (política conservadora); no aplica = valor completo del ítem. Bandas del art. 28: < 60 crítico; 60–85 moderadamente aceptable; > 85 aceptable (`:155-158`) | Brechas: `normative_gap_enrichment.py` (LLM redactor; si falla, plantilla). PDF: `art27_table_pdf.py` con «Resumen del diagnóstico», «Resumen de evaluación» (puntaje y valoración del art. 28), tabla de valores, «Brechas identificadas» con «Acción orientativa» y página de referencias |

**Resumen ejecutivo (pendiente de la EISI, resuelto en parte) [V]:** el informe sí tiene un resumen con el puntaje, la valoración y las brechas, cada una con su acción orientativa. **No prioriza** las brechas: el prompt de redacción prohíbe expresamente «establecer criticidad, prioridad o severidad» (`normative_gap_enrichment.py:230`). Frente a la EISI («resumen ejecutivo de brechas críticas y acciones prioritarias») es una desviación parcial y se declara en el texto. [I] Es coherente con el carácter declarativo del módulo: priorizar exigiría un juicio que la norma no fija.

**Dato de la ponencia actual verificado:** el tratamiento de «información insuficiente» como cero en la columna «No cumple» es correcto (`art27_scoring_matrix.py:373-385`).

## 3. Figura 3 (dibujada con `figuras/fig3_modulo_diagnostico.py`, 2026-12-13)

Estilo de las Figuras 1 y 2: marcadores ①–⑤, chip «LLM» y datos almacenados en ocre.
- **① Perfil y catálogo:** «Perfil de la empresa» → rombo «¿riesgo I?», con la rama No en discontinua, «fuera de alcance» → «Catálogo según trabajadores» con el subtítulo «1–10 · 11–50 · > 50».
- **② Cuestionario por requisito:** subtítulo «preguntas activadas por `depends_on`».
- **③ Interpretación de la respuesta:** «reglas → LLM solo si es ambigua», con chip LLM.
- **④ Evaluación por reglas:** subtítulo con los cuatro estados.
- **⑤ Puntaje e informe:** «Tabla del art. 27 → valoración del art. 28» y «Brechas redactadas» (chip LLM) → «Informe PDF».
- **Bucle:** de ④ vuelve a ② (siguiente requisito o repetir requisito).
- **Datos en ocre:** catálogos JSON en ①; tabla de valores JSON en ⑤.
- **Corrige el error anotado en la guía §9:** la figura actual no muestra el LLM de las brechas.

## 4. Borrador v1 (Metodología)

> **Módulo de diagnóstico de cumplimiento**
>
> El módulo de diagnóstico es el segundo componente de la capa de servicios (Figura 1, C). Estima el nivel de cumplimiento de los Estándares Mínimos del SG-SST a partir de lo que la empresa declara en un cuestionario guiado. A diferencia del agente de consulta, sus decisiones las toman reglas definidas en catálogos elaborados a partir de la Resolución 0312 de 2019 [2]. La Figura 3 resume su flujo en cinco pasos.
>
> En el perfil y la selección del catálogo (Figura 3, ①), el módulo verifica que la empresa sea de riesgo I y elige el catálogo según su número de trabajadores. Cada catálogo reúne los estándares que la norma exige a ese tamaño de empresa. Son 7 para empresas de 1 a 10 trabajadores, 21 para las de 11 a 50 y 60 para las de más de 50. Cada estándar incluye su criterio oficial, su modo de verificación, su fuente normativa y las preguntas que lo evalúan.
>
> En el cuestionario (Figura 3, ②), el usuario responde los requisitos uno a uno y puede repetir los ya respondidos. Las preguntas admiten respuestas de sí o no, numéricas, de texto y de selección. Muchas dependen de una respuesta anterior: una pregunta se activa o se omite según lo que el usuario contestó en la pregunta de la que depende. Así, cada empresa solo responde las preguntas pertinentes a su situación.
>
> En la interpretación de la respuesta (Figura 3, ③), las respuestas abiertas se procesan primero con reglas. Solo cuando las reglas no logran determinar el sentido de la respuesta, un LLM la clasifica como afirmativa o negativa, con un formato de salida validado. Si el modelo falla, se pide una aclaración al usuario. Esta clasificación puede activar preguntas dependientes, pero las rutas posibles las define el catálogo.
>
> En la evaluación (Figura 3, ④), las reglas de cada requisito asignan uno de cuatro estados: cumple según lo declarado, no cumple según lo declarado, información insuficiente o no aplica. El último estado solo se asigna cuando la regla de aplicabilidad lo justifica. Ninguno de los estados implica verificación documental.
>
> En el puntaje y el informe (Figura 3, ⑤), los estados se proyectan sobre la tabla de valores del artículo 27. Los estándares que no aplican reciben su valor completo, como prevé el artículo 27. La información insuficiente se califica con cero, por criterio conservador. El total se clasifica según el artículo 28: crítico por debajo de 60, moderadamente aceptable entre 60 y 85 y aceptable por encima de 85 [2]. Para cada brecha, un LLM redacta una explicación y una acción orientativa a partir del requisito, el criterio y la fuente que fija el catálogo. Si el modelo falla, se usa una plantilla. El resultado es un informe en PDF con el resumen, la valoración, la tabla de valores, las brechas y las referencias normativas. El informe no prioriza las brechas y advierte que no constituye una auditoría ni una certificación.
>
> El tercer objetivo específico planteaba un agente de diagnóstico que contrastara cada requisito con el corpus mediante RAG. Durante el desarrollo se sustituyó por un módulo determinista, por tres razones. Primero, la Resolución 0312 ya fija los estándares, su ponderación y la valoración del resultado [2]. No queda una decisión abierta para un agente, y el diagnóstico debe ser reproducible. Segundo, el catálogo vincula cada requisito con su fuente exacta, mientras que la recuperación puede no devolver el fragmento requerido [@barnett2024]. Además, la norma recuperada no verifica la situación declarada por la empresa. Tercero, recuperar y validar evidencia en cada pregunta añadiría latencia y costo de cómputo sin aportar información nueva. El objetivo se cumple en su función, que es estimar el nivel de cumplimiento por requisito; el LLM se reserva para interpretar respuestas abiertas y redactar las brechas.

**Medición (script):** 616 palabras; frase máxima de 30; frases > 30: 0. La ponencia actual dedica ~190 palabras a esta subsección.

## 5. Referencias del bloque

| Clave | Estado |
|---|---|
| [2] Resolución 0312 de 2019 | Ya está en la ponencia. Verificar los arts. 27 y 28 (bandas y tratamiento de «no aplica»). |
| barnett2024 | S. Barnett, S. Kurniawan, S. Thudumu, Z. Brannelly and M. Abdelrazek, "Seven failure points when engineering a retrieval augmented generation system," in *Proc. IEEE/ACM 3rd Int. Conf. AI Engineering (CAIN)*, 2024, pp. 194–199, doi: 10.1145/3644815.3644945. [P] Verificar los metadatos y que describa los fallos «missing content» y «missed the top ranked documents». Sustituye a magesh2025 en este bloque (2026-12-13, por petición de Jorge: Magesh mide alucinación en la respuesta, no fallo de recuperación). |
