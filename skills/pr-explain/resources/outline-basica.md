# Outline — nivel `basica` (L1)

Audiencia: developers que ya conocen el stack.

Usar esta estructura en el documento generado:

1. **Título** — `PR Explain — <título del PR>`
2. **Metadatos** — repo, PR + URL, ramas base→head, autor, stats, nivel
3. **Resumen** — 2–4 oraciones (qué entrega y para qué)
4. **Arquitectura / flujo** — Mermaid solo si cambió arquitectura o comportamiento
5. **Clusters de cambio** — por cada cluster, estructura **AGF**:
   - **A — Adds (Agrega):** qué agrega o cambia
   - **G — Generates/Produces (Genera/Produce):** qué produce en el codebase
   - **F — Files / Key Files (Archivos clave):** lista corta de paths
   - Snippet opcional (path + lenguaje) debajo de AGF
6. **Impacto** — runnable/buildable, cómo validar, riesgos de adopción (sin security review)

**AGF** = **A**dds · **G**enerates/Produces · **F**iles / Key Files.

Ejemplo de heading de cluster: `### Tooling monorepo (Nx + pnpm)`.
