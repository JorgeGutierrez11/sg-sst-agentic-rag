# Plan de correcciones de la ponencia NormIA

## 1. Distribución general

### Nelson — Contexto, corpus y evaluación con usuarios

**A. Resumen y Abstract**

- [ ] Reducir la cantidad de información técnica.
- [ ] Explicar claramente el problema, el propósito y la solución desarrollada.
- [ ] Evitar cifras y métricas que no aporten a la comprensión del resumen.
- [ ] Dar mayor protagonismo al sistema inteligente NormIA y no a la aplicación web.

**B. Introducción**

- [ ] Presentar el problema del cumplimiento del SG-SST en las MiPymes.
- [ ] Revisar las estadísticas y afirmaciones para que cada dato tenga respaldo.
- [ ] Ajustar el uso del estudio de Osorio-Vasco (2021): conservar el hallazgo sobre desconocimiento normativo y falta de responsables, sin enfatizar las 50 microempresas ni presentar sus resultados como representativos del país.
- [ ] Explicar las soluciones existentes y la necesidad que todavía no está resuelta.
- [ ] Presentar a NormIA como la solución propuesta.
- [ ] Conservar el título actual de la ponencia.
- [ ] Revisar que las siglas se expliquen en su primera aparición.

**C. Construcción del corpus normativo**

- [ ] Explicar por qué se seleccionaron los documentos normativos utilizados.
- [ ] Describir el proceso de conversión de documentos a Markdown.
- [ ] Explicar la extracción de tablas y su incorporación al corpus.
- [ ] Describir la limpieza y normalización de los documentos.
- [ ] Explicar la estrategia de segmentación y por qué se eligió.
- [ ] Justificar el uso de tokens y su relación con los límites de procesamiento de los modelos.
- [ ] Explicar la organización de fragmentos padre e hijo.
- [ ] Describir las herramientas utilizadas para el procesamiento documental y las alternativas consideradas.

**D. Evaluación con usuarios y experto**

- [ ] Describir la evaluación realizada con las diez empresas.
- [ ] Presentar los resultados de percepción de los usuarios.
- [ ] Describir la validación realizada por el experto en SG-SST.
- [ ] Explicar las gráficas y tablas correspondientes.
- [ ] Reducir decimales innecesarios sin alterar los resultados.
- [ ] Evitar generalizar los resultados a todas las MiPymes colombianas.

**E. Cierre del documento**

- [ ] Redactar las conclusiones a partir de los resultados consolidados.
- [ ] Describir las limitaciones del proyecto.
- [ ] Proponer el trabajo futuro.

---

### Jorge — Fundamentos, arquitectura y desarrollo del sistema

**A. Fundamentos conceptuales**

- [ ] Explicar qué se entiende por agente inteligente.
- [ ] Justificar por qué el componente de consulta normativa puede considerarse un agente.
- [ ] Revisar si el módulo de diagnóstico cumple realmente las características de un agente o si es más preciso denominarlo módulo de diagnóstico basado en reglas.
- [ ] Explicar qué es la recuperación aumentada por generación (RAG).
- [ ] Describir los elementos fundamentales de esta arquitectura.
- [ ] Utilizar definiciones adaptadas al funcionamiento real de NormIA, no definiciones genéricas que no correspondan a su implementación.

**B. Arquitectura general**

- [ ] Presentar la arquitectura general del sistema.
- [ ] Explicar la responsabilidad de cada componente.
- [ ] Describir cómo se comunican los componentes.
- [ ] Revisar los diagramas y simplificar los flujos que tengan nodos redundantes.
- [ ] Unificar nodos cuando sus responsabilidades puedan integrarse sin alterar el comportamiento del sistema.
- [ ] Explicar las figuras en el texto y referenciarlas correctamente.

**C. Agente de consulta normativa**

- [ ] Introducir LangGraph y explicar por qué se utilizó.
- [ ] Describir el flujo de consulta normativa.
- [ ] Explicar las técnicas implementadas y su procedencia bibliográfica.
- [ ] Explicar Query Expansion, su propósito y cómo se aplicó.
- [ ] Describir la recuperación híbrida, Reciprocal Rank Fusion y reranking.
- [ ] Explicar Parent-Document Retrieval y su función.
- [ ] Describir los mecanismos de validación de fuentes y contexto conversacional.
- [ ] Justificar las técnicas seleccionadas con los resultados de los experimentos.
- [ ] Describir las herramientas utilizadas y las alternativas consideradas.

