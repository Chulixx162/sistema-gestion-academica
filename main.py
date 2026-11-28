from datetime import date, datetime
from typing import Callable, Optional

from models import (
    Aprendiz,
    Curso,
    EstadoInscripcion,
    FormacionComplementaria,
    FormacionTitulada,
    Modalidad,
    Profesor,
)
from repositories import (
    AprendizRepositorio,
    CursoRepository,
    InscripcionRepositorio,
    ProfesorRepositorio,
)
from services import (
    AprendizServicio,
    CursoService,
    GestionAcademica,
    InscripcionServicio,
    ProfesorServicio,
)


def crear_gestion_academica() -> GestionAcademica:
    """Construye e inyecta repositorios y servicios en GestionAcademica."""
    aprendiz_repo = AprendizRepositorio()
    profesor_repo = ProfesorRepositorio()
    curso_repo = CursoRepository()
    inscripcion_repo = InscripcionRepositorio()

    return GestionAcademica(
        aprendiz_servicio=AprendizServicio(aprendiz_repo),
        profesor_servicio=ProfesorServicio(profesor_repo),
        curso_servicio=CursoService(curso_repo),
        inscripcion_servicio=InscripcionServicio(inscripcion_repo),
    )


def leer_texto(mensaje: str, permitir_vacio: bool = False) -> str:
    """Solicita una cadena de texto validando que no esté vacía si es requerida."""
    while True:
        valor = input(mensaje).strip()
        if valor or permitir_vacio:
            return valor
        print("[Error] Este campo no puede estar vacío. Intenta nuevamente.")


def leer_entero(mensaje: str) -> int:
    """Solicita un número entero válido por consola."""
    while True:
        entrada = input(mensaje).strip()
        try:
            return int(entrada)
        except ValueError:
            print("[Error] Debes ingresar un número entero válido.")


def leer_fecha_opcional(mensaje: str) -> Optional[date]:
    """Solicita una fecha en formato YYYY-MM-DD o vacío para usar la fecha actual."""
    while True:
        entrada = input(mensaje).strip()
        if not entrada:
            return None
        try:
            return datetime.strptime(entrada, "%Y-%m-%d").date()
        except ValueError:
            print("[Error] Formato inválido. Usa YYYY-MM-DD (ejemplo: 2026-11-27).")


def seleccionar_modalidad() -> Modalidad:
    """Permite elegir la modalidad de un curso por consola."""
    while True:
        print("\nModalidad del curso:")
        print("1. Formación Titulada")
        print("2. Formación Complementaria")
        opcion = input("Selecciona una opción (1-2): ").strip()
        if opcion == "1":
            nivel = leer_texto("Nivel (Enter para 'Tecnólogo'): ", permitir_vacio=True)
            return FormacionTitulada(nivel=nivel or "Tecnólogo")
        if opcion == "2":
            certificacion = leer_texto(
                "Certificación (Enter para 'Certificado de aprobación'): ",
                permitir_vacio=True,
            )
            return FormacionComplementaria(
                certificacion=certificacion or "Certificado de aprobación"
            )
        print("[Error] Opción inválida. Elige 1 o 2.")


def seleccionar_estado_inscripcion() -> EstadoInscripcion:
    """Permite seleccionar un estado de inscripción válido."""
    estados = list(EstadoInscripcion)
    while True:
        print("\nEstados disponibles:")
        for indice, estado in enumerate(estados, start=1):
            print(f"{indice}. {estado.value}")
        opcion = leer_entero(f"Selecciona un estado (1-{len(estados)}): ")
        if 1 <= opcion <= len(estados):
            return estados[opcion - 1]
        print("[Error] Selección fuera de rango.")


def ejecutar_accion(accion: Callable[[], None]) -> None:
    """Ejecuta una acción del menú capturando errores de validación sin cerrar el programa."""
    try:
        accion()
    except (ValueError, TypeError) as error:
        print(f"\n[Error] {error}")


# --- Operaciones de Aprendices ---


