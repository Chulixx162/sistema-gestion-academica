from typing import Dict, List, Optional

from interfaces import RepositorioBase
from models import Curso


class CursoRepository(RepositorioBase[Curso]):
    """Repositorio en memoria para la gestión de cursos."""

    def __init__(self) -> None:
        self.__cursos: Dict[str, Curso] = {}

    def agregar(self, entidad: Curso) -> None:
        if not isinstance(entidad, Curso):
            raise TypeError("La entidad debe ser una instancia de Curso.")
        if entidad.codigo in self.__cursos:
            raise ValueError(f"Ya existe un curso registrado con el código '{entidad.codigo}'.")
        self.__cursos[entidad.codigo] = entidad

    def obtener_por_id(self, id_entidad: str) -> Optional[Curso]:
        if not isinstance(id_entidad, str):
            return None
        return self.__cursos.get(id_entidad.strip())

    def listar_todos(self) -> List[Curso]:
        return list(self.__cursos.values())

    def actualizar(self, entidad: Curso) -> bool:
        if not isinstance(entidad, Curso):
            raise TypeError("La entidad debe ser una instancia de Curso.")
        if entidad.codigo not in self.__cursos:
            return False
        self.__cursos[entidad.codigo] = entidad
        return True

    def eliminar(self, id_entidad: str) -> bool:
        if not isinstance(id_entidad, str):
            return False
        codigo = id_entidad.strip()
        if codigo not in self.__cursos:
            return False
        del self.__cursos[codigo]
        return True
