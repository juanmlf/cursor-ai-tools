# Reglas de revisión automática para `cursor-ai-tools`

Este repositorio es **público (licencia MIT)** y empaqueta sub-agentes (`agents/`), rules (`rules/`), skills (`skills/`), `setup.sh` y su suite de tests (`tests/`). Los checks estructurales, de sintaxis YAML, rutas de recursos, inventario y patrones básicos de PII/secretos corren en GitHub Actions; enfocá esta revisión en **errores semánticos, privacidad sutil, seguridad operacional y calidad de prompts**.

## Qué revisar con prioridad alta

1. **Consistencia lógica en tablas, fórmulas y ejemplos**
   - Revisá escalas numéricas, tablas de mapeo (ej. Fibonacci / story points a horas), fórmulas y ejemplos numéricos en `SKILL.md`, `reference.md` y `resources/*`.
   - Señalá valores duplicados o saltados (por ejemplo `5` repetido donde debería decir `8`), contradicciones entre la fórmula y el ejemplo de output, o argumentos declarados que nunca se usan en el procedimiento.

2. **Fuga de datos propios de una organización o de personas reales**
   - Este repo es público y genérico: no debe versionar correos personales, nombres reales de colaboradores fuera de ejemplos claramente ficticios, IDs internos de Jira/Confluence/Slack, URLs corporativas reales ni roadmaps propietarios.
   - Si un archivo de recurso está pensado para mapear usuarios reales o configuración interna, sugerí versionar un `_template` / `.example` genérico e ignorar el archivo real en `.gitignore` (siguiendo el patrón de `*.local.mdc` y `skill-matrix/_template.md`).

3. **Seguridad operacional en skills y agentes**
   - Toda skill o agente que ejecute acciones con efectos externos (crear o editar tickets de Jira, publicar mensajes en Slack, modificar documentos compartidos) debe exigir explícitamente **preview y confirmación del usuario** antes de escribir.
   - Verificá que las referencias a recursos internos de una skill sean relativas a su carpeta (`resources/...`, `reference.md`), nunca absolutas (`/resources/...`).

4. **Calidad de prompts y economía de tokens**
   - Preferí `SKILL.md` concisos y accionables; si el PR mete plantillas extensas, tablas largas o muchos edge cases inline dentro de `SKILL.md`, sugerí moverlos a `reference.md` o `references/`.
   - Detectá solapamientos o contradicciones con skills/rules ya existentes en el repo e indicalo para decidir si conviene integrarlos o mantenerlos separados.

5. **Seguridad de CI y `setup.sh`**
   - En `.github/workflows/`, bloqueá cualquier uso de `pull_request_target` que haga checkout o ejecute código del fork, o que exponga secrets/tokens de escritura a código no confiable.
   - En `setup.sh`, verificá idempotencia y que nunca linkee `skills/teams` ni `skills/local` como si fueran skills globales.

## Estilo de feedback

- Respondé en el idioma del PR (**español** por defecto), de forma concisa, concreta y constructiva.
- Evitá duplicar ruido sobre errores puramente mecánicos ya cubiertos por CI salvo que impacten la lógica o claridad del cambio.