def menu_aprendices(gestion: GestionAcademica) -> None:
    while True:
        print("\n--- GESTIÓN DE APRENDICES ---")
        print("1. Registrar aprendiz")
        print("2. Consultar aprendiz por documento")
        print("3. Listar aprendices")
        print("4. Actualizar aprendiz")
        print("5. Eliminar aprendiz")
        print("0. Volver al menú principal")

        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            def registrar() -> None:
                nombre = leer_texto("Nombre: ")
                documento = leer_texto("Documento: ")
                edad = leer_entero("Edad: ")
                correo = leer_texto("Correo: ")
                telefono = leer_texto("Teléfono: ")
                direccion = leer_texto("Dirección: ")
                aprendiz = Aprendiz(nombre, documento, edad, correo, telefono, direccion)
                gestion.registrar_aprendiz(aprendiz)
                print("\n[OK] Aprendiz registrado correctamente.")

            ejecutar_accion(registrar)
        elif opcion == "2":
            def consultar() -> None:
                documento = leer_texto("Documento del aprendiz: ")
                aprendiz = gestion.buscar_aprendiz(documento)
                if aprendiz is None:
                    print("\n[Info] No se encontró ningún aprendiz con ese documento.")
                else:
                    print(f"\n{aprendiz.mostrar_informacion()}")

            ejecutar_accion(consultar)
        elif opcion == "3":
            aprendices = gestion.listar_aprendices()
            if not aprendices:
                print("\n[Info] No hay aprendices registrados.")
            else:
                print("\nListado de aprendices:")
                for aprendiz in aprendices:
                    print(f" - {aprendiz.mostrar_informacion()}")
        elif opcion == "4":
            def actualizar() -> None:
                documento = leer_texto("Documento del aprendiz a actualizar: ")
                actual = gestion.buscar_aprendiz(documento)
                if actual is None:
                    print("\n[Info] No existe un aprendiz con ese documento.")
                    return
                print("Deja el campo vacío para mantener el valor actual.")
                nombre = leer_texto(f"Nombre [{actual.nombre}]: ", permitir_vacio=True) or actual.nombre
                edad_str = leer_texto(f"Edad [{actual.edad}]: ", permitir_vacio=True)
                edad = int(edad_str) if edad_str else actual.edad
                correo = leer_texto(f"Correo [{actual.correo}]: ", permitir_vacio=True) or actual.correo
                telefono = leer_texto(f"Teléfono [{actual.telefono}]: ", permitir_vacio=True) or actual.telefono
                direccion = leer_texto(f"Dirección [{actual.direccion}]: ", permitir_vacio=True) or actual.direccion
                actualizado = Aprendiz(nombre, actual.documento, edad, correo, telefono, direccion)
                gestion.actualizar_aprendiz(actualizado)
                print("\n[OK] Aprendiz actualizado correctamente.")

            ejecutar_accion(actualizar)
        elif opcion == "5":
            def eliminar() -> None:
                documento = leer_texto("Documento del aprendiz a eliminar: ")
                if gestion.eliminar_aprendiz(documento):
                    print("\n[OK] Aprendiz eliminado correctamente.")
                else:
                    print("\n[Info] No se encontró ningún aprendiz con ese documento.")

            ejecutar_accion(eliminar)
        elif opcion == "0":
            break
        else:
            print("[Error] Opción inválida. Intenta nuevamente.")


# --- Operaciones de Profesores ---


def menu_profesores(gestion: GestionAcademica) -> None:
    while True:
        print("\n--- GESTIÓN DE PROFESORES ---")
        print("1. Registrar profesor")
        print("2. Consultar profesor por documento")
        print("3. Listar profesores")
        print("4. Actualizar profesor")
        print("5. Eliminar profesor")
        print("0. Volver al menú principal")

        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            def registrar() -> None:
                nombre = leer_texto("Nombre: ")
                documento = leer_texto("Documento: ")
                edad = leer_entero("Edad: ")
                profesion = leer_texto("Profesión: ")
                codigo = leer_texto("Código institucional: ")
                especialidad = leer_texto("Especialidad: ")
                profesor = Profesor(nombre, documento, edad, profesion, codigo, especialidad)
                gestion.registrar_profesor(profesor)
                print("\n[OK] Profesor registrado correctamente.")

            ejecutar_accion(registrar)
        elif opcion == "2":
            def consultar() -> None:
                documento = leer_texto("Documento del profesor: ")
                profesor = gestion.buscar_profesor(documento)
                if profesor is None:
                    print("\n[Info] No se encontró ningún profesor con ese documento.")
                else:
                    print(f"\n{profesor.mostrar_informacion()}")

            ejecutar_accion(consultar)
        elif opcion == "3":
            profesores = gestion.listar_profesores()
            if not profesores:
                print("\n[Info] No hay profesores registrados.")
            else:
                print("\nListado de profesores:")
                for profesor in profesores:
                    print(f" - {profesor.mostrar_informacion()}")
        elif opcion == "4":
            def actualizar() -> None:
                documento = leer_texto("Documento del profesor a actualizar: ")
                actual = gestion.buscar_profesor(documento)
                if actual is None:
                    print("\n[Info] No existe un profesor con ese documento.")
                    return
                print("Deja el campo vacío para mantener el valor actual.")
                nombre = leer_texto(f"Nombre [{actual.nombre}]: ", permitir_vacio=True) or actual.nombre
                edad_str = leer_texto(f"Edad [{actual.edad}]: ", permitir_vacio=True)
                edad = int(edad_str) if edad_str else actual.edad
                profesion = leer_texto(f"Profesión [{actual.profesion}]: ", permitir_vacio=True) or actual.profesion
                codigo = leer_texto(f"Código [{actual.codigo}]: ", permitir_vacio=True) or actual.codigo
                especialidad = (
                    leer_texto(f"Especialidad [{actual.especialidad}]: ", permitir_vacio=True)
                    or actual.especialidad
                )
                actualizado = Profesor(nombre, actual.documento, edad, profesion, codigo, especialidad)
                gestion.actualizar_profesor(actualizado)
                print("\n[OK] Profesor actualizado correctamente.")

            ejecutar_accion(actualizar)
        elif opcion == "5":
            def eliminar() -> None:
                documento = leer_texto("Documento del profesor a eliminar: ")
                if gestion.eliminar_profesor(documento):
                    print("\n[OK] Profesor eliminado correctamente.")
                else:
                    print("\n[Info] No se encontró ningún profesor con ese documento.")

            ejecutar_accion(eliminar)
        elif opcion == "0":
            break
        else:
            print("[Error] Opción inválida. Intenta nuevamente.")


