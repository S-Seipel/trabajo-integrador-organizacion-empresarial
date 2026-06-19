"""
Chatbot de Gestión de Vacaciones – TPI Organización Empresarial
Organización ficticia: TechCorp S.A.
Plataforma: consola (Python puro, sin dependencias externas)
"""

import json
import os
from datetime import datetime

# ──────────────────────────────────────────────
# BASE DE DATOS SIMULADA (equivale al Excel)
# ──────────────────────────────────────────────
EMPLEADOS = {
    1001: {"nombre": "Juan Perez",   "dias_disponibles": 15},
    1002: {"nombre": "Maria Gomez",  "dias_disponibles": 8},
    1003: {"nombre": "Carlos Ruiz",  "dias_disponibles": 20},
}

HISTORIAL_PATH = "historial_solicitudes.json"

# ──────────────────────────────────────────────
# MÁQUINA DE ESTADOS
# Cada estado = una tarea del diagrama BPMN
# ──────────────────────────────────────────────
INICIO         = "INICIO"
ESP_LEGAJO     = "ESPERANDO_LEGAJO"
ESP_DIAS       = "ESPERANDO_DIAS"
VALIDANDO      = "VALIDANDO"
APROBADO       = "APROBADO"
RECHAZADO      = "RECHAZADO"
FIN            = "FIN"

# ──────────────────────────────────────────────
# PERSISTENCIA
# ──────────────────────────────────────────────
def cargar_historial():
    if not os.path.exists(HISTORIAL_PATH):
        return []
    with open(HISTORIAL_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_solicitud(registro):
    historial = cargar_historial()
    historial.append(registro)
    with open(HISTORIAL_PATH, "w", encoding="utf-8") as f:
        json.dump(historial, f, ensure_ascii=False, indent=2)

# ──────────────────────────────────────────────
# UTILIDADES DE PRESENTACIÓN
# ──────────────────────────────────────────────
def linea():
    print("-" * 42)

def bot(msg):
    print(f"  BOT > {msg}")

def encabezado():
    linea()
    print("   CHATBOT DE GESTIÓN DE VACACIONES")
    print("          TechCorp S.A.")
    linea()

# ──────────────────────────────────────────────
# FLUJO PRINCIPAL (sigue el BPMN)
# ──────────────────────────────────────────────
def run():
    encabezado()
    bot("Bienvenido/a. Voy a ayudarte a gestionar")
    bot("tu solicitud de vacaciones.")
    bot("Escribi 'salir' en cualquier momento para cancelar.")
    linea()

    estado = INICIO
    legajo = None
    empleado = None
    dias_solicitados = None

    while estado != FIN:

        # ── Estado: pedir legajo ──────────────────
        if estado == INICIO:
            estado = ESP_LEGAJO

        if estado == ESP_LEGAJO:
            bot("Ingresa tu número de legajo:")
            entrada = input("  VOS > ").strip()

            if entrada.lower() == "salir":
                bot("Proceso cancelado. Hasta luego.")
                return

            # Camino infeliz 1: no es número
            if not entrada.isdigit():
                bot("Legajo inválido. Ingresá solo números.")
                continue  # vuelve al mismo estado

            legajo = int(entrada)

            # Camino infeliz 2: legajo no existe
            if legajo not in EMPLEADOS:
                bot(f"El legajo {legajo} no existe en el sistema.")
                bot("Verificá el número e intentá de nuevo.")
                continue  # vuelve al mismo estado

            empleado = EMPLEADOS[legajo]
            bot(f"Bienvenido/a, {empleado['nombre']}.")
            bot(f"Tenés {empleado['dias_disponibles']} días disponibles.")
            estado = ESP_DIAS

        # ── Estado: pedir días ───────────────────
        elif estado == ESP_DIAS:
            bot("¿Cuántos días querés solicitar?")
            entrada = input("  VOS > ").strip()

            if entrada.lower() == "salir":
                bot("Proceso cancelado. Hasta luego.")
                return

            # Camino infeliz 1: no es número
            if not entrada.isdigit():
                bot("Ingresá un número válido de días.")
                continue

            dias_solicitados = int(entrada)

            # Camino infeliz 2: días negativos o cero
            if dias_solicitados <= 0:
                bot("La cantidad de días debe ser mayor a cero.")
                continue

            # Camino infeliz 3: supera el saldo
            if dias_solicitados > empleado["dias_disponibles"]:
                bot(f"No tenés saldo suficiente.")
                bot(f"Solicitaste {dias_solicitados} días pero")
                bot(f"solo tenés {empleado['dias_disponibles']} disponibles.")
                estado = RECHAZADO
            else:
                estado = VALIDANDO

        # ── Estado: validar y aprobar ─────────────
        elif estado == VALIDANDO:
            linea()
            bot("Procesando solicitud...")
            linea()

            # Actualizar saldo (simula escritura a la BD)
            EMPLEADOS[legajo]["dias_disponibles"] -= dias_solicitados
            saldo_restante = EMPLEADOS[legajo]["dias_disponibles"]

            # Registrar en historial
            guardar_solicitud({
                "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "legajo": legajo,
                "nombre": empleado["nombre"],
                "dias_solicitados": dias_solicitados,
                "estado": "APROBADO",
                "saldo_restante": saldo_restante,
            })

            estado = APROBADO

        # ── Estado: aprobado ──────────────────────
        elif estado == APROBADO:
            linea()
            bot("SOLICITUD APROBADA")
            bot(f"Empleado : {empleado['nombre']}")
            bot(f"Dias solicitados : {dias_solicitados}")
            bot(f"Saldo restante   : {EMPLEADOS[legajo]['dias_disponibles']} dias")
            linea()
            estado = FIN

        # ── Estado: rechazado ─────────────────────
        elif estado == RECHAZADO:
            guardar_solicitud({
                "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "legajo": legajo,
                "nombre": empleado["nombre"],
                "dias_solicitados": dias_solicitados,
                "estado": "RECHAZADO",
                "saldo_restante": empleado["dias_disponibles"],
            })
            linea()
            bot("SOLICITUD RECHAZADA")
            bot(f"Empleado : {empleado['nombre']}")
            bot(f"Dias solicitados : {dias_solicitados}")
            bot(f"Saldo disponible : {empleado['dias_disponibles']} dias")
            linea()
            estado = FIN

    bot("Gracias por usar el sistema. Hasta luego.")
    linea()

# ──────────────────────────────────────────────
# PUNTO DE ENTRADA
# ──────────────────────────────────────────────
if __name__ == "__main__":
    run()
