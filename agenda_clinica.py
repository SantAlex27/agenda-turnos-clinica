# -*- coding: utf-8 -*-
"""
Carrera: Tecnologías de la Información - UEA
Asignatura: Estructura de Datos (UEA-L-UFB-032)
Práctica #: 01 - Identificación de tipos de datos
Sistema: Agenda de Turnos de Pacientes de una Clínica
"""

import sys


class Paciente:
    """Clase Registro que representa los datos primitivos y compuestos de un Paciente."""

    def __init__(self, cedula: str, nombre: str, apellido: str, edad: int, telefono: str):
        self.cedula = cedula  # String (Dato compuesto/vector de caracteres)
        self.nombre = nombre  # String
        self.apellido = apellido  # String
        self.edad = edad  # Integer (Dato primitivo numérico)
        self.telefono = telefono  # String

    def __str__(self):
        return f"{self.apellido} {self.nombre} (C.I: {self.cedula})"


class Turno:
    """Clase que encapsula el comportamiento y estado de un Turno Médico."""

    def __init__(self, id_turno: int, paciente: Paciente, especialidad: str, doctor: str, fecha: str, hora: str):
        self.id_turno = id_turno  # Integer (Primitivo)
        self.paciente = paciente  # Objeto de la clase Paciente (Registro/Estructura)
        self.especialidad = especialidad  # String
        self.doctor = doctor  # String
        self.fecha = fecha  # String (Formato AAAA-MM-DD)
        self.hora = hora  # String (Formato HH:MM)
        self.estado = "Pendiente"  # String (Pendiente, Atendido, Cancelado)

    def cambiar_estado(self, nuevo_estado: str):
        """Modifica el comportamiento/estado del turno."""
        estados_validos = ["Pendiente", "Atendido", "Cancelado"]
        if nuevo_estado in estados_validos:
            self.estado = nuevo_estado
            return True
        return False


class GestorClinica:
    """Clase Controladora que maneja los vectores (listas) de pacientes y turnos."""

    def __init__(self):
        self.lista_pacientes = []  # Vector lineal para almacenar objetos Paciente
        self.lista_turnos = []  # Vector lineal para almacenar objetos Turno
        self.contador_turnos = 1  # Generador de ID primitivo entero

    def registrar_paciente(self, cedula: str, nombre: str, apellido: str, edad: int, telefono: str):
        # Validar si ya existe el paciente por cédula
        for p in self.lista_pacientes:
            if p.cedula == cedula:
                return False, "El paciente con esta cédula ya está registrado."

        nuevo_paciente = Paciente(cedula, nombre, apellido, edad, telefono)
        self.lista_pacientes.append(nuevo_paciente)
        return True, nuevo_paciente

    def buscar_paciente(self, cedula: str):
        for p in self.lista_pacientes:
            if p.cedula == cedula:
                return p
        return None

    def agendar_turno(self, cedula_paciente: str, especialidad: str, doctor: str, fecha: str, hora: str):
        paciente = self.buscar_paciente(cedula_paciente)
        if not paciente:
            return False, "Paciente no encontrado. Debe registrarlo primero."

        # Validar que el doctor no tenga el mismo turno a la misma hora y fecha (Simulación de matriz de disponibilidad)
        for t in self.lista_turnos:
            if t.doctor == doctor and t.fecha == fecha and t.hora == hora and t.estado == "Pendiente":
                return False, "El doctor ya tiene un turno asignado en esa fecha y hora."

        nuevo_turno = Turno(self.contador_turnos, paciente, especialidad, doctor, fecha, hora)
        self.lista_turnos.append(nuevo_turno)
        self.contador_turnos += 1
        return True, nuevo_turno

    # ==================== SECCIÓN DE REPORTERÍA ====================
    def reporte_todos_los_turnos(self):
        """Visualiza todos los elementos que conforman la estructura de datos."""
        if not self.lista_turnos:
            print("\n[!] No hay turnos registrados en el sistema.")
            return

        print("\n" + "=" * 95)
        print(
            f"{'ID':<5} | {'PACIENTE':<30} | {'ESPECIALIDAD':<15} | {'DOCTOR':<20} | {'FECHA/HORA':<12} | {'ESTADO':<10}")
        print("=" * 95)
        for t in self.lista_turnos:
            nom_paciente = f"{t.paciente.apellido} {t.paciente.nombre}"
            fech_hora = f"{t.fecha} {t.hora}"
            print(
                f"{t.id_turno:<5} | {nom_paciente:<30} | {t.especialidad:<15} | {t.doctor:<20} | {fech_hora:<12} | {t.estado:<10}")
        print("=" * 95)

    def consultar_turnos_por_paciente(self, cedula: str):
        """Consulta específica filtrando por un atributo estructurado."""
        paciente = self.buscar_paciente(cedula)
        if not paciente:
            print("\n[!] El paciente no existe en los registros.")
            return

        encontrados = [t for t in self.lista_turnos if t.paciente.cedula == cedula]
        if not encontrados:
            print(f"\n[-] No hay turnos agendados para el paciente: {paciente}")
            return

        print(f"\nHistorial de Turnos de: {paciente}")
        print("-" * 80)
        for t in encontrados:
            print(
                f"Turno #{t.id_turno} | Especialidad: {t.especialidad} | Doc: {t.doctor} | Fecha: {t.fecha} {t.hora} | Estado: {t.estado}")
        print("-" * 80)


