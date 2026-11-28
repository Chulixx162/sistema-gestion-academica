from typing import List, Optional

from interfaces.repositorio_base import RepositorioBase
from interfaces.servicio_base import ServicioBase
from models.profesor import Profesor
from repositories.profesor_repositorio import ProfesorRepositorio


class ProfesorServicio(ServicioBase[Profesor]):
    """Servicio de lógica de negocio para la gestión temporal de profesores."""

    def __init__(self, repositorio: Optional[RepositorioBase[Profesor]] = None) -> None:
        if repositorio is None:
            self.__repositorio: RepositorioBase[Profesor] = ProfesorRepositorio()
        elif isinstance(repositorio, RepositorioBase):
            self.__repositorio = repositorio
        else:
            raise TypeError(
                "El repositorio debe ser una instancia de RepositorioBase."
            )

    def registrar(self, entidad: Profesor) -> None:
        """Registra un nuevo profesor validando unicidad de documento y código."""
        if not isinstance(entidad, Profesor):
            raise TypeError("La entidad debe ser una instancia de Profesor.")

        if self.__repositorio.obtener_por_id(entidad.documento) is not None:
            raise ValueError(
                f"Ya existe un profesor registrado con el documento '{entidad.documento}'."
            )

        for profesor in self.__repositorio.listar_todos():
            if profesor.codigo == entidad.codigo:
                raise ValueError(
                    f"Ya existe un profesor registrado con el código '{entidad.codigo}'."
                )

        self.__repositorio.agregar(entidad)

    def buscar_por_id(self, id_entidad: str) -> Optional[Profesor]:
        """Busca un profesor por su documento de identidad."""
        if not isinstance(id_entidad, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        documento_limpio = id_entidad.strip()
        if not documento_limpio:
            raise ValueError("El documento no puede estar vacío.")
        return self.__repositorio.obtener_por_id(documento_limpio)

    def buscar_por_documento(self, documento: str) -> Optional[Profesor]:
        """Busca y retorna un profesor por su documento de identidad."""
        return self.buscar_por_id(documento)

    def obtener_todos(self) -> List[Profesor]:
        """Retorna la lista de todos los profesores registrados."""
        return self.__repositorio.listar_todos()

    def listar_profesores(self) -> List[Profesor]:
        """Retorna todos los profesores registrados."""
        return self.obtener_todos()

    def actualizar(self, entidad: Profesor) -> bool:
        """Actualiza los datos de un profesor existente."""
        if not isinstance(entidad, Profesor):
            raise TypeError("La entidad debe ser una instancia de Profesor.")

        for profesor in self.__repositorio.listar_todos():
            if (
                profesor.codigo == entidad.codigo
                and profesor.documento != entidad.documento
            ):
                raise ValueError(
                    f"El código '{entidad.codigo}' ya pertenece a otro profesor."
                )

        return self.__repositorio.actualizar(entidad)

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina un profesor por su documento de identidad."""
        if not isinstance(id_entidad, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        documento_limpio = id_entidad.strip()
        if not documento_limpio:
            raise ValueError("El documento no puede estar vacío.")
        return self.__repositorio.eliminar(documento_limpio)
