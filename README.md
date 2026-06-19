# Chatbot de Gestión de Vacaciones

TPI – Organización Empresarial (TUP UTN)

## ¿Qué hace?

Automatiza el proceso de solicitud de vacaciones de una empresa ficticia (TechCorp S.A.) mediante un chatbot de consola. El empleado ingresa su legajo y la cantidad de días que quiere pedir, y el sistema aprueba o rechaza automáticamente según el saldo disponible.

## Cómo ejecutarlo

Requisitos: Python 3 (no necesita instalar nada más).

```bash
python chatbot_vacaciones.py
```

## Cómo probarlo

**Camino feliz** (legajo válido + saldo suficiente):
```
Legajo: 1001
Días: 5
```

**Camino infeliz** (para ver el manejo de errores):
```
Legajo: abc      → Legajo inválido
Legajo: 9999     → Legajo inexistente
Días: 20         → Rechazado por saldo insuficiente
```

Escribiendo `salir` en cualquier momento se cancela el proceso.

## Empleados de prueba

| Legajo | Nombre | Días disponibles |
|---|---|---|
| 1001 | Juan Perez | 15 |
| 1002 | Maria Gomez | 8 |
| 1003 | Carlos Ruiz | 20 |

## Archivos

- `chatbot_vacaciones.py` — código del chatbot
- `historial_solicitudes.json` — se genera automáticamente al usar el bot, guarda el registro de cada solicitud

## Tecnología

Python 3, sin librerías externas. Los datos de empleados están simulados en un diccionario dentro del código, y el historial se persiste en JSON.