# --- Operaciones de Cursos ---


def menu_cursos(gestion: GestionAcademica) -> None:
    while True:
        print("\n--- GESTIÓN DE CURSOS ---")
        print("1. Registrar curso")
        print("2. Consultar curso por código")
        print("3. Listar cursos")
        print("4. Asignar profesor responsable a un curso")
        print("5. Actualizar curso")
        print("6. Eliminar curso")
        print("0. Volver al menú principal")

        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            def registrar() -> None:
                codigo = leer_texto("Código del curso: ")
                nombre = leer_texto("Nombre del curso: ")
                descripcion = leer_texto("Descripción: ")
                duracion = leer_entero("Duración en horas: ")
                modalidad = seleccionar_modalidad()
                curso = Curso(codigo, nombre, descripcion, duracion, modalidad)
                gestion.registrar_curso(curso)
                print("\n[OK] Curso registrado correctamente.")

            ejecutar_accion(registrar)
        elif opcion == "2":
            def consultar() -> None:
                codigo = leer_texto("Código del curso: ")
                curso = gestion.buscar_curso(codigo)
                if curso is None:
                    print("\n[Info] No se encontró ningún curso con ese código.")
                else:
                    print(f"\n{curso.mostrar_informacion()}")

            ejecutar_accion(consultar)
        elif opcion == "3":
            cursos = gestion.listar_cursos()
            if not cursos:
                print("\n[Info] No hay cursos registrados.")
            else:
                print("\nListado de cursos:")
                for curso in cursos:
                    print(f" - {curso.mostrar_informacion()}")
        elif opcion == "4":
            def asignar() -> None:
                codigo = leer_texto("Código del curso: ")
                documento = leer_texto("Documento del profesor responsable: ")
                curso = gestion.asignar_profesor_a_curso(codigo, documento)
                print(f"\n[OK] Profesor asignado: {curso.mostrar_informacion()}")

            ejecutar_accion(asignar)
        elif opcion == "5":
            def actualizar() -> None:
                codigo = leer_texto("Código del curso a actualizar: ")
                actual = gestion.buscar_curso(codigo)
                if actual is None:
                    print("\n[Info] No existe un curso con ese código.")
                    return
                print("Deja el campo vacío para mantener el valor actual.")
                nombre = leer_texto(f"Nombre [{actual.nombre}]: ", permitir_vacio=True) or actual.nombre
                descripcion = (
                    leer_texto(f"Descripción [{actual.descripcion}]: ", permitir_vacio=True)
                    or actual.descripcion
                )
                duracion_str = leer_texto(f"Duración en horas [{actual.duracion_horas}]: ", permitir_vacio=True)
                duracion = int(duracion_str) if duracion_str else actual.duracion_horas
                cambiar_mod = leer_texto("¿Cambiar modalidad? (s/N): ", permitir_vacio=True).lower()
                modalidad = seleccionar_modalidad() if cambiar_mod == "s" else actual.modalidad
                actualizado = Curso(
                    actual.codigo,
                    nombre,
                    descripcion,
                    duracion,
                    modalidad,
                    actual.profesor_responsable,
                )
                gestion.actualizar_curso(actualizado)
                print("\n[OK] Curso actualizado correctamente.")

            ejecutar_accion(actualizar)
        elif opcion == "6":
            def eliminar() -> None:
                codigo = leer_texto("Código del curso a eliminar: ")
                if gestion.eliminar_curso(codigo):
                    print("\n[OK] Curso eliminado correctamente.")
                else:
                    print("\n[Info] No se encontró ningún curso con ese código.")

            ejecutar_accion(eliminar)
        elif opcion == "0":
            break
        else:
            print("[Error] Opción inválida. Intenta nuevamente.")


