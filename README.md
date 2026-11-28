# Sistema de Gestión Académica

Sistema de gestión académica desarrollado en **Python** aplicando **Programación Orientada a Objetos (POO)**, los **5 principios SOLID**, arquitectura modular por capas y flujo de trabajo colaborativo basado en **Git Flow**. Permite administrar profesores, aprendices, cursos con modalidades extensibles, inscripciones, calificaciones, promedios e informes académicos en memoria.

---

## Tabla de Contenidos

1. [Arquitectura del Proyecto](#arquitectura-del-proyecto)
2. [Los 4 Pilares de la POO](#los-4-pilares-de-la-poo)
3. [Los 5 Principios SOLID Aplicados](#los-5-principios-solid-aplicados)
4. [Flujo de Ramas Git](#flujo-de-ramas-git)
5. [Requisitos](#requisitos)
6. [Instrucciones de Ejecución por Consola](#instrucciones-de-ejecución-por-consola)
7. [Ejemplos de Uso y Pruebas](#ejemplos-de-uso-y-pruebas)

---

## Arquitectura del Proyecto

El proyecto está organizado bajo una **arquitectura por capas** desacoplada, donde cada paquete cumple una responsabilidad bien definida y las dependencias apuntan hacia abstracciones:

```text
sistema-gestion-academica/
├── interfaces/
│   ├── __init__.py
│   ├── repositorio_base.py            # Interfaz genérica RepositorioBase[T]
│   └── servicio_base.py               # Interfaz genérica ServicioBase[T]
├── models/
│   ├── __init__.py
│   ├── persona.py                     # Clase abstracta base Persona
│   ├── profesor.py                    # Subclase Profesor(Persona)
│   ├── aprendiz.py                    # Subclase Aprendiz(Persona)
│   ├── modalidad.py                   # Estrategia Modalidad y subclases concretas
│   ├── curso.py                       # Entidad Curso con Modalidad y Profesor
│   ├── inscripcion.py                 # Entidad Inscripcion y EstadoInscripcion
│   └── calificacion.py                # Entidad Calificacion e InscripcionProtocol
├── repositories/
│   ├── __init__.py
│   ├── profesor_repositorio.py        # Persistencia en memoria de profesores
│   ├── aprendiz_repositorio.py        # Persistencia en memoria de aprendices
│   ├── curso_repository.py            # Persistencia en memoria de cursos
│   ├── inscripcion_repositorio.py     # Persistencia en memoria de inscripciones
│   └── calificacion_repositorio.py    # Persistencia en memoria de calificaciones
├── services/
│   ├── __init__.py
│   ├── profesor_servicio.py           # Reglas de negocio de profesores
│   ├── aprendiz_servicio.py           # Reglas de negocio de aprendices
│   ├── curso_service.py               # Reglas de negocio de cursos y asignación docente
│   ├── inscripcion_servicio.py        # Reglas de negocio de inscripciones (M:N)
│   ├── calificacion_servicio.py       # Registro/edición de notas, promedios y estado
│   ├── consultas_profesor_servicio.py # Consultas docentes e informes académicos
│   └── gestion_academica.py           # Fachada orquestadora GestionAcademica
├── main.py                            # Interfaz interactiva de consola (CLI)
└── README.md
```

### Flujo entre capas

```mermaid
flowchart TD
    CLI["Capa de Presentación (main.py)"] --> FACADE["Fachada Orquestadora (GestionAcademica)"]
    CLI --> EXTRA["Servicios Especializados (CalificacionServicio / ConsultasProfesorServicio)"]
    FACADE --> SVCI["Interfaces de Servicio (ServicioBase)"]
    SVCI --> SVC["Servicios de Negocio (services/*)"]
    EXTRA --> REPOI
    SVC --> REPOI["Interfaces de Repositorio (RepositorioBase)"]
    REPOI --> REPO["Repositorios en Memoria (repositories/*)"]
    SVC --> MOD["Modelos de Dominio (models/*)"]
    REPO --> MOD
```

| Capa | Paquete / Archivo | Responsabilidad |
| :--- | :--- | :--- |
| **Presentación** | `main.py` | Captura de entradas, menús interactivos y manejo amigable de errores en consola. |
| **Orquestación** | `services/gestion_academica.py` | Fachada que coordina los servicios principales validando relaciones entre entidades. |
| **Lógica de negocio** | `services/` | Reglas de negocio: unicidad de documentos/códigos/correos, control de inscripciones duplicadas, cálculo de promedios e informes docentes. |
| **Persistencia temporal** | `repositories/` | Almacenamiento CRUD en memoria mediante diccionarios indexados por clave única. |
| **Dominio** | `models/` | Entidades del negocio, invariantes, validaciones de atributos y comportamientos propios. |
| **Contratos** | `interfaces/` | Interfaces abstractas genéricas (`RepositorioBase[T]`, `ServicioBase[T]`) que garantizan desacoplamiento. |

---

## Los 4 Pilares de la POO

### 1. Abstracción
Se modelan conceptos esenciales mediante clases abstractas (`ABC`) y protocolos que definen **qué** debe hacer cada componente sin exponer **cómo** lo implementa:
- `Persona` (`models/persona.py`) declara los métodos abstractos `mostrar_informacion()` y `obtener_rol()`.
- `Modalidad` (`models/modalidad.py`) define el contrato abstracto `obtener_tipo()`, `obtener_descripcion()` y la validación base `validar_duracion()`.
- `RepositorioBase[T]` y `ServicioBase[T]` (`interfaces/`) abstraen las operaciones CRUD y de negocio.
- `InscripcionProtocol` (`models/calificacion.py`) define un contrato estructural mínimo (`curso`, `aprendiz`) para vincular calificaciones e informes sin acoplamiento rígido.

### 2. Encapsulamiento
Todos los atributos internos de las entidades y repositorios son **privados** (convención `__atributo` con *name mangling*) y se exponen únicamente a través de `@property` y setters con validación estricta:
- `Persona`: valida `__nombre`, `__documento` (no vacíos) y `__edad` (`0` a `120`, rechazando booleanos).
- `Profesor`: encapsula `__profesion`, `__codigo` y `__especialidad`.
- `Aprendiz`: encapsula datos de contacto (`__correo` con validación de formato, `__telefono` con validación de caracteres/dígitos y `__direccion`) y expone `datos_contacto`.
- `Calificacion`: protege `__notas` retornando siempre una copia defensiva (`list(self.__notas)`), valida cada nota en el rango `0.0` a `5.0` y exige mínimo `3` notas para calcular promedio y estado.
- `Inscripcion`: encapsula `__aprendiz`, `__curso`, `__fecha` y `__estado` (`EstadoInscripcion`).

### 3. Herencia
Se reutiliza estructura y comportamiento común evitando duplicación de código:
- `Profesor` y `Aprendiz` heredan de `Persona`, invocando `super().__init__(nombre, documento, edad)` para heredar sus atributos privados y validaciones.
- `FormacionTitulada` y `FormacionComplementaria` heredan de `Modalidad`.
- Todos los repositorios concretos heredan de `RepositorioBase[T]` y los servicios CRUD heredan de `ServicioBase[T]`.

### 4. Polimorfismo
Distintas subclases responden de forma especializada a una misma interfaz:
- `Profesor` y `Aprendiz` sobrescriben `obtener_rol()` (`"Profesor"` vs `"Aprendiz"`) y `mostrar_informacion()` con los campos propios de cada rol.
- `FormacionTitulada` y `FormacionComplementaria` sobrescriben `obtener_tipo()` y `obtener_descripcion()`, permitiendo que `Curso.mostrar_informacion()` trabaje con cualquier `Modalidad` de forma uniforme.
- `Curso` acepta cualquier `Persona` como `profesor_responsable` y delega la validación de duración a `self.__modalidad.validar_duracion(valor)`.

---

## Los 5 Principios SOLID Aplicados

| Principio | Aplicación concreta en el proyecto |
| :--- | :--- |
| **S — Single Responsibility (SRP)** | Cada clase tiene una sola razón de cambio: los modelos validan sus datos (`Profesor`, `Aprendiz`, `Curso`, `Inscripcion`, `Calificacion`), los repositorios solo gestionan el almacenamiento en memoria, los servicios ejecutan reglas de negocio, `ConsultasProfesorServicio` genera consultas/informes docentes, `GestionAcademica` coordina flujos y `main.py` se ocupa únicamente de la consola. |
| **O — Open/Closed (OCP)** | `Curso` está abierto a extensión y cerrado a modificación mediante `Modalidad`: para soportar una nueva modalidad (ej. *Formación Virtual* o *Diplomado*) basta crear una subclase de `Modalidad` sin modificar `Curso`. Lo mismo ocurre al extender `Persona` con nuevos roles. |
| **L — Liskov Substitution (LSP)** | Cualquier `Profesor` o `Aprendiz` puede sustituir a `Persona` sin romper contratos ni invariantes; cualquier subclase de `Modalidad` sustituye a `Modalidad` en `Curso`; cualquier repositorio o servicio concreto puede sustituir a `RepositorioBase[T]` o `ServicioBase[T]`. |
| **I — Interface Segregation (ISP)** | Los contratos están segregados por responsabilidad en interfaces pequeñas y específicas: `RepositorioBase[T]` (solo persistencia), `ServicioBase[T]` (solo operaciones de servicio) e `InscripcionProtocol` (únicamente las propiedades `curso` y `aprendiz` requeridas por calificaciones e informes). |
| **D — Dependency Inversion (DIP)** | Los módulos de alto nivel no dependen de implementaciones concretas: `GestionAcademica` recibe abstracciones `ServicioBase[T]`, todos los servicios y `ConsultasProfesorServicio` reciben `RepositorioBase[T]` por inyección de dependencias en el constructor, y `Curso` depende de las abstracciones `Modalidad` y `Persona`. |

---

## Flujo de Ramas Git

El proyecto sigue un esquema **Git Flow** con integración continua hacia `develop` mediante Pull Requests vinculados a Issues:

```mermaid
gitGraph
    commit id: "feat: estructura base y SOLID (#1)"
    branch develop
    checkout develop
    branch feature/gestion-profesores
    commit id: "feat: Profesor (#2)"
    checkout develop
    merge feature/gestion-profesores id: "PR #10"
    branch feature/gestion-cursos
    commit id: "feat: Curso y Modalidad (#4)"
    checkout develop
    merge feature/gestion-cursos id: "PR #11/#12"
    branch feature/gestion-aprendices
    commit id: "feat: Aprendiz (#3)"
    checkout develop
    merge feature/gestion-aprendices id: "PR #13"
    branch feature/inscripciones
    commit id: "feat: Inscripcion (#5)"
    checkout develop
    merge feature/inscripciones id: "PR #14"
    branch feature/calificaciones
    commit id: "feat: Calificacion e informes (#6)"
    checkout develop
    merge feature/calificaciones id: "PR #15"
    commit id: "feat: GestionAcademica y CLI (#7)"
```

### Descripción de ramas
- **`main`**: rama estable de producción con versiones consolidadas.
- **`develop`**: rama principal de integración donde se combinan todas las funcionalidades aprobadas.
- **`feature/<nombre>`**: ramas temporales creadas desde `develop` para cada módulo o historia de usuario:
  - `feature/gestion-profesores` (Issue #2)
  - `feature/gestion-aprendices` (Issue #3)
  - `feature/gestion-cursos` (Issue #4)
  - `feature/inscripciones` (Issue #5)
  - `feature/calificaciones` (Issue #6)
- **`docs/<nombre>` / `fix/<nombre>`**: ramas recomendadas para documentación o corrección de errores puntuales.

### Convención de trabajo recomendada
Se utilizan **Conventional Commits** (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`) referenciando el issue correspondiente:

```bash
# 1. Actualizar develop y crear una nueva rama de funcionalidad
git checkout develop
git pull origin develop
git checkout -b feature/nueva-funcionalidad

# 2. Registrar cambios con mensajes descriptivos
git add .
git commit -m "feat: describe el cambio realizado (Closes #N)"

# 3. Publicar rama y abrir Pull Request hacia develop
git push -u origin feature/nueva-funcionalidad
```

---

## Requisitos

- **Python 3.9 o superior** (verificado con Python 3.13).
- **Sin dependencias externas**: el proyecto utiliza exclusivamente la biblioteca estándar de Python (`abc`, `datetime`, `enum`, `math`, `typing`).
- **Git** (opcional, para clonar y gestionar ramas del repositorio).

Para verificar tu versión de Python:

```bash
python --version
```

---

## Instrucciones de Ejecución por Consola

1. **Clonar el repositorio y entrar al directorio del proyecto:**

   ```bash
   git clone https://github.com/Chulixx162/sistema-gestion-academica.git
   cd sistema-gestion-academica
   ```

2. **Ejecutar el menú interactivo en consola:**

   ```bash
   python main.py
   ```

   > **Tip:** Si deseas ejecutar el programa sin generar carpetas `__pycache__`, usa la bandera `-B`:
   > ```bash
   > python -B main.py
   > ```

3. **Navegación del menú principal (`main.py`):**

   ```text
   =========================================
      SISTEMA DE GESTIÓN ACADÉMICA
   =========================================
   1. Gestión de Aprendices
   2. Gestión de Profesores
   3. Gestión de Cursos
   4. Gestión de Inscripciones
   0. Salir
   ```

   Cada submódulo soporta operaciones CRUD completas, consultas filtradas y validación interactiva sin cerrar el programa ante entradas inválidas ni interrupciones (`Ctrl+C`):
   - **Aprendices:** registrar, consultar por documento, listar, actualizar y eliminar.
   - **Profesores:** registrar, consultar por documento, listar, actualizar y eliminar.
   - **Cursos:** registrar (eligiendo modalidad *Formación Titulada* o *Formación Complementaria*), consultar por código, listar, asignar profesor responsable, actualizar y eliminar.
   - **Inscripciones:** inscribir aprendiz en un curso (bloqueando duplicados), listar inscripciones, consultar cursos por aprendiz, consultar aprendices por curso, cambiar estado (`Activa`, `Completada`, `Cancelada`) y eliminar.

---

## Ejemplos de Uso y Pruebas

### 1. Flujo típico en consola (`python main.py`)

1. Selecciona **`2. Gestión de Profesores` → `1. Registrar profesor`** y crea un docente (ej. documento `P100`, código `PROF-01`).
2. Selecciona **`1. Gestión de Aprendices` → `1. Registrar aprendiz`** y registra un aprendiz (ej. documento `A001`, correo `juan@correo.com`).
3. Selecciona **`3. Gestión de Cursos` → `1. Registrar curso`** (ej. código `PY-101`, duración `60` horas, modalidad `Formación Complementaria`).
4. En el mismo menú elige **`4. Asignar profesor responsable a un curso`** vinculando `PY-101` con `P100`.
5. Selecciona **`4. Gestión de Inscripciones` → `1. Inscribir aprendiz en un curso`** asociando `A001` con `PY-101`, y luego consulta cursos por aprendiz o aprendices por curso.

### 2. Ejemplo programático completo (incluyendo calificaciones e informes del profesor)

Puedes ejecutar el siguiente flujo integral en Python (por ejemplo, desde la terminal o un script temporal) para probar todos los módulos en conjunto, incluyendo `CalificacionServicio` y `ConsultasProfesorServicio`:

```python
from models import (
    Aprendiz,
    Curso,
    FormacionComplementaria,
    Profesor,
)
from repositories import (
    AprendizRepositorio,
    CalificacionRepositorio,
    CursoRepository,
    InscripcionRepositorio,
    ProfesorRepositorio,
)
from services import (
    AprendizServicio,
    CursoService,
    GestionAcademica,
    InscripcionServicio,
    ProfesorServicio,
)
from services.calificacion_servicio import CalificacionServicio
from services.consultas_profesor_servicio import ConsultasProfesorServicio

# 1. Inicializar repositorios y servicios con inyección de dependencias
aprendiz_repo = AprendizRepositorio()
profesor_repo = ProfesorRepositorio()
curso_repo = CursoRepository()
inscripcion_repo = InscripcionRepositorio()
calificacion_repo = CalificacionRepositorio()

gestion = GestionAcademica(
    aprendiz_servicio=AprendizServicio(aprendiz_repo),
    profesor_servicio=ProfesorServicio(profesor_repo),
    curso_servicio=CursoService(curso_repo),
    inscripcion_servicio=InscripcionServicio(inscripcion_repo),
)
calificacion_servicio = CalificacionServicio(calificacion_repo)
consultas_profesor = ConsultasProfesorServicio(
    curso_repositorio=curso_repo,
    calificacion_repositorio=calificacion_repo,
    profesor_repositorio=profesor_repo,
    inscripcion_repositorio=inscripcion_repo,
)

# 2. Registrar entidades y relacionarlas
profesor = Profesor("Ana López", "P100", 39, "Ingeniera de Sistemas", "PROF-01", "Python")
aprendiz1 = Aprendiz("Juan Pérez", "A001", 21, "juan@correo.com", "3001112233", "Calle 10 # 20-30")
aprendiz2 = Aprendiz("María Gómez", "A002", 23, "maria@correo.com", "3004445566", "Carrera 5 # 12-40")
curso = Curso("PY-101", "Python POO", "Fundamentos de POO y SOLID", 60, FormacionComplementaria())

gestion.registrar_profesor(profesor)
gestion.registrar_aprendiz(aprendiz1)
gestion.registrar_aprendiz(aprendiz2)
gestion.registrar_curso(curso)
gestion.asignar_profesor_a_curso("PY-101", "P100")

insc1 = gestion.inscribir_aprendiz("A001", "PY-101")
insc2 = gestion.inscribir_aprendiz("A002", "PY-101")

# 3. Registrar 3 o más calificaciones (0.0 a 5.0), modificar y consultar
calificacion_servicio.registrar_calificaciones(curso, aprendiz1, [3.5, 4.0, 4.5, 4.0], inscripcion=insc1)
calificacion_servicio.registrar_calificaciones(curso, aprendiz2, [2.0, 2.5, 2.8], inscripcion=insc2)
calificacion_servicio.modificar_nota("PY-101", "A002", indice=0, nueva_nota=2.4)

# 4. Consultar promedio, estado e informe académico del profesor
print("Promedio A001:", calificacion_servicio.calcular_promedio("PY-101", "A001"))  # 4.0
print("Estado A001:", calificacion_servicio.obtener_estado("PY-101", "A001"))      # Aprobado
print()
print(consultas_profesor.formatear_informe_academico("P100"))
```

**Salida esperada:**

```text
Promedio A001: 4.0
Estado A001: Aprobado

=== INFORME ACADÉMICO DEL PROFESOR ===
Profesor: Ana López (Documento: P100)
Total cursos asignados: 1

Curso: [PY-101] Python POO (Formación Complementaria - 60h)
  Inscritos: 2 | Aprobados: 1 | Reprobados: 1 | Pendientes: 0 | Promedio general: 3.29
  - Juan Pérez (A001): Notas=[3.50, 4.00, 4.50, 4.00] | Promedio=4.00 | Estado=Aprobado
  - María Gómez (A002): Notas=[2.40, 2.50, 2.80] | Promedio=2.57 | Estado=Reprobado
```

### 3. Comprobación rápida de reglas de negocio por consola

Puedes verificar las validaciones principales directamente desde la terminal sin crear archivos adicionales:

```bash
python -B -c "
from models import Persona, Profesor, Aprendiz, Curso, FormacionTitulada, Calificacion
from repositories import AprendizRepositorio, ProfesorRepositorio, CursoRepository, InscripcionRepositorio, CalificacionRepositorio
from services import AprendizServicio, ProfesorServicio, CursoService, InscripcionServicio, GestionAcademica
from services.calificacion_servicio import CalificacionServicio

# Polimorfismo
personas = [
    Profesor('Ana', 'P1', 38, 'Ing', 'C1', 'IA'),
    Aprendiz('Luis', 'A1', 20, 'luis@mail.com', '3001234567', 'Calle 1'),
]
assert [p.obtener_rol() for p in personas] == ['Profesor', 'Aprendiz']

# Control de duplicados en inscripciones y validación de notas 0.0 - 5.0
g = GestionAcademica(
    AprendizServicio(AprendizRepositorio()),
    ProfesorServicio(ProfesorRepositorio()),
    CursoService(CursoRepository()),
    InscripcionServicio(InscripcionRepositorio()),
)
g.registrar_aprendiz(personas[1])
curso = Curso('C101', 'Arquitectura', 'SOLID en Python', 80, FormacionTitulada())
g.registrar_curso(curso)
insc = g.inscribir_aprendiz('A1', 'C101')

cal_srv = CalificacionServicio(CalificacionRepositorio())
cal_srv.registrar_calificaciones(curso, personas[1], [3.0, 2.8, 3.2], inscripcion=insc)
assert cal_srv.calcular_promedio('C101', 'A1') == 3.0
assert cal_srv.obtener_estado('C101', 'A1') == 'Aprobado'

try:
    Calificacion.validar_nota(5.5)
    raise AssertionError('Debió rechazar nota > 5.0')
except ValueError:
    pass

print('Verificación exitosa: POO, SOLID, inscripciones y calificaciones OK.')
"
```
