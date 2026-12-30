# Outline — nivel `con-stack` (L2)

Audiencia: alguien que **no** conoce todavía el stack del repo. El contexto
de stack **enseña**; no alcanza con nombrar tools.

Incluye **todo** el outline de `basica` (cabecera con criticidad,
stats coloreados, **Nivel:** `Con-stack (L2)` o
`Validación Nivel Con-stack (L2)`), más:

7. **Contexto del stack** — jerga y lenguaje llano del documento
   **complementarios**:
   - Opcional: mapa rápido (`Pieza | En una frase`) sin celdas densas de jerga.
   - Por cada pieza relevante del PR, un `###` con:
     - **Qué es**
     - **Para qué sirve**
     - **En este PR** (aquí sí pueden aparecer términos técnicos del diff,
       **definidos en una frase** al usarlos)
   - No dejar solo una tabla jerga-only.

8. **Snippets pedagógicos**
   - Más ejemplos que en básica (el cambio de código, el registro o arranque,
     y la nota o contrato que el PR toca)
   - Cada snippet: por qué importa + qué leer después

9. **Bibliografía curada** (3–8 links)
   - Solo docs oficiales o guías reales del ecosistema
   - Formato: título — URL — una línea de “para qué mirarlo”
   - No inventar URLs; si no hay fuente confiable, omitir

Orden sugerido: cabecera → resumen (viñetas si la lista quedaría densa) →
**contexto del stack** → arquitectura (Mermaid) → clusters → impacto →
bibliografía.

El doc generado no incluye meta sobre la skill ni asides de “cómo
escribimos”; solo contenido útil para quien lee el PR.

Cada cluster: **Agrega** / **Genera/Produce** / **Archivos clave** (lista
vertical), o las mismas ideas traducidas si el documento no está en español.
El mnemónico **AGF** se explica en la skill, no en el doc generado.
Ver [outline-basica.md](outline-basica.md).

Ejemplo de sección de pieza. Contexto: el mismo PR de ejemplo
`example/orders-api` #7 registra `GET /health` con Express.

```markdown
### Express (HTTP)

- **Qué es:** una librería de Node que arma un servidor web: recibe pedidos
  HTTP y los deriva a funciones.
- **Para qué sirve:** exponer URLs (rutas) sin escribir el servidor desde cero.
- **En este PR:** registra la *ruta* `GET /health` — una ruta es la
  combinación de método + path que el cliente pide. El *handler* (la función
  que responde) devuelve JSON `{ "status": "ok" }` con código 200.
```
