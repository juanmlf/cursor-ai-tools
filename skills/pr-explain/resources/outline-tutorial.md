# Outline — nivel `tutorial` (L3)

Audiencia: onboarding profundo. **Solo si el usuario lo pide** (no es default).

Incluye **todo** el outline de `con-stack` (cabecera con
**Nivel:** `Tutorial (L3)` o `Validación Nivel Tutorial (L3)`), más:

10. **Orden de lectura sugerido**
    - Lista numerada de archivos/clusters (con Agrega / Genera/Produce / Archivos clave): qué abrir primero y por qué
    - Distinguir “entender el diseño” vs “poder extender”
    - No imprimir “AGF” en el doc; el mnemónico vive en la skill
    - En el caso inventado: `src/server.js` (dónde se registra la ruta) →
      `src/health.js` (qué responde) → `README.md` (cómo lo usa un operador)

11. **Por qué estos patrones**
    - Motivación de las decisiones visibles en el PR (ruta dedicada de salud,
      JSON mínimo, nota en README, etc.)
    - Qué problema evita cada patrón **en este cambio**, no teoría genérica
    - Caso inventado: un *probe* de orquestador necesita un URL estable que
      no dependa de listar pedidos

12. **Pitfalls comunes**
    - Errores típicos al extender este endpoint / feature
    - Señales de que algo quedó mal configurado
    - Caso inventado: olvidar registrar la ruta en `server.js`; documentar
      `/healthz` en el README mientras el código expone `/health`

13. **Checklist de verificación**
    - Comandos del propio repo (`npm test`, `curl localhost:3000/health`, …)
    - Resultados esperados en una línea cada uno

14. **Siguiente paso de aprendizaje** (opcional)
    - Qué ticket/PR o doc leer después

Mantener el tono tutorial pero concreto: anclado al diff, no a un curso genérico.
