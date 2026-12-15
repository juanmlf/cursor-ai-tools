# Excerpt de validación — juanmlf/gastos-web-app#2 (nivel básica)

Gold sample usado en la primera iteración de `pr-explain`.
PR: https://github.com/juanmlf/gastos-web-app/pull/2  
Título: `feat(m0): T001 scaffold monorepo Nx + Nest API + Vite web`  
Ramas: `main` → `cursor/plan-001-mvp-a75e` · ~36 archivos · +7838 / −7

## Clusters esperados (resumen)

| Cluster | Produce |
|---|---|
| Tooling monorepo (`package.json`, `pnpm-workspace.yaml`, `nx.json`, `tsconfig.base.json`, ESLint/Prettier, lockfile) | Workspace pnpm + Nx con scripts `lint` / `typecheck` / `build` / `dev:api` / `dev:web` |
| `apps/api` | NestJS vacío escuchando en `:3000` (`main.ts` + `AppModule`) |
| `apps/web` | Placeholder React+Vite en `:5173` |
| `packages/contracts` | OpenAPI 3.1 del MVP + script de build del package |
| Docs / meta | README actualizado, `.nvmrc` (Node 22), ajuste menor en `docs/proceso-sdd.md` |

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
