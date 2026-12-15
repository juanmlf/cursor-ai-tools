# Mermaid — cuándo y cómo

## Cuándo incluir un diagrama

| Situación | ¿Mermaid? |
|---|---|
| Nuevo layout de monorepo / apps / packages | Sí (graph de dependencias o carpetas) |
| Nuevo flujo request → service → DB / cola | Sí (flowchart o sequence) |
| Solo renames, typos, copy de docs | No |
| Solo bump de deps / lockfile | No (mencionar en tooling) |
| Cambio de comportamiento sin nuevo módulo | Opcional (antes/después corto) |

En **basica**: incluir si arquitectura o comportamiento cambió.
En **con-stack** / **tutorial**: casi siempre hay al menos un diagrama de
contexto si el PR introduce estructura nueva.

## Preferencias

- `flowchart TB` o `LR` para estructura y flujos.
- `sequenceDiagram` para llamadas entre cliente/API/auth.
- Nodos con nombres de paths reales (`apps/api`, `packages/contracts`).
- Máximo ~12 nodos; si hay más, un diagrama por cluster.
- Sin estilos extravagantes ni emojis en nodos.
- Cerrar el fence como ` ```mermaid ` … ` ``` `.

## Ejemplo mínimo (monorepo)

```mermaid
flowchart TB
  root[repo root / Nx + pnpm]
  api[apps/api NestJS]
  web[apps/web React+Vite]
  contracts[packages/contracts OpenAPI]
  root --> api
  root --> web
  root --> contracts
  api -. consume .- contracts
  web -. consume .- contracts
```
