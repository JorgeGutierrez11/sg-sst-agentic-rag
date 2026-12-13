# Guía de redacción de la ponencia (regla fija)

**Estado:** vigente desde el 2026-12-13. Todo borrador de los bloques A–E se revisa contra esta guía antes de pasar al Word.
**Base:** análisis de la ponencia de referencia LOD-RoadTran18 (`LOD_17julio_final.pdf`, *Frontiers of Computer Science*, 2025), contrastada con la versión vigente de NormIA.

## 1. Qué es la referencia y qué se toma de ella

| Rasgo | LOD-RoadTran18 | Qué hacemos nosotros |
|---|---|---|
| Tipo | Artículo de investigación, revista indexada, inglés | Informe corto de investigación UIS, español |
| Extensión | 12 páginas, ~6 300 palabras de cuerpo, 52 referencias, 5 figuras | 12–13 páginas, ~4 200 palabras (D-02, D-04) |
| Estructura | Secciones temáticas propias (contexto, fundamentos, componente, arquitectura, resultados) | Se mantiene la plantilla actual (Introducción, Metodología, Resultados, Conclusiones). Dentro de ella se aplica la **lógica** de LOD. |
| Se toma | La lógica argumental, el patrón de cada tipo de sección y la disciplina de citas | — |
| No se toma | Los adjetivos promocionales y las afirmaciones sin datos (§6) | — |

### Distribución del cuerpo en LOD [V, conteo de palabras]

| Sección | Palabras | % | Función |
|---|---:|---:|---|
| 1 Introducción | 656 | 10 | Contexto → problema → proyecto → aporte → mapa del artículo |
| 2 Contexto del dominio y marco regulatorio | 885 | 14 | Por qué el problema existe y qué exige la norma |
| 3 Fundamentos | 413 | 7 | Definiciones citadas, trabajos relacionados y vacío |
| 4 Componente central (ontología) | ~1 100 | 18 | Principios de diseño, mecanismos y validación |
| 5 Arquitectura | 1 668 | 26 | Vista general (figura), una subsección por capa |
| 6 Resultados y discusión | 1 350 | 21 | Criterios → validación → medición → interpretación → límites |
| 7 Conclusiones | 198 | 3 | Aporte, resultado validado y trabajo futuro |

**Lectura:** el 44 % del cuerpo describe lo construido (4 + 5). Los fundamentos ocupan solo el 7 % y existen para sostener las decisiones de diseño, no como un tutorial. Es la proporción que buscamos en los bloques A–E.

## 2. Patrón de cada tipo de sección (cómo argumenta LOD)

### 2.1 Introducción (embudo)
1. Importancia del dominio, con cita.
2. Dificultad concreta: por qué es difícil, con datos o citas.
3. Respuesta existente (el proyecto o marco).
4. Qué hace distinto el sistema: «Unlike conventional systems…», en una o dos frases.
5. Declaración del aporte: «This paper presents…», en una frase.
6. Mapa de secciones, una línea por sección.

### 2.2 Fundamentos (bloque A)
- **Definición** de cada concepto en una frase con cita. Si es canónica, se cita textual (LOD cita a Gruber: «formal, explicit specification of a shared conceptualization»).
- **Trabajos relacionados**, una frase por trabajo: «X [n] hace Y».
- **Vacío**, en una frase con cita: «However, … there is a notable research gap [27]».
- **Puente** hacia la siguiente sección: «In our project, … This ontology is presented in the next section».
- Nada de historia del concepto ni explicaciones generales que el lector del área ya conoce.

### 2.3 Arquitectura (bloque B)
- La primera frase enlaza con lo anterior: «Building on this foundation, we designed…».
- Lista corta de lo que la arquitectura garantiza (3 o 4 propiedades verificables).
- Se presenta la figura y se enumeran sus capas: «Fig. 1 outlines the architecture, which consists of three layers».
- Una subsección por capa. Cada componente se describe con un mismo molde: **nombre: qué es [cita] + qué papel cumple en este sistema + qué guarda o produce**.
- Los procesos se narran por pasos («Step 1…», «Step 2…») que corresponden a una figura.
- Cada capa cierra con su aporte y, si existe, un enfoque comparable en otro dominio con cita. No cierra con un resumen.

### 2.4 Componente (bloques C y D)
- Principios de diseño numerados, cada uno con una frase de qué es y una de cómo se materializa.
- Mecanismos de interacción con el resto del sistema.
- Validación propia del componente: qué pruebas, sobre qué datos y con qué resultado.

