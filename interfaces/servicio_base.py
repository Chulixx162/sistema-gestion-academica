from abc import ABC, abstractmethod
from typing import Generic, List, Optional, TypeVar

T = TypeVar("T")


class ServicioBase(ABC, Generic[T]):
    """Interfaz base para servicios de lógica de negocio en memoria."""

    @abstractmethod
    def registrar(self, entidad: T) -> None:
        """Registra una nueva entidad aplicando las reglas de negocio."""

    @abstractmethod
    def buscar_por_id(self, id_entidad: str) -> Optional[T]:
        """Busca una entidad por su identificador."""

    @abstractmethod
    def obtener_todos(self) -> List[T]:
        """Retorna todas las entidades registradas."""

    @abstractmethod
    def actualizar(self, entidad: T) -> bool:
        """Actualiza los datos de una entidad existente."""

    @abstractmethod
    def eliminar(self, id_entidad: str) -> bool:
        """Elimina una entidad por su identificador."""
