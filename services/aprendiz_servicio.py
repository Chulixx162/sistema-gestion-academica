from typing import List, Optional

from interfaces.repositorio_base import RepositorioBase
from interfaces.servicio_base import ServicioBase
from models.aprendiz import Aprendiz
from repositories.aprendiz_repositorio import AprendizRepositorio


class AprendizServicio(ServicioBase[Aprendiz]):
    """Servicio de lógica de negocio para la gestión temporal de aprendices."""

    def __init__(self, repositorio: Optional[RepositorioBase[Aprendiz]] = None) -> None:
        if repositorio is None:
            self.__repositorio: RepositorioBase[Aprendiz] = AprendizRepositorio()
        elif isinstance(repositorio, RepositorioBase):
            self.__repositorio = repositorio
        else:
            raise TypeError(
                "El repositorio debe ser una instancia de RepositorioBase."
            )

    def registrar(self, entidad: Aprendiz) -> None:
        """Registra un nuevo aprendiz validando unicidad de documento y correo."""
        if not isinstance(entidad, Aprendiz):
            raise TypeError("La entidad debe ser una instancia de Aprendiz.")

        if self.__repositorio.obtener_por_id(entidad.documento) is not None:
            raise ValueError(
                f"Ya existe un aprendiz registrado con el documento '{entidad.documento}'."
            )

        correo_normalizado = entidad.correo.lower()
        for aprendiz in self.__repositorio.listar_todos():
            if aprendiz.correo.lower() == correo_normalizado:
                raise ValueError(
                    f"Ya existe un aprendiz registrado con el correo '{entidad.correo}'."
                )

        self.__repositorio.agregar(entidad)

    def buscar_por_id(self, id_entidad: str) -> Optional[Aprendiz]:
        """Busca un aprendiz por su documento de identidad."""
        if not isinstance(id_entidad, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        documento_limpio = id_entidad.strip()
        if not documento_limpio:
            raise ValueError("El documento no puede estar vacío.")
        return self.__repositorio.obtener_por_id(documento_limpio)

    def buscar_por_documento(self, documento: str) -> Optional[Aprendiz]:
        """Busca y retorna un aprendiz por su documento de identidad."""
        return self.buscar_por_id(documento)

    def obtener_todos(self) -> List[Aprendiz]:
        """Retorna la lista de todos los aprendices registrados."""
        return self.__repositorio.listar_todos()

    def listar_aprendices(self) -> List[Aprendiz]:
        """Retorna todos los aprendices registrados."""
        return self.obtener_todos()

    def actualizar(self, entidad: Aprendiz) -> bool:
        """Actualiza los datos de un aprendiz existente."""
        if not isinstance(entidad, Aprendiz):
            raise TypeError("La entidad debe ser una instancia de Aprendiz.")

        correo_normalizado = entidad.correo.lower()
        for aprendiz in self.__repositorio.listar_todos():
            if (
                aprendiz.correo.lower() == correo_normalizado
                and aprendiz.documento != entidad.documento
            ):
                raise ValueError(
                    f"El correo '{entidad.correo}' ya pertenece a otro aprendiz."
                )

        return self.__repositorio.actualizar(entidad)

    def eliminar(self, id_entidad: str) -> bool:
        """Elimina un aprendiz por su documento de identidad."""
        if not isinstance(id_entidad, str):
            raise TypeError("El documento debe ser una cadena de texto.")
        documento_limpio = id_entidad.strip()
        if not documento_limpio:
            raise ValueError("El documento no puede estar vacío.")
        return self.__repositorio.eliminar(documento_limpio)
