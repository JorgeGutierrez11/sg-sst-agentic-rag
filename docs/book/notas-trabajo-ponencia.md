# Notas de trabajo — ponencia NormIA (bloque Jorge)

Registro vivo de decisiones, hechos verificados y pendientes. Las entradas más recientes van al final de cada sección.

## Documentos de trabajo

| Rol | Ruta | Nota |
|---|---|---|
| Ponencia vigente (fuente) | `docs/book/NormIA consulta normativa y diagnóstico del SG SST para MiPymes colombianas.docx` | Descargada de OneDrive el 2026-12-13. **No se edita.** |
| Copia histórica | `docs/book/1. ENTREGABLES TG/NormIA…docx` | Versión del 4 de noviembre; su texto es idéntico al de la vigente. |
| Diagnóstico | `docs/book/auditoria/diagnostico-ponencia-normia.md` | Hallazgos H-01 a H-21. |
| Responsabilidades | `docs/book/writing-block.md` | Sección «Jorge»: bloques A–F. |
| Referencia de estilo | `docs/book/LOD_17julio_final.pdf` | Se toma su lógica, no su extensión. |
| Propuesta aprobada | `../../EISI_2026-04-09_14-25-36_pg1409.pdf` | Compromisos metodológicos. |

## Decisiones acordadas

- **2026-12-13 — Acceso a OneDrive:** no es posible desde este entorno (403/401, requiere sesión). Se trabaja sobre el `.docx` descargado (opción 2).
- **2026-12-13 — Citación:** numérica tipo **IEEE** (`[n]` y lista numerada). No se usa APA. *(La configuración APA de Word no tiene fuentes y se ignora.)*
- **2026-12-13 — Estructura:** se mantiene la estructura actual de la ponencia.
- **2026-12-13 — Edición:**
  - los cambios se entregan como **control de cambios de Word**;
  - se trabaja sobre una copia nueva (`…-jorge-vN.docx`), nunca sobre el original;
  - la prueba de ida y vuelta (abrir y guardar sin cambios) no altera estilos, tablas, imágenes, encabezados ni pies.

- **2026-12-13 — Alcance de Jorge:**
  - se trabajan los bloques **A–E**;
  - el bloque **F (evaluación técnica ARES) no lo hace Jorge**: es tema de Nelson y queda pendiente hasta que A–E estén listos.
- **2026-12-13 — Criterios rectores:**
  - **base estructural:** la ponencia de referencia en inglés, LOD-RoadTran18 (`LOD_17julio_final.pdf`);
  - **frase clave:** «La evaluación de la tesis ahora se enfoca mucho en el documento y la argumentación, dado que la IA hace mucha programación».

- **2026-12-13 — Evidencia del bloque C:** la selección de técnicas se justifica con las Tablas 7–10 del libro.
  - [V] Coinciden exactamente con `Tecnicas Elegidas.md` de Nelson (commit `b57c354`), así que son trazables.
  - Advertencias que deben acompañarlas: no se reportan intervalos de confianza; las corridas usaron el corpus de 8 normas; la fidelidad está en su techo (1,0 en casi todas).
  - **No** se usan la Tabla 6 (calibración) ni la Tabla 17 (antes/después) del libro: siguen en el punto 2, abierto.
- **2026-12-13 — Terminología (D-01, parcial):**
  - el componente de **consulta normativa se mantiene como «agente»**; las definiciones del bloque A deben construirse para sostenerlo con rigor;
  - la denominación del diagnóstico está **por definir**, y es lo siguiente a decidir.

## Metodología de trabajo (propuesta 2026-12-13, pendiente de aprobación)

**Unidad de trabajo:** un bloque (A–E). Cada bloque recorre 5 pasos y no avanza al siguiente sin la revisión de Jorge.

1. **Ficha de sección** (`secciones/<bloque>.md`), con:
   - el encargo de `writing-block.md`;
   - el texto actual citado;
   - los hallazgos H-xx que lo afectan;
   - la **tesis de la sección** (qué debe quedar defendido);
   - la estructura según el patrón LOD (concepto → decisión → criterios → evidencia);
   - la evidencia disponible, marcada [V];
   - los huecos `[PENDIENTE-Dxx]`;
   - la extensión objetivo y las figuras o tablas.
