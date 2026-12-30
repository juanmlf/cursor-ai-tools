# Outline — nivel `basica` (L1)

Audiencia: quien ya conoce el stack del repo.

Usar esta estructura en el documento generado:

1. **Título** — `PR Explain — <título del PR>`
2. **Cabecera**
   - **Criticidad de aprobación / impacto:** Bajo | Medio | Alto (HTML coloreado)
   - Repo, PR + URL, ramas, autor
   - **Stats:** `N archivos, <span style="color:#1a7f37">+X</span> / <span style="color:#cf222e">−Y</span>`
   - **Nivel:** `Básica (L1)` o, si es muestra de validación,
     `Validación Nivel Básica (L1)` — nunca solo `L1`
   - Sin timezone, sin “Generado: …”, sin sección “Cómo se generó”
3. **Resumen** — qué entrega y para qué. La skill aplica a backend, frontend,
   mobile, web y a repos con una pieza o con muchas: no asumas apps/packages.
   Si una lista quedaría densa en una sola línea, usar viñetas verticales.
4. **Arquitectura / flujo** — Mermaid solo si cambió arquitectura o comportamiento
5. **Clusters de cambio** — por cada cluster (mnemónico interno **AGF**;
   etiquetas por defecto **Agrega** / **Genera/Produce** / **Archivos clave**,
   o traducidas si el documento no está en español; sin letras A/G/F):
   - **Agrega:** qué agrega o cambia
   - **Genera/Produce:** qué produce en el codebase
   - **Archivos clave:** lista vertical (un `- \`path\`` por archivo)
   - Snippet opcional (path + lenguaje) debajo
6. **Impacto** — runnable/buildable, cómo validar, riesgos de adopción (sin security review)

Ejemplo de resumen. Contexto: PR de ejemplo `example/orders-api` #7, que
agrega un endpoint de salud y una nota en el README.

```markdown
Este PR agrega dos piezas:
- `src/health.js` → handler de `GET /health`
- `README.md` → nota de cómo consultar el endpoint
```

Ejemplo de cabecera. Mismo PR de ejemplo:

```markdown
- **Criticidad de aprobación / impacto:** <span style="color:#9a6700"><strong>Medio</strong></span>
- **Repo:** example/orders-api
- **PR:** [#7](https://github.com/example/orders-api/pull/7)
- **Ramas:** `main` → `feat/health-endpoint`
- **Autor:** dev-ejemplo
- **Stats:** 3 archivos, <span style="color:#1a7f37">+24</span> / <span style="color:#cf222e">−1</span>
- **Nivel:** Básica (L1)
```

Ejemplo de bloque por cluster. Mismo PR de ejemplo:

```markdown
### Endpoint de salud

- **Agrega:** handler `health` y registro de `GET /health` en el servidor.
- **Genera/Produce:** respuesta JSON `{ "status": "ok" }` (HTTP 200) cuando el proceso está arriba.
- **Archivos clave:**
  - `src/health.js`
  - `src/server.js`
```
