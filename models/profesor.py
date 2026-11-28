from models.persona import Persona


class Profesor(Persona):
    """Clase que representa a un profesor en el sistema académico."""

    def __init__(
        self,
        nombre: str,
        documento: str,
        edad: int,
        profesion: str,
        codigo: str,
        especialidad: str,
    ) -> None:
        super().__init__(nombre, documento, edad)
        self.__profesion: str = ""
        self.__codigo: str = ""
        self.__especialidad: str = ""

        self.profesion = profesion
        self.codigo = codigo
        self.especialidad = especialidad

    @property
    def profesion(self) -> str:
        """Retorna la profesión del profesor."""
        return self.__profesion

    @profesion.setter
    def profesion(self, valor: str) -> None:
        """Valida y asigna la profesión del profesor."""
        if not isinstance(valor, str):
            raise TypeError("La profesión debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("La profesión no puede estar vacía.")
        self.__profesion = valor_limpio

    @property
    def codigo(self) -> str:
        """Retorna el código institucional del profesor."""
        return self.__codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        """Valida y asigna el código institucional del profesor."""
        if not isinstance(valor, str):
            raise TypeError("El código debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("El código no puede estar vacío.")
        self.__codigo = valor_limpio

    @property
    def especialidad(self) -> str:
        """Retorna la especialidad del profesor."""
        return self.__especialidad

    @especialidad.setter
    def especialidad(self, valor: str) -> None:
        """Valida y asigna la especialidad del profesor."""
        if not isinstance(valor, str):
            raise TypeError("La especialidad debe ser una cadena de texto.")
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError("La especialidad no puede estar vacía.")
        self.__especialidad = valor_limpio

    def obtener_rol(self) -> str:
        """Retorna el rol del profesor en el sistema."""
        return "Profesor"

    def mostrar_informacion(self) -> str:
        """Retorna la información completa formateada del profesor."""
        return (
            f"[{self.obtener_rol()}] "
            f"Nombre: {self.nombre} | "
            f"Documento: {self.documento} | "
            f"Edad: {self.edad} | "
            f"Código: {self.codigo} | "
            f"Profesión: {self.profesion} | "
            f"Especialidad: {self.especialidad}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()

    def __repr__(self) -> str:
        return (
            f"Profesor(nombre={self.nombre!r}, documento={self.documento!r}, "
            f"edad={self.edad!r}, profesion={self.profesion!r}, "
            f"codigo={self.codigo!r}, especialidad={self.especialidad!r})"
        )