2. **Resolver huecos:** una pregunta a la vez y cada decisión al registro `D-xx` (pregunta, opciones, decisión, fecha).
   - Referencias solo verificadas (DOI o URL comprobada); nunca inventadas.
3. **Borrador en `.md`**, con la prueba de la frase clave:
   - ¿dice por qué?
   - ¿qué problema resuelve?
   - ¿con qué fundamento?
   - ¿cómo aporta al objetivo?
   - ¿resiste las preguntas del evaluador (§7 de la auditoría)?
4. **Paso al `.docx`:**
   - directamente sobre `NormIA consulta normativa y diagnóstico del SG SST para MiPymes colombianas.docx` (decisión de Jorge, 2026-12-13: el original está en OneDrive y git conserva cada versión), con control de cambios a nombre de «Jorge Gutiérrez»;
   - en estilos de la plantilla y citas IEEE;
   - las secciones de Nelson solo con comentarios.
5. **Verificación:**
   - coherencia con otros bloques y con el libro;
   - cifras con fuente;
   - referencias citadas y listadas;
   - figuras referenciadas en el texto;
   - extensión.

   Al terminar se cierra el bloque en el registro.

**Orden:** 0 (preparación) → A → B → C → D → E. A va primero porque fija el vocabulario que usan los demás.

**Paso 0 (preparación):**
- límite de páginas o palabras de la plantilla;
- presupuesto de palabras por bloque (regla del 80/20);
- inventario de referencias existentes y faltantes;
- herramienta y responsable de las figuras;
- regla de numeración IEEE al integrar con Nelson.

**Ajustes de Jorge (2026-12-13):**
- **Versionado en git:** el trabajo se versiona en la rama `docs/ponencia-jorge`, creada desde `dev`.
  - Cada paso relevante (ficha, borrador, entrega) es un commit.
  - El push requiere la autorización explícita de Jorge.
- **Referencias, en este orden:**
  1. primero, las ya usadas en el libro;
  2. si no sirven para lo requerido, búsqueda profunda en internet de fuentes verificables (DOI o URL comprobada);
  3. o bien, frases clave para que Jorge las busque.

  Nunca se inventa una referencia.

**Representación en el documento:**
- todo cambio va como control de cambios;
- todo pendiente, como comentario de Word `[PENDIENTE-Dxx]` (nunca como texto suelto dentro del cuerpo);
- las referencias nuevas se numeran por orden de aparición y se renumeran una sola vez, al integrar.

## Hechos verificados clave (detalle en la auditoría)

- Las cifras ARES de la ponencia no son trazables a los archivos de resultados.
  - Calibración registrada: 0,62 / 0,62 / 0,20. El libro dice 0,94 / 0,95 / 0,96.
  - Los archivos `b*_antes` contienen los valores que la ponencia presenta como «Después».
  - La fidelidad estimada es mayor que 1 y se reporta como 100 %.
  - Evidencia: commit `b57c354`.
- El corpus evaluado tenía 8 normas (99 fragmentos padre / 313 hijos). La ponencia reporta 161 / 541. El corpus actual tiene 231 / 572.
- El componente de consulta es un flujo lineal en LangGraph con una sola bifurcación (comprueba si quedan documentos).
- El diagnóstico es un motor de reglas; el LLM solo interpreta respuestas abiertas como sí/no y redacta las brechas. No usa RAG.

## Regla de fuentes al pasar al Word

En el paso 4 de cada bloque, Claude debe recordarle a Jorge revisar cada fuente y qué verificar en ella, según `secciones/verificacion-fuentes.md`.

## Regla fija de redacción

`secciones/00-guia-redaccion.md`: todo borrador se revisa contra su lista de control (§8) antes de pasar al Word.

## Decisiones del paso 0 (cerradas el 2026-12-13)

