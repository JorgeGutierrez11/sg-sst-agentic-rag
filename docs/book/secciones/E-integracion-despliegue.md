# Bloque E — Integración y despliegue

**Estado:** brief y borrador v1, 2026-12-13. Pendiente de la validación de Jorge.
**Convención:** [V] verificado en código o configuración; [I] interpretación; [P] pendiente.

## 1. Función y reparto

- **Función:** describir cómo se integran y despliegan los componentes. Responde a una pregunta del lector externo: ¿el prototipo funciona como servicio real y en qué condiciones?
- **Figura 4 (2026-12-13, a petición de Jorge):** `figuras/fig4-despliegue.svg` combina en una sola figura las Figuras 10 y 11 del libro, con el estilo de las demás. Corrige dos errores de la Figura 11 del libro:
  - **«despliegue automático» al VPS:** a 2026-12-13 no existe en los workflows. Jorge indica que se implementará pronto. **Decisión:** la ponencia no menciona cómo se actualiza el servidor (ni manual ni automático). Cuando el despliegue continuo esté en `main`, añadir «automático» al texto y a la figura;
  - **«pruebas unitarias, tipos y lint»:** solo aplica al frontend; el backend tiene pruebas unitarias y `compileall`.

  Usa iconos genéricos en lugar de logotipos. La figura de encuestas de Nelson pasa a ser la Figura 5.
- **Una sola casa por dato (guía §4):** la API única, sus dos funciones y el estado en memoria ya están en el bloque B. Este bloque no los repite; solo describe la integración web, los contenedores, la exposición, la integración continua y los recursos.
- **Resultados:** la subsección «Integración del sistema y aplicabilidad de requisitos» se conserva con un cambio de terminología (§4).

## 2. Evidencia [V]

| Afirmación de la ponencia actual | Evidencia | Estado |
|---|---|---|
| Frontend con Next.js, React, TypeScript y Tailwind | `sst-normativity-consultant/package.json`: next 16.3.3, react ^19, typescript 5.7.3, tailwindcss ^4.3.3 (repositorio aparte) | [V] |
| «Los módulos se comunican con el backend mediante HTTP y JSON» | Impreciso: el navegador solo habla con el frontend, que reenvía `/api/v1` al backend por la red interna (`proxy.ts`; `deployment.md:17`, `SGSST_API_URL=http://backend:8000`) | Se corrige |
| Docker y Docker Compose en un VPS Linux | `deploy/compose.yaml`: servicios `backend`, `frontend` y `cloudflared` | [V] |
| Cloudflare Tunnel para HTTPS | Único punto de entrada; el VPS no abre los puertos 80 ni 443 y ningún contenedor publica puertos (`deployment.md:9`) | [V] Se añade el «por qué» |
| «Recursos locales de recuperación normativa» | Los índices se montan en solo lectura (`compose.yaml`: bind `read_only: true`) | Se precisa |
| GitHub Actions y GHCR | `tests.yml` (pruebas en `dev` y `main`); `image.yml` construye la imagen, la prueba con un *smoke test* de endpoints y solo entonces la publica en GHCR; las solicitudes de cambio nunca publican. Etiquetas inmutables `sha-<7>` que permiten volver a una versión anterior (`docker.md:107`). El frontend tiene sus propios `image.yml` y `tests.yml`. | [V] |
| 2 vCPU, 8 GB de RAM, 100 GB | `deployment.md:39`; límites de memoria: backend 5 GB, frontend 512 MB, túnel 256 MB (5,75 GB en total) | [V] |
| Vistas para computadores y móviles | No verificado en detalle | [I] Se mantiene la frase de la ponencia |

**Sin cifras de latencia:** el despliegue no tiene mediciones; no se añaden.

## 3. Borrador v1 (Metodología, «Integración y despliegue»)

> **Integración y despliegue**
>
> La Figura 4 muestra cómo se integraron y desplegaron los componentes de la capa de aplicación (Figura 1, D). La interfaz web (Figura 4, ①) se desarrolló con Next.js, React, TypeScript y Tailwind CSS e incluye vistas para computadores y dispositivos móviles. El navegador solo se comunica con la interfaz, que reenvía las solicitudes de consulta y diagnóstico a la API por una red interna. Así, la API no queda expuesta directamente a internet.
>
> El backend, la interfaz y un túnel de Cloudflare (Figura 4, ②) se empaquetaron como contenedores Docker y se orquestaron con Docker Compose. Los contenedores se ejecutan en un servidor privado virtual (VPS) Linux de 2 vCPU, 8 GB de RAM y 100 GB de almacenamiento. El túnel es el único punto de entrada y provee el acceso HTTPS, de modo que el servidor no abre puertos públicos. Los índices y el corpus procesado se montan en modo de solo lectura, y la generación usa la API de DeepSeek. Cada contenedor tiene un límite de memoria, y el túnel solo arranca cuando el backend y la interfaz superan su verificación de salud.
>
> En la entrega (Figura 4, ③), con GitHub Actions se ejecutan las pruebas automáticas en cada cambio sobre las ramas principales. Además, cada imagen se construye y se prueba contra sus endpoints antes de publicarse en GitHub Container Registry. Cada imagen publicada se identifica con el commit que la originó, lo que permite desplegar una versión concreta o volver a una anterior.

**Medición (script):** 226 palabras; frase máxima de 23. La ponencia actual dedica ~120 palabras.

## 4. Resultados — cambio mínimo en «Integración del sistema y aplicabilidad de requisitos»

- «La integración del agente conversacional, así como el módulo de diagnóstico» → «La integración del agente de consulta normativa y del módulo de diagnóstico» (terminología D-01).
- Los 7 y 21 estándares coinciden con los catálogos medidos en el bloque D. [V]
- Opcional, para reducir páginas: esa frase de integración repite la Metodología y puede eliminarse. La subsección quedaría solo con la revisión experta de aplicabilidad. Se deja como comentario.
