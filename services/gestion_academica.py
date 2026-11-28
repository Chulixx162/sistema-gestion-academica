from datetime import date
from typing import List, Optional, Union

from interfaces import ServicioBase
from models import Aprendiz, Curso, EstadoInscripcion, Inscripcion, Profesor


class GestionAcademica:
    """Fachada principal del sistema académico que coordina los servicios mediante DIP."""

    def __init__(
        self,
        aprendiz_servicio: ServicioBase[Aprendiz],
        profesor_servicio: ServicioBase[Profesor],
        curso_servicio: ServicioBase[Curso],
        inscripcion_servicio: ServicioBase[Inscripcion],
    ) -> None:
        servicios = {
            "aprendiz_servicio": aprendiz_servicio,
            "profesor_servicio": profesor_servicio,
            "curso_servicio": curso_servicio,
            "inscripcion_servicio": inscripcion_servicio,
        }
        for nombre, servicio in servicios.items():
            if not isinstance(servicio, ServicioBase):
                raise TypeError(f"'{nombre}' debe ser una instancia de ServicioBase.")

        self.__aprendiz_servicio = aprendiz_servicio
        self.__profesor_servicio = profesor_servicio
        self.__curso_servicio = curso_servicio
        self.__inscripcion_servicio = inscripcion_servicio

    # --- Gestión de Aprendices ---

    def registrar_aprendiz(self, aprendiz: Aprendiz) -> None:
        """Registra un nuevo aprendiz en el sistema."""
        self.__aprendiz_servicio.registrar(aprendiz)

    def buscar_aprendiz(self, documento: str) -> Optional[Aprendiz]:
        """Consulta un aprendiz por su número de documento."""
        return self.__aprendiz_servicio.buscar_por_id(documento)

    def listar_aprendices(self) -> List[Aprendiz]:
        """Retorna todos los aprendices registrados."""
        return self.__aprendiz_servicio.obtener_todos()

    def actualizar_aprendiz(self, aprendiz: Aprendiz) -> bool:
        """Actualiza los datos de un aprendiz existente."""
        return self.__aprendiz_servicio.actualizar(aprendiz)

    def eliminar_aprendiz(self, documento: str) -> bool:
        """Elimina un aprendiz por su documento."""
        return self.__aprendiz_servicio.eliminar(documento)

    # --- Gestión de Profesores ---

    def registrar_profesor(self, profesor: Profesor) -> None:
        """Registra un nuevo profesor en el sistema."""
        self.__profesor_servicio.registrar(profesor)

    def buscar_profesor(self, documento: str) -> Optional[Profesor]:
        """Consulta un profesor por su número de documento."""
        return self.__profesor_servicio.buscar_por_id(documento)

    def listar_profesores(self) -> List[Profesor]:
        """Retorna todos los profesores registrados."""
        return self.__profesor_servicio.obtener_todos()

    def actualizar_profesor(self, profesor: Profesor) -> bool:
        """Actualiza los datos de un profesor existente."""
        return self.__profesor_servicio.actualizar(profesor)

    def eliminar_profesor(self, documento: str) -> bool:
        """Elimina un profesor por su documento."""
        return self.__profesor_servicio.eliminar(documento)

    # --- Gestión de Cursos ---

    def registrar_curso(self, curso: Curso) -> None:
        """Registra un nuevo curso en el sistema."""
        self.__curso_servicio.registrar(curso)

    def buscar_curso(self, codigo: str) -> Optional[Curso]:
        """Consulta un curso por su código."""
        return self.__curso_servicio.buscar_por_id(codigo)

    def listar_cursos(self) -> List[Curso]:
        """Retorna todos los cursos registrados."""
        return self.__curso_servicio.obtener_todos()

    def actualizar_curso(self, curso: Curso) -> bool:
        """Actualiza los datos de un curso existente."""
        return self.__curso_servicio.actualizar(curso)

    def eliminar_curso(self, codigo: str) -> bool:
        """Elimina un curso por su código."""
        return self.__curso_servicio.eliminar(codigo)

    def asignar_profesor_a_curso(self, codigo_curso: str, documento_profesor: str) -> Curso:
        """Asigna un profesor registrado como responsable de un curso existente."""
        curso = self.__curso_servicio.buscar_por_id(codigo_curso)
        if curso is None:
            raise ValueError(f"No existe un curso con el código '{codigo_curso}'.")

        profesor = self.__profesor_servicio.buscar_por_id(documento_profesor)
        if profesor is None:
            raise ValueError(f"No existe un profesor con el documento '{documento_profesor}'.")

        curso.asignar_profesor(profesor)
        self.__curso_servicio.actualizar(curso)
        return curso

    # --- Gestión de Inscripciones ---

    def inscribir_aprendiz(
        self,
        documento_aprendiz: str,
        codigo_curso: str,
        fecha: Optional[date] = None,
        estado: Union[EstadoInscripcion, str] = EstadoInscripcion.ACTIVA,
    ) -> Inscripcion:
        """Inscribe un aprendiz registrado en un curso registrado, validando duplicados."""
        aprendiz = self.__aprendiz_servicio.buscar_por_id(documento_aprendiz)
        if aprendiz is None:
            raise ValueError(f"No existe un aprendiz con el documento '{documento_aprendiz}'.")

        curso = self.__curso_servicio.buscar_por_id(codigo_curso)
        if curso is None:
            raise ValueError(f"No existe un curso con el código '{codigo_curso}'.")

        inscripcion = Inscripcion(aprendiz=aprendiz, curso=curso, fecha=fecha, estado=estado)
        self.__inscripcion_servicio.registrar(inscripcion)
        return inscripcion

    def listar_inscripciones(self) -> List[Inscripcion]:
        """Retorna todas las inscripciones registradas."""
        return self.__inscripcion_servicio.obtener_todos()

    def consultar_cursos_por_aprendiz(self, documento_aprendiz: str) -> List[Curso]:
        """Retorna los cursos en los que está inscrito un aprendiz."""
        aprendiz = self.__aprendiz_servicio.buscar_por_id(documento_aprendiz)
        if aprendiz is None:
            raise ValueError(f"No existe un aprendiz con el documento '{documento_aprendiz}'.")
        return [
            inscripcion.curso
            for inscripcion in self.__inscripcion_servicio.obtener_todos()
            if inscripcion.aprendiz.documento == aprendiz.documento
        ]

    def consultar_aprendices_por_curso(self, codigo_curso: str) -> List[Aprendiz]:
        """Retorna los aprendices inscritos en un curso específico."""
        curso = self.__curso_servicio.buscar_por_id(codigo_curso)
        if curso is None:
            raise ValueError(f"No existe un curso con el código '{codigo_curso}'.")
        return [
            inscripcion.aprendiz
            for inscripcion in self.__inscripcion_servicio.obtener_todos()
            if inscripcion.curso.codigo == curso.codigo
        ]

    def cambiar_estado_inscripcion(
        self,
        documento_aprendiz: str,
        codigo_curso: str,
        nuevo_estado: Union[EstadoInscripcion, str],
    ) -> Inscripcion:
        """Actualiza el estado de una inscripción existente."""
        if not isinstance(documento_aprendiz, str) or not documento_aprendiz.strip():
            raise ValueError("El documento del aprendiz no puede estar vacío.")
        if not isinstance(codigo_curso, str) or not codigo_curso.strip():
            raise ValueError("El código del curso no puede estar vacío.")

        id_inscripcion = f"{documento_aprendiz.strip()}_{codigo_curso.strip()}"
        inscripcion = self.__inscripcion_servicio.buscar_por_id(id_inscripcion)
        if inscripcion is None:
            raise ValueError("No se encontró la inscripción especificada.")

        inscripcion.estado = nuevo_estado
        self.__inscripcion_servicio.actualizar(inscripcion)
        return inscripcion

    def eliminar_inscripcion(self, documento_aprendiz: str, codigo_curso: str) -> bool:
        """Elimina una inscripción existente por documento del aprendiz y código del curso."""
        if not isinstance(documento_aprendiz, str) or not documento_aprendiz.strip():
            raise ValueError("El documento del aprendiz no puede estar vacío.")
        if not isinstance(codigo_curso, str) or not codigo_curso.strip():
            raise ValueError("El código del curso no puede estar vacío.")

        id_inscripcion = f"{documento_aprendiz.strip()}_{codigo_curso.strip()}"
        return self.__inscripcion_servicio.eliminar(id_inscripcion)