Detalle en `secciones/00-preparacion.md` §6.
- D-02: de 12 a 13 páginas como máximo; si se superan, comentarios de reducción en las secciones y consenso en la reunión.
- D-03: figuras en SVG, basadas en la arquitectura implementada y en las figuras existentes.
- D-04: el presupuesto de palabras es una guía.
- D-05: las referencias nuevas, lo más recientes posible.

## Comentarios para la reunión con Nelson

1. **Pregunta de investigación:** no aparece en la ponencia. Propuesta: plantearla en la Introducción, en la frase del aporte, y responderla en las Conclusiones con dos o tres cifras clave. Depende de que se cierren las cifras ARES (punto 2).
2. **Introducción:** con la nueva sección de fundamentos, el párrafo que cita a Tran [4] y Lewis [5] queda repetido.
3. **Orden de la Metodología:** mover «Diseño de la evaluación automatizada» después de «Integración y despliegue» (patrón LOD: la validación va después de la arquitectura). **Revisado 2026-12-13:** el agente de consulta remite a esa sección (conjunto de pruebas y ARES). Si se mueve, la remisión queda hacia adelante; hay que decidirlo junto con el punto 5.
4. **Libro:** faltan Videsjorden et al. en la lista de referencias y la fecha y los autores de Pabón Trujillo et al. están mal (ver `secciones/A-fundamentos.md` §4).
5. **ARES sin explicar para un lector externo:** ver la sección «explicación de ARES» más abajo.
6. **Intervalos de confianza:** existen en las salidas de ARES pero no se reportan; se solapan entre técnicas. Ver la sección «intervalos de confianza».
7. **Corpus y procedencia de las cifras ARES (prioritario):** las corridas subidas usan 8 normas y `b57c354` editó los resultados sin una nueva corrida. Ver la sección «procedencia de las cifras», preguntas a–d. Bloquea la Tabla 2 de la ponencia, la Tabla 4 y la respuesta a la pregunta de investigación.

## Puntos por aclarar, uno a uno

1. [x] Acceso al documento vigente.
2. [ ] Trazabilidad de las cifras ARES (H-01). **ABIERTO, se trabajará más adelante.**
   - Los datos de calibración y ARES los tiene Nelson (equipo `/home/pavlov`).
   - [V] Las cifras de la ponencia contradicen los propios commits de Nelson en `origin/ARES` (`4e33eaa`, `d052744`, `2ce6d27`, `b57c354`).
   - Hay que aclarar de qué archivo sale cada cifra de la Tabla 4 (ponencia) y de la Tabla 6 (libro), y si existen corridas no subidas.
   - Mientras tanto, la sección F queda en pausa y no se redactan cifras de ARES. Se avanza en A–E.
3. [ ] Versión del corpus y del sistema usada con las empresas y con el experto (H-02). **Casi cerrado.**
   - Jorge confirma (13-dic) que todas las pruebas con empresas y con el experto usaron la versión desplegada en el VPS, con el corpus actualizado.
   - [V] En producción hubo dos corpus de 12 normas: `8c67da3` (24-oct 22:38; 161/541, con el error de negrita-cursiva) y `4c579b2` (25-oct 20:25; 231/572, actual).
   - Falta la fecha de las sesiones para saber cuál de los dos corpus se usó; de eso dependen las cifras de la Tabla 1. La certificación de las empresas no tiene fecha.
   - Las corridas ARES (19-oct) usaron el corpus de 8 normas. Se suma al punto 2, que sigue abierto.
4. [x] Terminología (H-03): **cerrado el 2026-12-13.** Se usa «agente de consulta normativa» + «módulo de diagnóstico». Justificación en `secciones/D-justificacion-modulo-diagnostico.md`. Motivos del descarte del RAG registrados (§4.7: latencia, redundancia, salidas predefinidas).
5. [ ] ¿Las etapas experimentales fueron acumulativas o aisladas? (H-04)
6. [ ] ¿Quién construyó y anotó el Conjunto A? (H-05)
7. [ ] Razones de cada desviación frente a la EISI (H-06).

## Registro

