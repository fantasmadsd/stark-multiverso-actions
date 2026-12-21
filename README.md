# Operación Multiverso - STARK-CI

Memoria técnica de la actividad *GitHub Actions: automatizando el multiverso de los Vengadores*.

## 1. Datos del proyecto

| Campo | Valor |
| --- | --- |
| Alumno | Alonso |
| Grupo | ASIR - Implantación de Aplicaciones Web |
| Repositorio | <https://github.com/fantasmadsd/stark-multiverso-actions> |
| Fecha | 21/12/2026 |

## 2. Objetivo

Construir **STARK-CI**, un sistema de integración continua con GitHub Actions que vigila el código del multiverso. Cada `push` y cada Pull Request hacia `main` lanza automáticamente:

1. Una validación de sintaxis de los archivos Python.
2. Las pruebas unitarias.
3. La generación de un informe, que se publica como artefacto descargable.

Si alguna comprobación falla, la rama `main` está protegida y GitHub no permite fusionar el cambio.

## 3. Estructura del proyecto

```text
stark-multiverso-actions/
├── .github/
│   └── workflows/
│       └── stark-ci.yml        # Workflow de STARK-CI
├── heroes/
│   └── __init__.py
├── tests/
│   ├── __init__.py
│   └── test_multiverso.py      # 14 pruebas unitarias
├── .gitignore
├── generar_informe.py          # Genera informe_multiverso.txt
├── multiverso.py               # Lógica del multiverso
└── README.md
```

`multiverso.py` guarda los universos en un diccionario y ofrece estas funciones:

| Función | Qué hace |
| --- | --- |
| `obtener_heroes(universo)` | Devuelve la lista de héroes (vacía si el universo no existe). |
| `contar_heroes(universo)` | Devuelve cuántos héroes hay. |
| `agregar_heroe(universo, heroe)` | Añade un héroe, crea el universo si hace falta y evita duplicados. |
| `existe_heroe(universo, heroe)` | Indica si el héroe pertenece al universo. |
| `transferir_heroe(origen, destino, heroe)` | Reto individual: mueve un héroe entre universos. |

Ejecución local:

```bash
python multiverso.py
python -m unittest discover -s tests -v
python generar_informe.py
```

## 4. GitHub Actions

### 4.1. Disparadores

El workflow `.github/workflows/stark-ci.yml` (nombre **STARK - Control del Multiverso**) se ejecuta en tres casos:

- `push` a `main`.
- `pull_request` contra `main`.
- `workflow_dispatch`, para lanzarlo a mano desde la pestaña *Actions*.

Además, declara `permissions: contents: read`, de modo que el token del workflow solo puede leer el repositorio.

### 4.2. Jobs

| Job | Nombre visible | Qué hace | Depende de |
| --- | --- | --- | --- |
| `validar-codigo` | Validar sintaxis Python | Ejecuta `python -m py_compile` sobre `multiverso.py` y `generar_informe.py`. | - |
| `ejecutar-pruebas` | Ejecutar pruebas unitarias | Ejecuta `python -m unittest discover -s tests -v`. | - |
| `generar-informe` | Generar informe del multiverso | Ejecuta `generar_informe.py` y sube el artefacto. | `validar-codigo`, `ejecutar-pruebas` |

Los dos primeros jobs se ejecutan en paralelo. El tercero usa `needs`, así que solo arranca si los otros dos terminan bien; un error de sintaxis o una prueba fallida impiden que se genere el informe.

Todos los jobs corren en `ubuntu-latest` con `actions/checkout@v6` y `actions/setup-python@v6` (Python 3.12).

### 4.3. Evolución del workflow

1. **Versión inicial** (commit `3384b09`): un único job, `comprobar-multiverso`, que descargaba el código, instalaba Python, mostraba información del entorno, ejecutaba las pruebas y terminaba con un mensaje de misión completada.
2. **Versión final** (commit `8e96760`): se divide en los tres jobs anteriores y se añade la publicación del informe como artefacto.

## 5. Pruebas

`tests/test_multiverso.py` contiene la clase `TestMultiverso`. Su `setUp()` restaura el diccionario `universos` antes de cada prueba, de modo que ninguna prueba influye en otra.

| Prueba | Comprueba |
| --- | --- |
| `test_contar_heroes` | Tierra-616 tiene 3 héroes. |
| `test_obtener_heroes` | Thor está en Tierra-616. |
| `test_agregar_heroe` | Se puede añadir a Hawkeye. |
| `test_evitar_duplicados` | Añadir a Thor otra vez no lo duplica. |
| `test_universo_inexistente` | Un universo desconocido devuelve `[]`. |
| `test_universo_spiderman` | Tierra-120703 tiene 2 héroes. |
| `test_universo_asgard` | Tierra-Asgard tiene 3 héroes (compañero Thor). |
| `test_universo_aracnido` | Tierra-Arácnida tiene 2 héroes (compañero Spider-Man). |
| `test_universo_mistico` | Tierra-Mística tiene 3 héroes (compañero Strange). |
| `test_transferir_heroe` y 4 más | Reto individual (ver apartado 9). |

Resultado actual: **14 pruebas, todas correctas**, tanto en local como en GitHub Actions.

## 6. Error provocado: el ataque de Ultron