### 2.5 Resultados y discusión
- Se parte de los **criterios** de diseño declarados y se valida contra ellos.
- **Montaje** de la medición: herramienta, parámetros y tamaño. Ejemplo de LOD: JMeter, de 5 a 200 usuarios, 20 iteraciones, rampa de 5 s.
- **Resultado** con cifras, referido a una figura o tabla.
- **Interpretación**: qué significa la cifra (en LOD, un umbral de saturación traducido a usuarios por día).
- **Límite** y lo que se hace al respecto, con la literatura que lo respalda.

### 2.6 Conclusiones
Retoman el problema, el aporte y el resultado validado, en este orden, y cierran con el trabajo futuro. No traen datos nuevos ni repiten cifras de tablas.

## 3. Reglas de párrafo y de frase [V, métricas de LOD]

- **Longitud de frase:** media de 23,5 palabras y mediana de 22. Regla: entre 15 y 30 palabras; si una frase pasa de 35, se divide.
- **Párrafo:** de 3 a 6 frases y una sola idea. La primera frase dice la idea; las siguientes dan el mecanismo y el efecto.
- **Densidad de citas:** 57 citas en ~6 300 palabras, una cada ~110. Regla: toda afirmación sobre el campo, una técnica o una norma lleva cita. Las decisiones propias no llevan cita, pero sí su justificación (dato del experimento, restricción o norma).
- **Molde de mención técnica:** cada tecnología se nombra con qué es [cita] y por qué está aquí. Una lista de herramientas sin su papel no se acepta.
- **Voz:** LOD usa casi siempre el sistema o la voz pasiva como sujeto («we» aparece 2 veces y «our» 6 en todo el cuerpo). En español: impersonal con «se» o el sistema como sujeto («NormIA recupera…», «se compararon…»). La primera persona del plural solo para declarar el aporte.
- **Figuras y tablas:** se anuncian en el texto antes de aparecer («como muestra la Figura 2»). El texto interpreta; no repite lo que la figura ya dice.
- **Cifras:** siempre con su montaje (conjunto, n, herramienta) y su interpretación. Ninguna cifra queda suelta.
- **Conectores:** de causa o de contraste («Sobre esta base», «Sin embargo», «Por ello»), no de relleno.

### 3.1 Lector externo (regla de Jorge, 2026-12-13)

El texto se escribe para un lector que no conoce el proyecto. LOD hace lo mismo: define RDF, LOD y ontología antes de usarlos y explica la DGT y el NAP antes de presentar su sistema.
- **Siglas:** cada sigla se desarrolla en su primera aparición en el cuerpo (LLM, RAG, SST, ARES).
- **Normas:** cada norma se nombra junto con lo que regula la primera vez («la Resolución 1843 de 2025, sobre evaluaciones médicas ocupacionales»).
- **Sin rótulos internos:** no se usan «bloque C», «sección D», «Agente 1», «D-01» ni nombres de archivos o funciones. Se remite a títulos reales de la ponencia o a figuras.
- **Cada componente se explica por su papel:** qué entra, qué hace y qué sale, antes de cualquier nombre técnico.
- **Ninguna afirmación depende de conocer el código, el libro o las reuniones del equipo.**

## 4. Reglas contra la redundancia

Cada dato tiene **una sola casa**. Las demás secciones lo resumen o remiten a ella; no lo vuelven a contar.

| Sección | Qué le corresponde | Qué no le corresponde |
|---|---|---|
| Resumen | Problema, qué se hizo, resultado principal con cifra y conclusión | El detalle del método |
| Introducción | Problema, vacío y aporte | Cómo se hizo |
| Metodología | Cómo se construyó y cómo se evaluó (montaje) | Cifras de resultado |
| Resultados | Cifras e interpretación | Volver a describir el montaje |
| Conclusiones | Qué significa y qué falta | Cifras de tabla |

**Redundancias detectadas en la versión vigente [V, conteos sobre el texto]:**
- «doce» documentos aparece 5 veces: dos en el resumen, en el corpus, en los resultados y en las conclusiones.
- Los conjuntos B1 y B2 se definen dos veces (Diseño de la evaluación y Evaluación del sistema).
- La evaluación con ARES se describe tres veces (Diseño de la evaluación, tercera actividad, Resultados).
- Las tres actividades de evaluación se anuncian en la Introducción, en la Metodología y otra vez al abrir los Resultados.
- Hay frases sin información: «Dentro de cada dimensión, estos resultados orientaron la elección de las técnicas incorporadas en el flujo del agente».

