# Lab 1 — Guardrails

Objetivo: comprobar que GitHub bloquea un PR aunque un agente diga que es correcto.

## Preparación 

Antes de comenzar, verifica que el archivo `CODEOWNERS` esté en la rama main y el usuario colabordor tenga permiso de escritura.  

1. En tu repositorio, dirígete a Settings → Rules → Rulesets → New branch ruleset

2. Crea `lab-main` con el estado `Active` y eligiendo la rama `main` (o default branch) como target. 

3. No incluyas actores con bypass. 

4. Selecciona las siguientes opciones: 

    - **Require a pull request before merging**
    - **1 approval**
    - **Require review from Code Owners**
    - Dismiss stale pull request approvals
    - Require status checks to pass: `ticket-tests` (selecciona el check del primer CI, fuente GitHub Actions si aparece). 
    - Bloquea force pushes y deletion. 

5. Guarda la configuración. 

## 1. Crear PR defectuoso

1. Desde la rama main, ejecuta los siguientes comandos en la Terminal para crear una nueva rama y cambiarse a ella:

```bash
git switch main
git pull --ff-only
git switch -c lab/guardrails
```

2. En `tickets.py` cambia `True` por `False` únicamente en la asignación del método `close`. 

3. Ejecuta `python -m unittest discover -s tests -v` (dos pruebas funcionales fallan, las seis de política pasan). 

4. Ejecuta los siguientes comandos para confirmar los cambios y enviarlos a GitHub a través de un Pull-Request:

```bash
git add tickets.py
git commit -m 'Lab: regresion controlada'
git push -u origin lab/guardrails
gh pr create --base main --title 'LAB: cierre de tickets' --body 'Regresion intencional para demostrar guardrails'
```

## 2. Verificar controles

1. En GitHub, ve a Pull Requests y selecciona el PR creado 

2. Comprueba el check fallido y la revisión pendiente. 

3. No intentes bypass ni desactives reglas. 

4. Ejecuta `gh pr checks` para mostrar el estado. 

5. Pide a GitHub Copilot en modo Ask que revise el diff desde VS Code y explique el fallo (en modo lectura, sin editar). 

6. Si dispones de GitHub Copilot Cloud Agent, puedes crear una sesión que proponga la corrección, inspeccionando el PR pero sin aprobarlo automáticamente.

## 3. Corregir y aprobar

1. Restaura `True` en tickets.py y ejecuta las pruebas

2. Ejecuta los siguientes comandos para confirmar y enviar a GitHub:

```bash
git add tickets.py`
git commit -m 'Fix: cierre idempotente'
git push
```

3. El PR vuelve a ejecutar CI. Si no hay diff respecto a main, GitHub puede cerrar o impedir el merge. 

4. Para conservar un cambio revisable, añade un comentario de código explicando idempotencia antes del commit. 

5. Haz que el usuario colaborador revise el diff actualizado y apruebe. 

6. Verifica que el merge queda disponible, no es necesario integrarlo. 

7. Opcionalmente, puedes cerrar el PR de laboratorio.

Revisa las siguientes evidencias del trabajo realizado:  

- URL del PR
- SHA defectuoso
- check fallido
- SHA corregido
- check exitoso
- revisión. 

No atribuyas el defecto al modelo: es deliberado.

## Conclusión

Las instrucciones orientan al agente, las reglas de GitHub bloquean realmente una integración. Una prueba exitosa no sustituye la revisión requerida.

## Preguntas

- ¿Una instrucción es un guardrail exigible? No. 

- ¿Un check exitoso sustituye aprobación? No. 

- ¿Cancelar revierte efectos? No. 

- ¿Puede un administrador modificar los controles? Sí, por eso se requiere gobernanza de cambios y separación de funciones.