- **2026-12-12:** diagnóstico completo entregado en `auditoria/`.
- **2026-12-13:** se resolvió el acceso (punto 1) y se acordaron la citación IEEE y el control de cambios.
- **2026-12-13:** el punto 2 (datos y resultados ARES) queda abierto para más adelante; no se da por válido. Se continúa con el punto 3.
- **2026-12-13:** paso 0 cerrado (D-02 a D-05). Siguiente: bloque A (fundamentos).
- **2026-12-13:** D-01 cerrada: «módulo de diagnóstico». Se redactó el brief de justificación con evidencia del código y 4 referencias externas verificadas.
- **2026-12-13:** analizada a fondo la ponencia de referencia (LOD); se fijó la guía de redacción (estructura, frases, citas, antirredundancia, antivoz de IA, glosario).
- **2026-12-13:** Jorge explicó por qué no se usó RAG en el diagnóstico; queda en la §4.7 del brief del bloque D.
- **2026-12-13:** D-06: los fundamentos van como sección propia antes de la Metodología (patrón de la §3 de LOD). Bloque A: brief y borrador v1 (326 palabras) en `secciones/A-fundamentos.md`. Hay discrepancias de referencias del libro (Videsjorden, Pabón) que corregir.
- **2026-12-13:** verificado: la pregunta de investigación no aparece en la ponencia; solo en el libro (planteamiento y respuesta en «Evaluación y respuesta a la pregunta de investigación»). La respuesta del libro aún dice «agente de diagnóstico» y no da cifras.
- **2026-12-13:** bloque A v2 validado por Jorge. Se creó la lista de verificación de fuentes. Bloque B: brief y borrador v1 en `secciones/B-arquitectura.md`. Hallazgos: el código tiene 4 catálogos (la ponencia dice 3); las conversaciones y los diagnósticos viven en memoria y no persisten entre reinicios.
- **2026-12-13:** el catálogo agropecuario existe, pero la API nunca lo selecciona (`api/service.py:536`); no se menciona, y «tres catálogos» es correcto. Plan de figuras y regla de correspondencia texto-figura en la guía §9.
- **2026-12-13:** bloque B validado. Figura 1 (arquitectura, 4 capas A–D) dibujada en SVG con PNG de respaldo, en `figuras/`. El texto se alineó con los marcadores (429 palabras).
- **2026-12-13:** bloque C: brief y borrador v1 en `secciones/C-agente-consulta.md` (método más resultados). Hay pendientes de declaración: corpus de 8 normas en los experimentos, intervalos de confianza y etapas acumulativas.
- ~~**2026-12-13:** corpus de los experimentos del agente de consulta: Jorge confirma que se usaron las normas actualizadas. Lo respaldan los commits `b57c354` (2026-10-25, cifras del libro) y `f29b22f` (2026-10-24, normas nuevas). Esto corrige la sospecha H-02 de la auditoría para las Tablas 7–10. **Pendiente para Nelson:** subir los TSV de consultas, contextos y respuestas de esas corridas, para que haya trazabilidad.~~ **SUPERADO:** ver «CORRECCIÓN» y el punto 7 de la reunión.
- **2026-12-13:** diseño experimental del agente de consulta, según Jorge: cada candidata se evaluó por separado sobre el RAG base y después se evaluó el sistema integrado. El libro solo lo explicita en la Etapa 2. **Comentario para la reunión:** añadir en el libro, Etapas 3–5, la frase «sobre el sistema RAG base».

### Comentario para la reunión: intervalos de confianza de ARES (2026-12-13)

**Hallazgo:** los IC del 95 % sí existen en los `.md` de la rama ARES, como líneas `ARES Confidence Interval`, pero el libro y la ponencia solo reportan la predicción puntual. En las cuatro dimensiones, el IC de la técnica ganadora se solapa con el de la segunda. En validación, Sufficient-Context Gate tiene mayor CR (0,8825) que la ganadora (0,8550).
**Anomalías:**
- Self-Refine AF = `0.8220` con IC `[0.801, 0.8921]`: cuatro decimales, a diferencia del resto, e intervalo asimétrico; parece editado a mano.
- Advertencias `Mean of empty slice` en `ppi.py`.
- Etiquetas `1/0` en lugar de `[[Yes]]/[[No]]`.