**Prueba de borrado:** si se elimina la frase y no se pierde ningún dato, cita ni razonamiento, la frase sobra.

## 5. Reglas contra la «voz de IA»

Lo que delata un texto generado, y está prohibido:
- **Muletillas de relleno:** «cabe destacar», «es importante señalar», «en este sentido», «en el contexto actual», «juega un papel fundamental», «en conclusión» dentro de un párrafo.
- **Adjetivos de valor sin dato:** «robusto», «innovador», «integral», «eficiente», «avanzado», «sólido», «de vanguardia», «fluido». Un adjetivo evaluativo solo se admite si en la misma frase o la siguiente hay una cifra que lo respalda.
- **Tríadas de ritmo:** enumerar tres cualidades por sonoridad («escalable, mantenible y adaptable») cuando no se mide ninguna.
- **Frase de cierre que resume el párrafo:** «Esto evidencia…», «De esta manera, se garantiza…». Si el párrafo ya lo mostró, sobra.
- **Metacomentario:** «A continuación se describe…», «Como se mencionó anteriormente…».
- **Atenuación doble:** «podría potencialmente», «permitiría en cierta medida».
- **Repetición de verbos comodín:** «permite» o «permitió» más de una vez por párrafo. Hoy aparecen 7 veces en el texto.
- **Formato de chat:** negrillas dentro de la prosa, guiones largos para incisos, etiquetas con dos puntos en el cuerpo, preguntas retóricas.
- **Promesas o garantías:** «garantiza», «asegura», salvo que el código o la norma lo impongan y se cite.

## 6. Lo que NO se copia de LOD

LOD tiene vicios que no conviene heredar:
- **Adjetivos promocionales:** «seamless» aparece 12 veces y «critical» 9.
- **Afirmaciones sin cifra:** «demonstrated high query performance» en §6.1, antes de dar los datos de §6.2.
- **La misma ventaja repetida:** el beneficio de la interoperabilidad se repite en §2, §3, §5, §6.5 y §7.

La regla de la §5 se aplica también a lo que se imite de la referencia.

## 7. Terminología fija (glosario)

| Término | Uso obligatorio | Evitar |
|---|---|---|
| Agente de consulta normativa | Componente RAG basado en LLM | «Agente 1», «agente conversacional» |
| Módulo de diagnóstico | Componente determinista asistido por LLM (D-01) | «Agente 2», «agente de diagnóstico» |
| Fragmento padre / fragmento hijo | Unidades del corpus | «chunk», «fragmento de texto (padre)» |
| Generación aumentada por recuperación (RAG) | Sigla tras la primera aparición | «recuperación aumentada por generación» (error actual en las conclusiones y en las *keywords*) |
| Nombres de técnicas | En español con el término inglés entre paréntesis la primera vez, por ejemplo «expansión de consultas (*query expansion*)»; después, siempre el mismo término | Alternar el español y el inglés |
| Normas | «Resolución 0312 de 2019» la primera vez; después «Res. 0312» | Variantes |

## 8. Lista de control por bloque (antes de pasar al Word)

1. ¿Cada párrafo tiene una sola idea, anunciada en su primera frase?
2. ¿Hay alguna frase que no pase la prueba de borrado (§4)?
3. ¿Toda afirmación sobre el campo, una técnica o una norma tiene cita? ¿Toda decisión propia tiene justificación?
4. ¿Algún dato ya aparece en otra sección? Si es así, se deja en su casa.
5. ¿Queda alguna expresión de la §5?
6. ¿Las frases están entre 15 y 30 palabras?
7. ¿Las figuras y tablas se anuncian e interpretan?
8. ¿Los términos coinciden con el glosario (§7)?
8b. ¿Un lector que no conoce el proyecto entiende cada frase sin consultar nada más (§3.1)?
9. ¿El bloque cabe en su presupuesto de palabras? Si no, se deja un comentario de reducción (D-02).

## 9. Figuras y su relación con el texto (decidido el 2026-12-13)

**Principio (tomado de LOD §5.2):** la figura y el texto se corresponden paso a paso. LOD rotula «Step 1/2/3» en la Fig. 2 y el texto tiene un párrafo por paso con el mismo rótulo. Aquí cada figura lleva **marcadores numerados** y cada párrafo dice qué marcadores explica.

### Plan de figuras