Para comprobar que STARK-CI detecta errores, en la rama `feature/ultron` modifiqué `contar_heroes` para que devolviera `len(...) + 1` (commit `a14176b`). Después abrí la PR [#1](https://github.com/fantasmadsd/stark-multiverso-actions/pull/1).

- La ejecución **#3** falló con `AssertionError: 4 != 3` y `FAILED (failures=2)`, y la PR quedó marcada en rojo.
- Corregí el error en la misma rama (commit `363acb1`, *Corregido error introducido por Ultron*). Al hacer push, el workflow se relanzó y la PR pasó a verde.
- Solo entonces fusioné la PR en `main` (commit `0a37a8f`).

La conclusión es que un error que rompe las pruebas se detecta antes de llegar a `main`.

## 7. Pull Requests

| PR | Rama | Contenido | Resultado |
| --- | --- | --- | --- |
| [#1](https://github.com/fantasmadsd/stark-multiverso-actions/pull/1) | `feature/ultron` | Error provocado y su corrección | Rojo, luego verde; fusionada |
| [#2](https://github.com/fantasmadsd/stark-multiverso-actions/pull/2) | `feature/universo-spiderman` | Tierra-120703 (Spider-Man, Gwen Stacy) | 3 checks en verde; fusionada |
| [#3](https://github.com/fantasmadsd/stark-multiverso-actions/pull/3) | `feature/thor` | Tierra-Asgard (compañero Thor) | Revisada y fusionada |
| [#4](https://github.com/fantasmadsd/stark-multiverso-actions/pull/4) | `feature/spiderman` | Tierra-Arácnida (compañero Spider-Man) | Conflicto con #3, resuelto; fusionada |
| [#5](https://github.com/fantasmadsd/stark-multiverso-actions/pull/5) | `feature/strange` | Tierra-Mística (compañero Strange) | Revisada y fusionada |
| [#6](https://github.com/fantasmadsd/stark-multiverso-actions/pull/6) | `feature/transferir-heroe` | Reto individual | 3 checks en verde; fusionada |

### Protección de `main`

Creé una regla de protección para `main` que exige que pasen dos comprobaciones antes de fusionar:

- **Validar sintaxis Python**
- **Ejecutar pruebas unitarias**

Mientras los checks están en curso, el botón *Merge pull request* aparece deshabilitado.

### Trabajo en equipo

Simulé la fase de equipo con tres clones independientes del repositorio, cada uno con su propio `user.name`: *Companero Thor*, *Companero Spider-Man* y *Companero Strange*. Cada compañero publicó su rama y abrió su PR, y otro compañero dejó un comentario de revisión antes de fusionar.

Thor y Spider-Man añadieron su universo en las mismas líneas de `multiverso.py` y del `setUp()` de las pruebas. Por eso, al fusionarse primero la PR #3, la #4 quedó en conflicto. En el clon de Spider-Man:

1. Ejecuté `git pull --no-rebase origin main`, que marcó el conflicto en ambos archivos.
2. Conservé las dos entradas y las dos pruebas.
3. Verifiqué que no quedaban marcadores de conflicto y que pasaban las 8 pruebas.
4. Subí el commit `a6b6c57` (*Resuelto conflicto: conviven Asgard y la Tierra-Arácnida*).

STARK-CI volvió a validar la PR antes de fusionarla.

## 8. Artefactos

El job `generar-informe` crea `informe_multiverso.txt` con esta información:

- La fecha UTC.
- Cada universo con sus héroes y su total.
- El total general de héroes.

El archivo se sube con `actions/upload-artifact@v4` bajo el nombre **`informe-stark-multiverso`**, con una retención de 7 días. Se descarga desde la sección *Artifacts* del resumen de cada ejecución. El archivo no se versiona: está en `.gitignore`.

## 9. Reto individual: `transferir_heroe`

```python
def transferir_heroe(origen, destino, heroe):
    if origen == destino or not existe_heroe(origen, heroe):
        return False
    universos[origen].remove(heroe)
    agregar_heroe(destino, heroe)
    return True
```

| Tipo | Prueba | Resultado esperado |
| --- | --- | --- |
| Normal | `test_transferir_heroe` | Thor pasa de Tierra-616 a Tierra-838; el origen queda con 2 héroes. |
| Límite | `test_transferir_a_universo_nuevo` | El destino inexistente se crea con el héroe. |
| Límite | `test_transferir_heroe_ya_presente_en_destino` | Thor no se duplica en Tierra-Asgard. |
| Incorrecto | `test_transferir_heroe_inexistente` | Devuelve `False` y no cambia ningún universo. |
| Incorrecto | `test_transferir_al_mismo_universo` | Devuelve `False` y no cambia nada. |

Desarrollé el reto en `feature/transferir-heroe` y lo integré mediante la PR [#6](https://github.com/fantasmadsd/stark-multiverso-actions/pull/6), con los tres checks en verde.

## 10. Conclusiones

- GitHub Actions convierte las pruebas en una barrera automática: nadie tiene que acordarse de ejecutarlas.
- Separar el workflow en jobs con `needs` deja claro qué ha fallado (sintaxis, pruebas o informe) y evita generar el informe con código roto.
- La protección de `main` con checks obligatorios es la pieza que da sentido al CI: sin ella, una PR en rojo podría fusionarse igualmente.
- Trabajar con ramas y PR permite revisar cada cambio. Los conflictos aparecen cuando dos personas tocan las mismas líneas, y se resuelven integrando `main` en la rama y volviendo a pasar las pruebas.
- Los artefactos permiten conservar resultados de cada ejecución (informes, binarios, logs) sin guardarlos en el repositorio.
