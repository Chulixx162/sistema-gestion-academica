from typing import List, Optional

from interfaces import RepositorioBase, ServicioBase
from models import Curso, Persona


class CursoService(ServicioBase[Curso]):
    """Servicio para gestionar la lógica de negocio de cursos en memoria."""

    def __init__(self, repositorio: RepositorioBase[Curso]) -> None:
        self.__repositorio = repositorio

    def registrar(self, entidad: Curso) -> None:
        """Registra un nuevo curso en el sistema."""
        self.__repositorio.agregar(entidad)

    def buscar_por_id(self, id_entidad: str) -> Optional[Curso]:
        """Consulta un curso por su código. Retorna None si no existe."""
        if not isinstance(id_entidad, str) or not id_entidad.strip():
            raise ValueError("El código del curso no puede estar vacío.")
        return self.__repositorio.obtener_por_id(id_entidad)

    def obtener_todos(self) -> List[Curso]:
        """Retorna el listado completo de cursos registrados."""
        return self.__repositorio.listar_todos()

    def actualizar(self, entidad: Curso) -> bool:
        """Actualiza la información de un curso existente."""
        return self.__repositorio.actualizar(entidad)

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina un curso por su código."""
        if not isinstance(id_entidad, str) or not id_entidad.strip():
            raise ValueError("El código del curso no puede estar vacío.")
        return self.__repositorio.eliminar(id_entidad)

    def asignar_profesor(self, codigo_curso: str, profesor: Persona) -> Curso:
        """Asigna un profesor responsable a un curso existente y lo persiste."""
        curso = self.buscar_por_id(codigo_curso)
        if curso is None:
            raise ValueError(f"No se encontró un curso con el código '{codigo_curso}'.")
        curso.asignar_profesor(profesor)
        self.__repositorio.actualizar(curso)
        return curso