**Preguntas para Nelson:**
1. ¿Podemos reportar el IC del 95 % que ARES ya calcula junto a cada predicción de la Tabla 2 de la ponencia, tal como exige la EISI?
2. Como los IC de la ganadora y la segunda se solapan en las cuatro dimensiones, ¿estás de acuerdo en presentar la elección como «mayor promedio más criterio de comportamiento», y no como diferencia estadísticamente significativa?
3. ¿De dónde sale el AF = 0,8220 de Self-Refine, con su IC `[0.801, 0.8921]`? ¿Lo produjo ARES o se ajustó a mano?
4. ¿Las advertencias `Mean of empty slice` y de formato de etiquetas `1/0` afectan las predicciones, o son inocuas?

### Comentario para la reunión: explicación de ARES para un lector externo (2026-12-13)

5. **ARES se usa sin explicar.** «Diseño de la evaluación automatizada» define los conjuntos A (40 → 200), B1 y B2 y el juez, pero no dice:
   - qué mide cada dimensión;
   - para qué sirve el conjunto A: calibrar al juez con PPI;
   - qué son los intervalos de confianza.

   Los fundamentos tampoco introducen ARES. **Propuesta:** añadir a esa sección de 2 a 3 frases sobre ARES, de autoría de Nelson y redactadas como comentario. Jorge añade en los fundamentos una sola frase con la cita de ARES (Saad-Falcon et al., 2024).

- **2026-12-13: CORRECCIÓN.** Se retira la conclusión anterior sobre el corpus, que se basaba en `b57c354`. El análisis de los TSV de la rama ARES muestra lo siguiente:
  - **Conjuntos usados:** B1 (80 preguntas independientes) en comprensión, recuperación y validación; B2 (80 preguntas en 8 hilos; 79 únicas) en memoria; ambos en la Actividad 3.
  - **Conjunto A:** `conjunto_a_gold.tsv`, 200 filas sobre 40 preguntas, más `fewshot_subset.tsv` con 7 ejemplos.
  - **Conjunto B original:** `conjunto_b_optim.json` (2026-07-04, 80 preguntas) solo comparte 4 preguntas con B1 y B2 y no se usó en ninguna corrida subida.
  - **Corpus:** todas las corridas subidas recuperan de solo 8 normas.
  - **Cifras:** `b57c354` ajustó a mano las cifras del libro (detalle en el brief C, §2 punto 4).

### Comentario para la reunión: procedencia de las cifras de ARES (2026-12-13)

6. **Preguntas para Nelson:**
   a. ¿Existen corridas con el corpus completo? Si existen, ¿pueden subirse sus TSV y salidas de ARES?
   b. En `b57c354`, ¿por qué se recortó a 1,0 la AF mayor que 1? ¿De dónde salen el 0,8220 de Self-Refine y los nuevos valores de R1?
   c. ¿Qué es `conjunto_b_optim.json` y por qué B1 y B2 no lo usan?
   d. Una AF mayor que 1 sugiere un problema de etiquetas en la calibración. ¿Se puede volver a ejecutar ARES con las etiquetas `[[Yes]]/[[No]]`?
- **2026-12-13:** bloque D: brief y borrador v1 en `secciones/D-modulo-diagnostico.md`. El resumen ejecutivo existe, pero no prioriza las brechas: desviación parcial frente a la EISI, declarada.
- **2026-12-13:** bloque D validado por Jorge; Figura 3 dibujada (`figuras/fig3-modulo-diagnostico.svg`).
- **2026-12-13:** bloque E: brief y borrador v1 en `secciones/E-integracion-despliegue.md`. Sin figura nueva. Corrige la comunicación navegador → frontend → API.
- **2026-12-13:** Figura 4 de despliegue (`figuras/fig4-despliegue.svg`) a petición de Jorge. Corrige en el libro, Figura 11, «tipos y lint» (solo en el frontend). El despliegue continuo está pendiente de implementar (según Jorge, pronto). Mientras no exista, la ponencia no dice cómo se actualiza el servidor. **Recordatorio:** al implementarlo, añadir «automático» al bloque E y a la Figura 4.
- **2026-12-13:** paso 4 del bloque A completado. Se insertó la sección «Fundamentos y trabajos relacionados» (4 párrafos) y las referencias [15]–[21], y se añadió un comentario de reunión en el párrafo 2 de la Introducción. Numeración en `secciones/referencias-numeracion.md`. El documento validado tiene 10 páginas.

