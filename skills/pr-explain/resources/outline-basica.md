# Outline — nivel `basica` (L1)

Audiencia: developers que ya conocen el stack.

Usar esta estructura en el documento generado:

1. **Título** — `PR Explain — <título del PR>`
2. **Metadatos** — repo, PR + URL, ramas base→head, autor, stats, nivel
3. **Resumen** — 2–4 oraciones (qué entrega y para qué)
4. **Arquitectura / flujo** — Mermaid solo si cambió arquitectura o comportamiento
5. **Clusters de cambio** — por cada cluster (mnemónico interno **AGF**;
   etiquetas **solo en español**, sin letras A/G/F):
   - **Agrega:** qué agrega o cambia
   - **Genera/Produce:** qué produce en el codebase
   - **Archivos clave:** lista vertical (un `- \`path\`` por archivo)
   - Snippet opcional (path + lenguaje) debajo
6. **Impacto** — runnable/buildable, cómo validar, riesgos de adopción (sin security review)

Ejemplo de bloque por cluster:

```markdown
### Tooling monorepo (Nx + pnpm)

- **Agrega:** …
- **Genera/Produce:** …
- **Archivos clave:**
  - `package.json`
  - `nx.json`
```
