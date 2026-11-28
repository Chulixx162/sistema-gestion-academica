from typing import Any, Dict, List, Optional

from interfaces.repositorio_base import RepositorioBase
from models.aprendiz import Aprendiz
from models.calificacion import Calificacion, InscripcionProtocol
from models.curso import Curso
from models.profesor import Profesor


class ConsultasProfesorServicio:
    """Servicio de consultas académicas para profesores: cursos, aprendices, promedios e informes."""

    def __init__(
        self,
        curso_repositorio: RepositorioBase[Curso],
        calificacion_repositorio: RepositorioBase[Calificacion],
        profesor_repositorio: Optional[RepositorioBase[Profesor]] = None,
        inscripcion_repositorio: Optional[RepositorioBase[Any]] = None,
    ) -> None:
        if not isinstance(curso_repositorio, RepositorioBase):
            raise TypeError(
                "El repositorio de cursos debe ser una instancia de RepositorioBase."
            )
        if not isinstance(calificacion_repositorio, RepositorioBase):
            raise TypeError(
                "El repositorio de calificaciones debe ser una instancia de RepositorioBase."
            )
        if profesor_repositorio is not None and not isinstance(
            profesor_repositorio, RepositorioBase
        ):
            raise TypeError(
                "El repositorio de profesores debe ser una instancia de RepositorioBase."
            )
        if inscripcion_repositorio is not None and not isinstance(
            inscripcion_repositorio, RepositorioBase
        ):
            raise TypeError(
                "El repositorio de inscripciones debe ser una instancia de RepositorioBase."
            )

        self.__curso_repositorio = curso_repositorio
        self.__calificacion_repositorio = calificacion_repositorio
        self.__profesor_repositorio = profesor_repositorio
        self.__inscripcion_repositorio = inscripcion_repositorio

    @staticmethod
    def __validar_documento(documento_profesor: str) -> str:
        if not isinstance(documento_profesor, str):
            raise TypeError("El documento del profesor debe ser una cadena de texto.")
        doc_limpio = documento_profesor.strip()
        if not doc_limpio:
            raise ValueError("El documento del profesor no puede estar vacío.")
        return doc_limpio

    def __obtener_curso_del_profesor(
        self, documento_profesor: str, codigo_curso: str
    ) -> Curso:
        doc_limpio = self.__validar_documento(documento_profesor)
        if not isinstance(codigo_curso, str) or not codigo_curso.strip():
            raise ValueError("El código del curso no puede estar vacío.")

        curso = self.__curso_repositorio.obtener_por_id(codigo_curso.strip())
        if curso is None:
            raise ValueError(f"No se encontró el curso '{codigo_curso.strip()}'.")
        if (
            curso.profesor_responsable is None
            or curso.profesor_responsable.documento != doc_limpio
        ):
            raise ValueError(
                f"El curso '{curso.codigo}' no está asignado al profesor '{doc_limpio}'."
            )
        return curso

    def __aprendices_por_curso(self, codigo_curso: str) -> List[Aprendiz]:
        """Obtiene aprendices únicos inscritos en un curso desde inscripciones y calificaciones."""
        aprendices: Dict[str, Aprendiz] = {}

        if self.__inscripcion_repositorio is not None:
            for inscripcion in self.__inscripcion_repositorio.listar_todos():
                if (
                    isinstance(inscripcion, InscripcionProtocol)
                    and inscripcion.curso.codigo == codigo_curso
                ):
                    aprendices[inscripcion.aprendiz.documento] = inscripcion.aprendiz

        for calificacion in self.__calificacion_repositorio.listar_todos():
            if calificacion.curso.codigo == codigo_curso:
                aprendices[calificacion.aprendiz.documento] = calificacion.aprendiz

        return list(aprendices.values())

    def obtener_cursos_asignados(self, documento_profesor: str) -> List[Curso]:
        """Retorna los cursos asignados a un profesor según su documento."""
        doc_limpio = self.__validar_documento(documento_profesor)
        return [
            curso
            for curso in self.__curso_repositorio.listar_todos()
            if curso.profesor_responsable is not None
            and curso.profesor_responsable.documento == doc_limpio
        ]

    def obtener_aprendices_inscritos(
        self, documento_profesor: str, codigo_curso: Optional[str] = None
    ) -> List[Aprendiz]:
        """Retorna los aprendices inscritos en un curso del profesor o en todos sus cursos."""
        if codigo_curso is not None:
            curso = self.__obtener_curso_del_profesor(documento_profesor, codigo_curso)
            return self.__aprendices_por_curso(curso.codigo)

        cursos = self.obtener_cursos_asignados(documento_profesor)
        aprendices: Dict[str, Aprendiz] = {}
        for curso in cursos:
            for aprendiz in self.__aprendices_por_curso(curso.codigo):
                aprendices[aprendiz.documento] = aprendiz
        return list(aprendices.values())

    def obtener_promedios_curso(
        self, documento_profesor: str, codigo_curso: str
    ) -> Dict[str, Any]:
        """Retorna los promedios individuales y el promedio general de un curso del profesor."""
        curso = self.__obtener_curso_del_profesor(documento_profesor, codigo_curso)
        aprendices = self.__aprendices_por_curso(curso.codigo)

        detalle_aprendices: List[Dict[str, Any]] = []
        promedios_evaluados: List[float] = []

        for aprendiz in aprendices:
            id_inscripcion = Calificacion.generar_id_inscripcion(
                curso.codigo, aprendiz.documento
            )
            calificacion = self.__calificacion_repositorio.obtener_por_id(
                id_inscripcion
            )

            if calificacion is not None and calificacion.tiene_minimo_notas():
                promedio = calificacion.calcular_promedio()
                estado = calificacion.determinar_estado()
                notas = calificacion.notas
                promedios_evaluados.append(promedio)
            else:
                promedio = None
                estado = "Pendiente"
                notas = calificacion.notas if calificacion is not None else []

            detalle_aprendices.append(
                {
                    "documento": aprendiz.documento,
                    "nombre": aprendiz.nombre,
                    "notas": notas,
                    "promedio": promedio,
                    "estado": estado,
                }
            )

        promedio_general = (
            round(sum(promedios_evaluados) / len(promedios_evaluados), 2)
            if promedios_evaluados
            else None
        )

        return {
            "curso": {
                "codigo": curso.codigo,
                "nombre": curso.nombre,
                "modalidad": curso.modalidad.obtener_tipo(),
                "duracion_horas": curso.duracion_horas,
            },
            "aprendices": detalle_aprendices,
            "promedio_general": promedio_general,
        }

    def generar_informe_academico(
        self, documento_profesor: str, codigo_curso: Optional[str] = None
    ) -> Dict[str, Any]:
        """Genera un informe académico estructurado para un profesor (todos sus cursos o uno)."""
        doc_limpio = self.__validar_documento(documento_profesor)

        if codigo_curso is not None:
            cursos = [self.__obtener_curso_del_profesor(doc_limpio, codigo_curso)]
        else:
            cursos = self.obtener_cursos_asignados(doc_limpio)

        info_profesor: Dict[str, Any] = {"documento": doc_limpio}
        profesor = (
            self.__profesor_repositorio.obtener_por_id(doc_limpio)
            if self.__profesor_repositorio is not None
            else None
        )
        if profesor is not None:
            info_profesor.update(
                {
                    "nombre": profesor.nombre,
                    "codigo": profesor.codigo,
                    "profesion": profesor.profesion,
                    "especialidad": profesor.especialidad,
                }
            )
        elif cursos and cursos[0].profesor_responsable is not None:
            info_profesor["nombre"] = cursos[0].profesor_responsable.nombre

        informes_cursos: List[Dict[str, Any]] = []
        for curso in cursos:
            resumen_promedios = self.obtener_promedios_curso(doc_limpio, curso.codigo)
            detalle = resumen_promedios["aprendices"]

            aprobados = sum(1 for item in detalle if item["estado"] == "Aprobado")
            reprobados = sum(1 for item in detalle if item["estado"] == "Reprobado")
            pendientes = sum(1 for item in detalle if item["estado"] == "Pendiente")

            informes_cursos.append(
                {
                    "curso": resumen_promedios["curso"],
                    "total_aprendices": len(detalle),
                    "aprobados": aprobados,
                    "reprobados": reprobados,
                    "pendientes": pendientes,
                    "promedio_general": resumen_promedios["promedio_general"],
                    "aprendices": detalle,
                }
            )

        return {
            "profesor": info_profesor,
            "total_cursos": len(informes_cursos),
            "cursos": informes_cursos,
        }

    def formatear_informe_academico(
        self, documento_profesor: str, codigo_curso: Optional[str] = None
    ) -> str:
        """Retorna el informe académico del profesor formateado como texto legible."""
        informe = self.generar_informe_academico(documento_profesor, codigo_curso)
        prof = informe["profesor"]
        nombre_prof = prof.get("nombre", "No especificado")

        lineas: List[str] = [
            "=== INFORME ACADÉMICO DEL PROFESOR ===",
            f"Profesor: {nombre_prof} (Documento: {prof['documento']})",
            f"Total cursos asignados: {informe['total_cursos']}",
        ]

        if not informe["cursos"]:
            lineas.append("No hay cursos asignados.")
            return "\n".join(lineas)

        for bloque in informe["cursos"]:
            curso = bloque["curso"]
            prom_gen = (
                f"{bloque['promedio_general']:.2f}"
                if bloque["promedio_general"] is not None
                else "Sin evaluaciones completas"
            )
            lineas.extend(
                [
                    "",
                    f"Curso: [{curso['codigo']}] {curso['nombre']} "
                    f"({curso['modalidad']} - {curso['duracion_horas']}h)",
                    f"  Inscritos: {bloque['total_aprendices']} | "
                    f"Aprobados: {bloque['aprobados']} | "
                    f"Reprobados: {bloque['reprobados']} | "
                    f"Pendientes: {bloque['pendientes']} | "
                    f"Promedio general: {prom_gen}",
                ]
            )
            if not bloque["aprendices"]:
                lineas.append("  - Sin aprendices inscritos.")
            else:
                for item in bloque["aprendices"]:
                    notas_str = (
                        ", ".join(f"{n:.2f}" for n in item["notas"])
                        if item["notas"]
                        else "Sin notas"
                    )
                    prom_str = (
                        f"{item['promedio']:.2f}"
                        if item["promedio"] is not None
                        else "Pendiente"
                    )
                    lineas.append(
                        f"  - {item['nombre']} ({item['documento']}): "
                        f"Notas=[{notas_str}] | Promedio={prom_str} | Estado={item['estado']}"
                    )

        return "\n".join(lineas)