# --- Operaciones de Inscripciones ---


def menu_inscripciones(gestion: GestionAcademica) -> None:
    while True:
        print("\n--- GESTIÓN DE INSCRIPCIONES ---")
        print("1. Inscribir aprendiz en un curso")
        print("2. Listar todas las inscripciones")
        print("3. Consultar cursos por aprendiz")
        print("4. Consultar aprendices inscritos por curso")
        print("5. Cambiar estado de inscripción")
        print("6. Eliminar inscripción")
        print("0. Volver al menú principal")

        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            def inscribir() -> None:
                documento = leer_texto("Documento del aprendiz: ")
                codigo = leer_texto("Código del curso: ")
                fecha = leer_fecha_opcional("Fecha (YYYY-MM-DD, Enter para hoy): ")
                inscripcion = gestion.inscribir_aprendiz(documento, codigo, fecha=fecha)
                print(f"\n[OK] {inscripcion.mostrar_informacion()}")

            ejecutar_accion(inscribir)
        elif opcion == "2":
            inscripciones = gestion.listar_inscripciones()
            if not inscripciones:
                print("\n[Info] No hay inscripciones registradas.")
            else:
                print("\nListado de inscripciones:")
                for inscripcion in inscripciones:
                    print(f" - {inscripcion.mostrar_informacion()}")
        elif opcion == "3":
            def cursos_por_aprendiz() -> None:
                documento = leer_texto("Documento del aprendiz: ")
                cursos = gestion.consultar_cursos_por_aprendiz(documento)
                if not cursos:
                    print("\n[Info] El aprendiz no tiene cursos inscritos.")
                else:
                    print("\nCursos inscritos:")
                    for curso in cursos:
                        print(f" - {curso.mostrar_informacion()}")

            ejecutar_accion(cursos_por_aprendiz)
        elif opcion == "4":
            def aprendices_por_curso() -> None:
                codigo = leer_texto("Código del curso: ")
                aprendices = gestion.consultar_aprendices_por_curso(codigo)
                if not aprendices:
                    print("\n[Info] El curso no tiene aprendices inscritos.")
                else:
                    print("\nAprendices inscritos:")
                    for aprendiz in aprendices:
                        print(f" - {aprendiz.mostrar_informacion()}")

            ejecutar_accion(aprendices_por_curso)
        elif opcion == "5":
            def cambiar_estado() -> None:
                documento = leer_texto("Documento del aprendiz: ")
                codigo = leer_texto("Código del curso: ")
                nuevo_estado = seleccionar_estado_inscripcion()
                inscripcion = gestion.cambiar_estado_inscripcion(documento, codigo, nuevo_estado)
                print(f"\n[OK] Estado actualizado: {inscripcion.mostrar_informacion()}")

            ejecutar_accion(cambiar_estado)
        elif opcion == "6":
            def eliminar() -> None:
                documento = leer_texto("Documento del aprendiz: ")
                codigo = leer_texto("Código del curso: ")
                if gestion.eliminar_inscripcion(documento, codigo):
                    print("\n[OK] Inscripción eliminada correctamente.")
                else:
                    print("\n[Info] No se encontró la inscripción especificada.")

            ejecutar_accion(eliminar)
        elif opcion == "0":
            break
        else:
            print("[Error] Opción inválida. Intenta nuevamente.")


def main() -> None:
    gestion = crear_gestion_academica()

    while True:
        try:
            print("\n=========================================")
            print("   SISTEMA DE GESTIÓN ACADÉMICA")
            print("=========================================")
            print("1. Gestión de Aprendices")
            print("2. Gestión de Profesores")
            print("3. Gestión de Cursos")
            print("4. Gestión de Inscripciones")
            print("0. Salir")

            opcion = input("Selecciona una opción: ").strip()
            if opcion == "1":
                menu_aprendices(gestion)
            elif opcion == "2":
                menu_profesores(gestion)
            elif opcion == "3":
                menu_cursos(gestion)
            elif opcion == "4":
                menu_inscripciones(gestion)
            elif opcion == "0":
                print("\nSaliendo del sistema. ¡Hasta luego!")
                break
            else:
                print("[Error] Opción inválida. Selecciona un número entre 0 y 4.")
        except (KeyboardInterrupt, EOFError):
            print("\n\nInterrupción detectada. Cerrando el sistema de forma segura.")
            break


if __name__ == "__main__":
    main()