| Figura | Bloque | Contenido | Marcadores |
|---|---|---|---|
| 1. Arquitectura general | B | 4 capas y sus componentes | Capas A–D |
| 2. Flujo del agente de consulta normativa | C | Rediseño de la Fig. 1 actual, a partir de los nodos reales de `graph.py` | Etapas ①–⑥ (ver abajo) |
| 3. Flujo del módulo de diagnóstico | D | Ajuste de la Fig. 2 actual: el LLM aparece como apoyo auxiliar | Pasos ①–⑤ |
| 4. Evaluación con empresas | Nelson | Sin cambios; se renumera | — |
| Despliegue (opcional) | E | Solo si cabe en las 13 páginas | Se decide en el bloque E |

**Etapas propuestas para la Figura 2** (agrupan los nodos del grafo; un párrafo del bloque C por etapa):
- ① **Contexto:** perfil de la empresa y memoria de la conversación (`business_profile`, `retrieval_long_term_memory`).
- ② **Comprensión de la consulta:** expansión de la consulta (`expand_query`).
- ③ **Recuperación:** recuperación híbrida vectorial y BM25 con fusión RRF, y reordenamiento (`retrieve`, `normalize`, `rerank`).
- ④ **Contexto ampliado:** fragmentos padre y tablas vinculadas (`expand_parent_documents`, `complement_linked_tables`).
- ⑤ **Validación de la evidencia:** juicio de relevancia y bifurcación entre generar la respuesta o devolver un aviso de insuficiencia (`retrieval_relevance_grading`, `evidence_route`).
- ⑥ **Respuesta y memoria:** generación de la respuesta citada y actualización de la memoria (`generate_answer` / `fallback_answer`, `save_conversation_turn`, `store_long_term_memory`).

### Fusión de nodos (observación del director, 2026-12-13)

Las figuras actuales son demasiado grandes. La Fig. 1 tiene unas 18 cajas y la Fig. 2 unas 13. Los nodos muy relacionados se fusionan en uno solo según tres criterios, y se fusionan solo si se cumplen todos:
1. Ocurren siempre juntos y en secuencia, sin una bifurcación entre ellos.
2. Sirven al mismo propósito, de modo que se pueden nombrar con un solo verbo o sustantivo.
3. El texto los explica en un mismo párrafo.

**Límites:**
- **No se fusiona a través de una decisión.** La bifurcación «¿hay evidencia suficiente?» queda visible siempre: es la decisión del LLM que justifica llamar «agente» a la consulta.
- **Los pasos internos sin significado para el lector desaparecen:** normalización, registro de trazas, formateo.
- **El nombre de la técnica queda dentro de la caja fusionada**, como subtítulo (por ejemplo «Recuperación: híbrida + RRF + reordenamiento»). Así el bloque C conserva su anclaje en la figura.

**Resultado esperado:**
- **Figura 2:** de ~18 cajas a 6 etapas más la bifurcación.
- **Figura 3 (diagnóstico):** de ~13 cajas a 5 pasos:
  - ① perfil y alcance;
  - ② selección de requisitos aplicables;
  - ③ cuestionario e interpretación, con el LLM en línea discontinua;
  - ④ estado y puntaje según los arts. 27–28;
  - ⑤ informe con las brechas, donde el LLM, en línea discontinua, solo redacta.

**Errores de las figuras actuales que se corrigen al rediseñarlas:**
- La Fig. 1 dice «ALA-MBERT»; lo correcto es ALIA-MrBERT.
- La Fig. 1 muestra «Normalización de documentos» como un paso visible.
- A la Fig. 2 le falta el LLM en la redacción de las brechas.

### Reglas visuales comunes a todas las figuras
- **El mismo vocabulario visual:**
  - un color por tipo de elemento (componente propio, almacenamiento, servicio externo LLM, usuario);
  - el LLM siempre con la misma forma y color;
  - línea continua para el flujo principal y discontinua para las alternativas o los casos de respaldo.
- **Rótulos en español, iguales al glosario (§7).** Sin nombres de archivos, funciones ni nodos del código.
- **Marcadores numerados en círculos**, en el mismo orden en que el texto los explica.
- **Leyenda:** «Figura n. Descripción. Fuente: elaboración propia.»
- **Formato:** SVG, que Word inserta de forma nativa (la ponencia actual ya usa SVG en `media/`). Se exporta además a PNG como respaldo.

### Correspondencia texto-figura
- El párrafo se abre con su marcador: «En la etapa de recuperación (Figura 2, ③), …».
- **Comprobación en ambos sentidos** antes de pasar al Word:
  - cada marcador de la figura tiene su párrafo;
  - cada paso descrito en el texto está en la figura.
- **Orden de trabajo:** primero se valida el texto y después se dibuja la figura a partir del texto y del código. Así se evita rehacer la figura.
