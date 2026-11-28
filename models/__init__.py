from .aprendiz import Aprendiz
from .calificacion import Calificacion, InscripcionProtocol
from .curso import Curso
from .inscripcion import EstadoInscripcion, Inscripcion
from .modalidad import FormacionComplementaria, FormacionTitulada, Modalidad
from .persona import Persona
from .profesor import Profesor

__all__ = [
    "Aprendiz",
    "Calificacion",
    "Curso",
    "EstadoInscripcion",
    "FormacionComplementaria",
    "FormacionTitulada",
    "InscripcionProtocol",
    "Inscripcion",
    "Modalidad",
    "Persona",
    "Profesor",
]
