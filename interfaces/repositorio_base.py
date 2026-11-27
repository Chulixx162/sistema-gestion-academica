from abc import ABC, abstractmethod
from typing import Generic, List, Optional, TypeVar

T = TypeVar("T")


class RepositorioBase(ABC, Generic[T]):
    """Interfaz base para repositorios en memoria."""

    @abstractmethod
    def agregar(self, entidad: T) -> None:
        """Agrega una nueva entidad al repositorio."""

    @abstractmethod
    def obtener_por_id(self, id_entidad: str) -> Optional[T]:
        """Busca y retorna una entidad por su identificador, o None si no existe."""

    @abstractmethod
    def listar_todos(self) -> List[T]:
        """Retorna una lista con todas las entidades almacenadas."""

    @abstractmethod
    def actualizar(self, entidad: T) -> bool:
        """Actualiza una entidad existente. Retorna True si se actualizó."""

    @abstractmethod
    def eliminar(self, id_entidad: str) -> bool:
        """Elimina una entidad por su identificador. Retorna True si se eliminó."""
