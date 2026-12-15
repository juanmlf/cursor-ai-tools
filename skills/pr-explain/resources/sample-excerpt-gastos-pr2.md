# Excerpt de validación — juanmlf/gastos-web-app#2 (nivel básica)

Gold sample usado en la primera iteración de `pr-explain`.
PR: https://github.com/juanmlf/gastos-web-app/pull/2  
Título: `feat(m0): T001 scaffold monorepo Nx + Nest API + Vite web`  
Ramas: `main` → `cursor/plan-001-mvp-a75e` · ~36 archivos · +7838 / −7

Cada cluster usa **AGF** = **A**dds (Agrega) · **G**enerates/Produces
(Genera/Produce) · **F**iles / Key Files (Archivos clave).

## Clusters esperados (resumen AGF)

| Cluster | A — Adds | G — Generates/Produces | F — Key Files (muestra) |
|---|---|---|---|
| Tooling monorepo | Workspace pnpm + Nx, ESLint/Prettier, lockfile | Scripts `lint` / `typecheck` / `build` / `dev:api` / `dev:web` | `package.json`, `nx.json`, `pnpm-workspace.yaml` |
| `apps/api` | NestJS vacío (`main.ts` + `AppModule`) | Proceso en `:3000` | `apps/api/src/main.ts` |
| `apps/web` | Placeholder React+Vite | UI en `:5173` | `apps/web/src/App.tsx` |
| `packages/contracts` | OpenAPI 3.1 del MVP + build script | Contrato compartible (aún sin codegen a apps) | `packages/contracts/openapi.yaml` |
| Docs / meta | README, `.nvmrc` (Node 22), tweak SDD | Instrucciones de arranque del scaffold | `README.md`, `.nvmrc` |

## Ejemplo de bullets AGF

- **A — Adds (Agrega):** app Nest mínima (`AppModule` + `main.ts`) y targets Nx.
- **G — Generates/Produces (Genera/Produce):** proceso HTTP en puerto `PORT` o 3000 (sin rutas de negocio).
- **F — Files / Key Files (Archivos clave):** `apps/api/src/main.ts`, `apps/api/src/app.module.ts`

## Snippet representativo

```ts
// apps/api/src/main.ts
async function bootstrap(): Promise<void> {
  const app = await NestFactory.create(AppModule);
  const port = Number(process.env['PORT'] ?? 3000);
  await app.listen(port);
}
```

El documento completo de muestra (L1) vive fuera del repo cuando se genera
para validación humana; este excerpt queda versionado solo como ancla de
fixture / contrato estático.
