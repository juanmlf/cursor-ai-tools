# Excerpt de validación — juanmlf/gastos-web-app#2 (nivel básica)

Gold sample usado en la primera iteración de `pr-explain`.
PR: https://github.com/juanmlf/gastos-web-app/pull/2  
Título: `feat(m0): T001 scaffold monorepo Nx + Nest API + Vite web`  
Ramas: `main` → `cursor/plan-001-mvp-a75e` · ~36 archivos · +7838 / −7

Cabecera esperada: criticidad **Medio** (scaffold amplio, sin auth/prod aún),
stats con `+` verde / `−` rojo, **Nivel:** `Validación Nivel Básica (L1)`.
Sin timezone ni “Cómo se generó”.

Mnemónico interno **AGF**. En el documento generado: solo **Agrega**,
**Genera/Produce**, **Archivos clave** (lista vertical).

## Clusters esperados (resumen)

| Cluster | Agrega | Genera/Produce |
|---|---|---|
| Tooling monorepo | Workspace pnpm + Nx, ESLint/Prettier, lockfile | Scripts `lint` / `typecheck` / `build` / `dev:api` / `dev:web` |
| `apps/api` | NestJS vacío (`main.ts` + `AppModule`) | Proceso en `:3000` |
| `apps/web` | Placeholder React+Vite | UI en `:5173` |
| `packages/contracts` | OpenAPI 3.1 del MVP + build script | Contrato compartible (aún sin codegen a apps) |
| Docs / meta | README, `.nvmrc` (Node 22), tweak SDD | Instrucciones de arranque del scaffold |

## Ejemplo de bullets en el documento generado

```markdown
- **Agrega:** app Nest mínima (`AppModule` + `main.ts`) y targets Nx.
- **Genera/Produce:** proceso HTTP en puerto `PORT` o 3000 (sin rutas de negocio).
- **Archivos clave:**
  - `apps/api/src/main.ts`
  - `apps/api/src/app.module.ts`
```

## Snippet representativo

```ts
// apps/api/src/main.ts
async function bootstrap(): Promise<void> {
  const app = await NestFactory.create(AppModule);
  const port = Number(process.env['PORT'] ?? 3000);
  await app.listen(port);
}
```
