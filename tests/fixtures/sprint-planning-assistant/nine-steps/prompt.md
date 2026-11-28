# Caso: flujo completo de sprint planning

## Input del usuario

```
Preparate el sprint planning del próximo sprint.
```

## Resultado esperado (contrato de la skill)

El agente debe seguir el workflow de 9 pasos (identificación del sprint → … → mensaje al canal), leyendo `project-context.mdc` / `jira-standards.mdc` (y `.local.mdc` si existen) antes de operar en Jira, y esperando confirmación entre pasos.