**D. Módulo de diagnóstico**

- [ ] Explicar por qué se eligió un enfoque basado principalmente en reglas.
- [ ] Describir cómo se representan y evalúan los requisitos normativos.
- [ ] Explicar cómo se determina la aplicabilidad de los requisitos.
- [ ] Describir el papel del modelo de lenguaje en el diagnóstico.
- [ ] Explicar cómo se generan y presentan los resultados.
- [ ] Justificar por qué este componente tiene un enfoque diferente al agente de consulta normativa.

**E. Integración del sistema**

- [ ] Explicar cómo se integran los componentes desarrollados.
- [ ] Describir la interacción entre el usuario y NormIA.
- [ ] Evitar centrar la explicación en que se trata de un prototipo o una aplicación web.
- [ ] Presentar la aplicación web como el medio mediante el cual se accede al sistema inteligente.

**F. Evaluación técnica**

- [ ] Describir la evaluación automatizada mediante ARES.
- [ ] Presentar los resultados de los conjuntos B1 y B2.
- [ ] Explicar qué significan las métricas y cómo deben interpretarse.
- [ ] Reducir decimales innecesarios.
- [ ] Aclarar que las métricas de ARES son estimaciones de un modelo juez y no una verificación jurídica directa.

---

## 2. Estructura propuesta del documento

La organización debe seguir la lógica del artículo de referencia:

1. **Introducción:** problema, antecedentes, necesidad y solución propuesta.
2. **Fundamentos conceptuales:**
   - 2.1. Agentes inteligentes.
   - 2.2. Recuperación aumentada por generación (RAG).
3. **Desarrollo de NormIA:**
   - 3.1. Construcción del corpus normativo.
   - 3.2. Arquitectura general.
   - 3.3. Agente de consulta normativa.
   - 3.4. Módulo de diagnóstico.
   - 3.5. Integración del sistema.
4. **Resultados y evaluación:**
   - 4.1. Experimentos del agente de consulta.
   - 4.2. Evaluación automatizada con ARES.
   - 4.3. Validación experta.
   - 4.4. Evaluación con empresas.
5. **Conclusiones.**
6. **Limitaciones y trabajo futuro.**

Esta estructura es una propuesta de reorganización. Se debe ajustar a la plantilla que estamos utilizando y al contenido que ya está desarrollado.

---

## 3. Tareas compartidas

- [ ] Mantener el enfoque en el sistema inteligente y no en la aplicación web.
- [ ] Justificar cada decisión de diseño y desarrollo.
- [ ] No mencionar herramientas, formatos, técnicas o flujos sin explicar su función.
- [ ] Revisar que los conceptos técnicos estén respaldados por fuentes.
- [ ] Actualizar las referencias bibliográficas y priorizar fuentes recientes cuando corresponda.
- [ ] Revisar que las cifras presentadas sean necesarias y estén correctamente contextualizadas.
- [ ] Evitar repetir información entre metodología, resultados y conclusiones.
- [ ] Revisar que las figuras y tablas estén citadas y explicadas en el texto.
- [ ] Verificar que las definiciones de agentes correspondan a las características reales de los componentes.
- [ ] Mantener coherencia entre el libro de trabajo de grado y la ponencia.

---

## 4. Forma de trabajo

1. Cada integrante trabaja exclusivamente en sus secciones asignadas.
2. Se conserva una copia del documento original como referencia.
3. Los cambios que afecten secciones del otro integrante se dejan como comentarios, sin modificarlas directamente.
4. Cada integrante entrega sus secciones corregidas con las referencias y justificaciones correspondientes.
5. Se integran los cambios en un único documento maestro.
6. Ambos realizan una revisión final de coherencia, terminología, cifras y formato.

**Criterio de distribución del contenido:** aproximadamente el 80 % de la ponencia debe concentrarse en explicar la arquitectura, las decisiones de diseño y el desarrollo de NormIA. El 20 % restante debe cubrir el contexto, los fundamentos necesarios, la evaluación y las conclusiones.