## Solapamientos con las secciones de Nelson (2026-12-13)

Cada punto está como comentario «[Reunión – Nelson]» en el Word, anclado al párrafo afectado.

| # | Riesgo | Dónde | Qué hay que acordar |
|---|---|---|---|
| S1 | Dos versiones divergentes: el archivo local con los cambios de Jorge y la copia de OneDrive | Título | No editar en OneDrive hasta la reunión, o combinar con Word › Comparar › Combinar |
| S2 | Extensión: los bloques nuevos amplían el documento | Título | Reducción por consenso si supera 12–13 páginas (D-02) |
| S3 | Secciones compartidas sin dueño: Resumen, Abstract, Introducción, Conclusiones | Resumen | Quién las ajusta; terminología D-01 |
| S4 | Términos de RAG incorrectos | Palabras clave y *keywords* | Corregir |
| S5 | ARES sin explicar; conjuntos B1/B2; posible traslado de la sección | «Diseño de la evaluación automatizada» | Puntos 3 y 5 |
| S6 | Procedencia de las cifras (8 normas, valores editados) e intervalos de confianza | Tabla 2 y Tabla 4 | Punto 7; la Tabla 2 no se sustituye hasta aclararlo |
| S7 | «Agente 1/Agente 2» (~20 veces) frente a D-01 | Evaluación del sistema (Resultados) | Lo cambia Nelson o se acuerda |
| S8 | Renumeración de figuras: la de encuestas pasa de 3 a 5 | Figura 3 | Actualizar la leyenda y la mención en el texto |
| S9 | Renumeración IEEE de referencias: cambia citas en todas las secciones | Referencia [15] | Hacerla una sola vez, al cierre |
| S10 | Conclusiones: terminología, error de RAG y pregunta de investigación | Conclusiones | Puntos 1 y 7 |
- **2026-12-13:** paso 4 del bloque B completado. Se insertó «Arquitectura general» (5 párrafos y la Figura 1) antes de «Agente de consulta y comprensión normativa», es decir, después de «Diseño de la evaluación automatizada» y no inmediatamente después de «Construcción del corpus», para que siga siendo cierta la frase «las dos secciones siguientes…». Referencias [22] y [23]. Hasta aplicar el bloque C conviven dos leyendas «Figura 1». La validación se hace siempre contra el original sin cambios (`5326c47^`). El documento tiene 11 páginas.
- **2026-12-13 — Opción B (orden de la Metodología), aplicada:** «Arquitectura general» pasa a ser la subsección 3.2, entre «Alcance» y «Construcción del corpus», y funciona como mapa: cada capa remite a la sección que la detalla. Se quitaron de B el límite de 350 tokens y Qwen [7], que tienen su casa en el corpus, y la frase final de metacomentario. Las primeras frases de los borradores C, D y E ahora remiten a su capa de la Figura 1. Comentarios nuevos para Nelson: la frase rota y la primera persona del corpus, y la propuesta de fusionar «Diseño de la evaluación automatizada» con la tercera actividad, al final de la Metodología. Discrepancia por confirmar: B2 tiene «diez hilos» en el texto y 8 en la rama ARES.
- **2026-12-13:** paso 4 del bloque C (método) completado.
  - La sección pasa a llamarse «Agente de consulta normativa». Se sustituyeron los 2 párrafos antiguos por los 7 validados, y la figura antigua por la Figura 2 nueva. Referencias [24]–[31].
  - Se corrigió, como cambio controlado, el enlace de [7] (`https://arxiv.org/abs/2506.05176`).
  - **C-resultados NO se aplicó:** la sección «Comparación de técnicas del agente de consulta» y su Tabla 2 dependen de las cifras de ARES (punto 7). Queda un comentario con la propuesta.
  - El documento tiene 12 páginas; persiste la leyenda antigua «Figura 2» del diagnóstico hasta aplicar el bloque D.
