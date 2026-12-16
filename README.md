# NovaRetail — DataOps Software Engineer


## Decisiones

### Parte 1 — Nueva release de `nova-spark-core`

- Spark como dependencia de nova-spark para que se propague.
- Cambio poetry version minor porque es compatible.
- Separacion en group test de las librerias de testing.

### Parte 2 — CI/CD y release automatizada

- CI se ejecuta en PR y push a main.
- Release se ejecuta exclusivamente despues de ci correcto en main, no basta con ci en pr. Detecta automaticamente el mayor cambio de los commits y con python semantic release y usando la convenion de commits (fix, feat y x!) se actualiza la version automaticamente.
- Cuando release publica el commit que cambia la version se usa [skip actions] para no entra en un bucle 
    (ci --> release --> commit --> ci --> etc)
- Intente publicar el package en Github Packages pero este no soporta python, esta simulado. 
Deberia utilizarse pipy, jfrog o azure artifacts para publicar y actualizar release.yml
- En el repo etl ahora la version esta fijada apuntando al repositorio git.
Se deberia modificar el poetry.source para que apunte a pipy, jfrong o azure artifacts y sustituir el codigo por el comentado. 
El source debe ser explicit para priorizarlo frente a pipy o otros repos publicos.


## Entorno de desarrollo

Requisitos:

- Python 3.14
- Poetry 2.x
- JDK 17/21

Instalación de `nova-spark-core`:

```bash
cd nova-spark-core
poetry install --with test
```

Instalación de `etl-sales-pipeline`:

```bash
cd etl-sales-pipeline
poetry install --with test
```

Para consumir `nova-spark-core` se debe configurar `poetry config http-basic.github <usuario> <token>`.

## Cómo probar los flujos

### Librería `nova-spark-core`

```bash
cd nova-spark-core
poetry install --with test
poetry run ruff check .
poetry run ruff format --check .
poetry run pytest -q
poetry build

```

### ETL `etl-sales-pipeline`

```bash
cd etl-sales-pipeline
poetry install --with test
poetry run ruff check .
poetry run pytest -q
```

