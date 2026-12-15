# Outline — nivel `basica` (L1)

Audiencia: developers que ya conocen el stack.

Usar esta estructura en el documento generado:

1. **Título** — `PR Explain — <título del PR>`
2. **Cabecera**
   - **Criticidad de aprobación / impacto:** Bajo | Medio | Alto (HTML coloreado)
   - Repo, PR + URL, ramas, autor
   - **Stats:** `N archivos, <span style="color:#1a7f37">+X</span> / <span style="color:#cf222e">−Y</span>`
   - **Nivel:** `Básica (L1)` o, si es muestra de validación,
     `Validación Nivel Básica (L1)` — nunca solo `L1`
   - Sin timezone, sin “Generado: …”, sin sección “Cómo se generó”
3. **Resumen** — qué entrega y para qué. Si hay varias piezas (apps/packages),
   usar viñetas verticales, p. ej.:

   ```markdown
   …tres piezas:
   - `apps/api` → NestJS vacío
   - `apps/web` → React+Vite con placeholder
   - `packages/contracts` → OpenAPI del MVP
   y la DX base…
   ```

   Misma idea ante cualquier enumeración densa inline de paths/módulos.
4. **Arquitectura / flujo** — Mermaid solo si cambió arquitectura o comportamiento
5. **Clusters de cambio** — por cada cluster (mnemónico interno **AGF**;
   etiquetas **solo en español**, sin letras A/G/F):
   - **Agrega:** qué agrega o cambia
   - **Genera/Produce:** qué produce en el codebase
   - **Archivos clave:** lista vertical (un `- \`path\`` por archivo)
   - Snippet opcional (path + lenguaje) debajo
6. **Impacto** — runnable/buildable, cómo validar, riesgos de adopción (sin security review)

Ejemplo de cabecera:

```markdown
- **Criticidad de aprobación / impacto:** <span style="color:#9a6700"><strong>Medio</strong></span>
- **Repo:** owner/repo
- **PR:** [#N](url)
- **Ramas:** `main` → `feature`
- **Autor:** login
- **Stats:** 36 archivos, <span style="color:#1a7f37">+7838</span> / <span style="color:#cf222e">−7</span>
- **Nivel:** Básica (L1)
```

Ejemplo de bloque por cluster:

```markdown
### Tooling monorepo (Nx + pnpm)

- **Agrega:** …
- **Genera/Produce:** …
- **Archivos clave:**
  - `package.json`
  - `nx.json`
```