- **2026-12-13 — Reglas de edición del Word (Jorge):**
  - **Borrado definitivo:** el texto antiguo que se sustituye en las secciones de Jorge (C, D, E) se borra del todo, sin dejarlo tachado. El texto nuevo sí va como inserción controlada. En las secciones de Nelson y en la lista de referencias, los cambios siguen controlados (p. ej., el enlace de [7]).
  - **No guardar desde LibreOffice:** reescribe el archivo completo. Los cambios de Jorge se hacen en Word, o se me indican y los aplico yo.
- **2026-12-13:** cambios de Jorge reaplicados.
  - El desarrollo de CRAG quedó con el formato del glosario: «generación correctiva aumentada por recuperación (*Corrective Retrieval Augmented Generation*, CRAG)».
  - La negrita en «depende del juicio del modelo» no se mantuvo, porque la guía (§5) prohíbe la negrita dentro de la prosa.
  - «Res. 0312» se unificó en los bloques A, B y D.
- **2026-12-13:** paso 4 del bloque D completado. La sección pasa a llamarse «Módulo de diagnóstico de cumplimiento»; se insertaron 7 párrafos, la Figura 3 y la referencia [32]. Las figuras quedan numeradas 1–3 sin duplicados. El documento tiene 12 páginas.
- **2026-12-13 — Para el LIBRO (no para la ponencia):**
  - La desviación del objetivo específico 3 debe explicarse en el libro: el plan pedía un agente de diagnóstico con RAG, y se implementó un módulo determinista asistido por un LLM.
  - La ponencia no menciona los objetivos, así que ahí no se habla del «tercer objetivo» ni de que «inicialmente era un agente». En la ponencia solo se justifica, como decisión de diseño, por qué es un módulo y no un sistema agéntico.
- **2026-12-13:** el último párrafo del bloque D se cambió a la v2 (decisión de diseño, sin el objetivo 3).
- **2026-12-13:** paso 4 del bloque E completado.
  - Se insertaron 3 párrafos y la Figura 4; el texto antiguo se eliminó del todo.
  - En Resultados («Integración del sistema y aplicabilidad de requisitos») se cambió, como cambio controlado por ser subsección compartida, «agente conversacional» por «agente de consulta normativa». Se añadió un comentario con la reducción opcional.
  - **Bloques A–E aplicados en el Word.** El documento tiene 12 páginas, con figuras 1–4 más la de encuestas, que sigue numerada 3 (comentada para Nelson).
  - **Recordatorio:** añadir «automático» al bloque E y a la Figura 4 cuando el despliegue continuo exista en main.
- **2026-12-13 — Paso 5, verificación del documento completo** (bloques A–E, 2 507 palabras nuestras):
  - **Sin cambios necesarios:**
    - ninguna expresión de la §5;
    - las 5 remisiones apuntan a títulos existentes;
    - las figuras 1–4 se anuncian antes de su leyenda;
    - el documento sigue en 12 páginas.
  - **Corregido:**
    - **C:** la frase de 40 palabras se dividió, y el primer párrafo se separó en dos (agente y diseño experimental). Se corrigió además «para cada etapa» por «cuatro dimensiones», porque solo se compararon cuatro de las seis etapas.
    - **D:** el paso ⑤, que tenía 8 frases, se dividió en puntaje e informe.
    - **C ⑤:** la frase de la bifurcación se fusionó (7 → 6 frases).
    - **A:** dos frases fusionadas y acortadas.
    - **Siglas desarrolladas:** API (B), CIIU (C) y VPS (E, que la Figura 4 usa).
    - **B:** se quitó el papel del LLM, repetido en A y D (prueba de borrado).
    - **E:** se eliminó la repetición «servidor… servidor».
  - **Comentado para Nelson:** términos y siglas fuera del glosario en sus secciones y en las compartidas («dos agentes», «agente de diagnóstico», «Resolución 0312 de 2019» repetida, ARES y SST sin desarrollar).
