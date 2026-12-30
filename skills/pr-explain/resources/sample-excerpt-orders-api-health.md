# Excerpt de ejemplo — example/orders-api#7 (nivel básica)

Ejemplo de enseñanza autocontenido. El repo y el PR son ficticios: no hace
falta clonar otro producto para seguirlo.

- **Repo:** `example/orders-api`
- **PR:** #7 — `feat: add documented health endpoint`
- **Ramas:** `main` → `feat/health-endpoint`
- **Stats:** 3 archivos · +24 / −1
- **Criticidad:** Medio (ruta HTTP nueva, sin auth ni datos de negocio)
- **Nivel:** Básica (L1)

Cabecera esperada: criticidad **Medio**, stats con `+` verde / `−` rojo,
**Nivel:** `Básica (L1)`. Sin timezone ni “Cómo se generó”.

Mnemónico interno **AGF**. En el documento generado, etiquetas por defecto:
**Agrega**, **Genera/Produce**, **Archivos clave** (lista vertical).

## Resumen esperado

Este PR agrega dos piezas:

- `src/health.js` → handler de `GET /health`
- `README.md` → nota de cómo consultar el endpoint

(`src/server.js` registra la ruta nueva.)

## Clusters esperados (resumen)

| Cluster | Agrega | Genera/Produce |
|---|---|---|
| Endpoint de salud | Handler + registro de `GET /health` | JSON `{ "status": "ok" }` con HTTP 200 |
| Nota en README | Instrucción `curl` para el endpoint | Un operador puede probar el servicio sin leer el código |

## Ejemplo de bullets en el documento generado

```markdown
### Endpoint de salud

- **Agrega:** handler `health` y registro de `GET /health` en el servidor.
- **Genera/Produce:** respuesta JSON `{ "status": "ok" }` (HTTP 200) cuando el proceso está arriba.
- **Archivos clave:**
  - `src/health.js`
  - `src/server.js`
```

## Snippet representativo

```js
// src/health.js
function health(_req, res) {
  res.status(200).json({ status: 'ok' });
}

module.exports = { health };
```

## Diagrama mínimo

```mermaid
flowchart LR
  cliente[Cliente o probe]
  api[orders-api]
  health["GET /health"]
  cliente --> api --> health
```
