from datetime import date
from typing import List, Optional, Union

from interfaces import RepositorioBase, ServicioBase
from models import Aprendiz, Curso, EstadoInscripcion, Inscripcion
from repositories import InscripcionRepositorio


class InscripcionServicio(ServicioBase[Inscripcion]):
    """Servicio para gestionar inscripciones, validación de duplicados y consultas."""

    def __init__(self, repositorio: Optional[RepositorioBase[Inscripcion]] = None) -> None:
        if repositorio is None:
            self.__repositorio: RepositorioBase[Inscripcion] = InscripcionRepositorio()
        elif isinstance(repositorio, RepositorioBase):
            self.__repositorio = repositorio
        else:
            raise TypeError("El repositorio debe ser una instancia de RepositorioBase.")

    def registrar(self, entidad: Inscripcion) -> None:
        """Registra una nueva inscripción bloqueando duplicados del mismo aprendiz en el mismo curso."""
        if not isinstance(entidad, Inscripcion):
            raise TypeError("La entidad debe ser una instancia de Inscripcion.")

        for existente in self.__repositorio.listar_todos():
            if (
                existente.aprendiz.documento == entidad.aprendiz.documento
                and existente.curso.codigo == entidad.curso.codigo
            ):
                raise ValueError(
                    f"El aprendiz '{entidad.aprendiz.nombre}' ({entidad.aprendiz.documento}) "
                    f"ya está inscrito en el curso '{entidad.curso.nombre}' ({entidad.curso.codigo})."
                )

        self.__repositorio.agregar(entidad)

    def inscribir(
        self,
        aprendiz: Aprendiz,
        curso: Curso,
        fecha: Optional[date] = None,
        estado: Union[EstadoInscripcion, str] = EstadoInscripcion.ACTIVA,
    ) -> Inscripcion:
        """Crea y registra una inscripción para un aprendiz en un curso."""
        inscripcion = Inscripcion(aprendiz=aprendiz, curso=curso, fecha=fecha, estado=estado)
        self.registrar(inscripcion)
        return inscripcion

    def buscar_por_id(self, id_entidad: str) -> Optional[Inscripcion]:
        """Consulta una inscripción por su identificador compuesto."""
        if not isinstance(id_entidad, str) or not id_entidad.strip():
            raise ValueError("El identificador de la inscripción no puede estar vacío.")
        return self.__repositorio.obtener_por_id(id_entidad)

    def obtener_todos(self) -> List[Inscripcion]:
        """Retorna todas las inscripciones registradas."""
        return self.__repositorio.listar_todos()

    def actualizar(self, entidad: Inscripcion) -> bool:
        """Actualiza los datos de una inscripción existente."""
        if not isinstance(entidad, Inscripcion):
            raise TypeError("La entidad debe ser una instancia de Inscripcion.")
        return self.__repositorio.actualizar(entidad)

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina una inscripción por su identificador compuesto."""
        if not isinstance(id_entidad, str) or not id_entidad.strip():
            raise ValueError("El identificador de la inscripción no puede estar vacío.")
        return self.__repositorio.eliminar(id_entidad)

    def consultar_cursos_por_aprendiz(self, documento_aprendiz: str) -> List[Curso]:
        """Retorna la lista de cursos en los que está inscrito un aprendiz."""
        if not isinstance(documento_aprendiz, str) or not documento_aprendiz.strip():
            raise ValueError("El documento del aprendiz no puede estar vacío.")
        documento = documento_aprendiz.strip()
        return [
            inscripcion.curso
            for inscripcion in self.__repositorio.listar_todos()
            if inscripcion.aprendiz.documento == documento
        ]

    def consultar_aprendices_por_curso(self, codigo_curso: str) -> List[Aprendiz]:
        """Retorna la lista de aprendices inscritos en un curso específico."""
        if not isinstance(codigo_curso, str) or not codigo_curso.strip():
            raise ValueError("El código del curso no puede estar vacío.")
        codigo = codigo_curso.strip()
        return [
            inscripcion.aprendiz
            for inscripcion in self.__repositorio.listar_todos()
            if inscripcion.curso.codigo == codigo
        ]
