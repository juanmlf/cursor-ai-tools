# Caso: mensaje Conventional Commits

## Input del usuario

```
Armame el mensaje de commit para lo staged: agregué validación de email en el login.
```

## Resultado esperado (contrato de la skill)

Un único mensaje tipo `feat(auth): ...` o `fix(auth): ...` en imperativo, sin punto final, siguiendo Conventional Commits. Si hay breaking change, footer `BREAKING CHANGE:`.
