# Lab 3 — Auditoría y respuesta a incidentes

## 1. Ejecutar simulacro local

```bash
python demo.py incident
```

1. El programa crea un repositorio Git aislado sin remoto bajo `runs/incident-*/git-sandbox`. 

2. Valida baseline, crea rama incident-lab, introduce una regresión predefinida, ejecuta pruebas, revierte el commit y verifica recuperación. 

3. El operador autoriza esta reversión local al iniciar el simulacro. No es código de IA.

## 2. Investigar

1. Abre el directorio que imprime el script. 

2. Revisa `baseline.log`, `incident.log`, `recovery.log`, `incident.json` y `git-log.txt`. 

3. En el directorio `git-sandbox` ejecuta `git log --all --graph --oneline` y `git show SHA_DEFECTUOSO` (reemplaza por `incident_sha`). 

4. Correlaciona los tres SHA y los códigos 0 → 1 → 0. 

## 3. Revisar con Copilot real

1. Desde raíz del proyecto ejecuta: `copilot --agent auditor --available-tools=view --allow-tool=view`. 

2. Usa el siguiente prompt: 

```text
Lee el archivo incident.json, los tres logs y git-log.txt de runs/incident-... [sustituye el directorio]. Identifica causa raíz, evidencia exacta, alcance, contención, recuperación y controles preventivos. No edites nada ni ejecutes comandos. Distingue hechos de hipótesis.
```

3. Contrasta cada conclusión con los archivos. 

4. Guarda manualmente el informe si deseas conservarlo. 

La IA no decide ni ejecuta el rollback.

## 4. Evidencias en GitHub

1. Ejecuta el workflow **Incident drill** en Actions del repositorio. 

2. Descarga `incident-evidence`. 

3. También consulta logs de **Governance HITL** y registro de aprobaciones. 

4. Si tienes acceso al audit log organizacional, abre **Organization Settings** → **Audit log** y busca acciones relevantes por repositorio/actor. 

Los logs del workflow no sustituyen ese audit log.

En un incidente real deberías: 

- Cancelar ejecución

- Limitar accesos

- Preservar evidencias

- Revocar/rotar credenciales si están comprometidas

- Evaluar acciones ya realizadas

- Recuperar por PR y checks

- Documentar y actualizar políticas. 

Cancelar no revierte acciones. 

## Conclusión

Una reversión debe validarse con pruebas. Conservamos SHA y resultados antes, durante y después. Copilot puede ayudar a investigar, pero el operador conserva la responsabilidad.