# ==================== INTERFAZ DE CONSOLA ====================
def menu_principal():
    clinica = GestorClinica()

    # Datos quemados/precargados iniciales para demostración rápida de la práctica
    clinica.registrar_paciente("1755443322", "Santiago", "Vaca", 19, "0998887776")
    clinica.registrar_paciente("1711223344", "Abigail", "Mendoza", 19, "0987654321")
    clinica.agendar_turno("1755443322", "Cardiología", "Dr. Andrade", "2026-06-25", "10:00")
    clinica.agendar_turno("1711223344", "Pediatría", "Dra. Cisneros", "2026-06-25", "11:30")

    while True:
        print("\n" + "*" * 45)
        print("  SISTEMA DE GESTIÓN DE TURNOS MÉDICOS - UEA  ")
        print("*" * 45)
        print("1. Registrar Nuevo Paciente")
        print("2. Agendar Turno Médico")
        print("3. Cambiar Estado de un Turno")
        print("4. REPORTES: Ver Todos los Turnos")
        print("5. CONSULTAS: Buscar Turnos de un Paciente")
        print("6. Salir del Sistema")
        print("*" * 45)

        opcion = input("Seleccione una opción (1-6): ").strip()

        if opcion == "1":
            print("\n--- Registro de Paciente ---")
            cedula = input("Cédula de Identidad: ").strip()
            nombre = input("Nombres: ").strip()
            apellido = input("Apellidos: ").strip()
            try:
                edad = int(input("Edad (años): ").strip())
            except ValueError:
                print("[Error] La edad debe ser un número entero.")
                continue
            telefono = input("Teléfono celular: ").strip()

            exito, msg = clinica.registrar_paciente(cedula, nombre, apellido, edad, telefono)
            if exito:
                print(f"[Éxito] Paciente registrado correctamente: {msg}")
            else:
                print(f"[Error] {msg}")

        elif opcion == "2":
            print("\n--- Agendamiento de Turno Médico ---")
            cedula = input("Cédula del Paciente: ").strip()
            print("Especialidades disponibles: Cardiología, Dermatología, Pediatría, Medicina General")
            especialidad = input("Especialidad requerida: ").strip()
            doctor = input("Nombre del Doctor/a: ").strip()
            fecha = input("Fecha del turno (AAAA-MM-DD): ").strip()
            hora = input("Hora del turno (HH:MM): ").strip()

            exito, msg = clinica.agendar_turno(cedula, especialidad, doctor, fecha, hora)
            if exito:
                print(f"[Éxito] Turno #{msg.id_turno} agendado con éxito para el doctor {msg.doctor}.")
            else:
                print(f"[Error] {msg}")

        elif opcion == "3":
            print("\n--- Cambiar Estado del Turno ---")
            try:
                id_t = int(input("Ingrese el ID del turno a modificar: ").strip())
            except ValueError:
                print("[Error] El ID debe ser un número entero.")
                continue

            turno_encontrado = None
            for t in clinica.lista_turnos:
                if t.id_turno == id_t:
                    turno_encontrado = t
                    break

            if not turno_encontrado:
                print("[Error] El ID de turno no existe.")
            else:
                print(f"Turno actual se encuentra: {turno_encontrado.estado}")
                nuevo_est = input("Ingrese nuevo estado (Pendiente / Atendido / Cancelado): ").strip()
                if turno_encontrado.cambiar_estado(nuevo_est):
                    print(f"[Éxito] Estado actualizado a: {turno_encontrado.estado}")
                else:
                    print("[Error] Estado inválido insertado.")

        elif opcion == "4":
            print("\n--- REPORTE GENERAL DE LA ESTRUCTURA DE DATOS (TURNOS) ---")
            clinica.reporte_todos_los_turnos()

        elif opcion == "5":
            print("\n--- CONSULTA FILTRADA POR PACIENTE ---")
            cedula = input("Ingrese la cédula del paciente a consultar: ").strip()
            clinica.consultas_por_paciente = clinica.consultar_turnos_por_paciente(cedula)

        elif opcion == "6":
            print("\nMuchas gracias por usar el software de la UEA. Saliendo...")
            sys.exit()
        else:
            print("[Opcion Inválida] Por favor, intente de nuevo seleccionando del 1 al 6.")


if __name__ == "__main__":
    menu_principal()