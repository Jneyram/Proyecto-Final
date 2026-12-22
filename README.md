# INF3862

Estudiante: Junior Alberto Neyra Murillo

La gran preginta es si los relojes ayudan a estimar cuántas comidas registraran los usuarios en la aplicación al día siguiente. Este dato serviria para planificar cuantos registros tendra que recibir la aplicación. Si alguien registra una receta para cuatro personas, cuento un solo registro.

## Entregas

| Etapa | Informe | Desarrollo |
|---|---|---|
| E1. Diseño | [Informe E1](entregas/E1/informe.pdf) | Definí el problema, los datos y las consultas. |
| E2. Preparación de datos | [Informe E2](entregas/E2/informe.pdf) | [Limpieza y consultas con DuckDB](entregas/E2/src/proyecto.ipynb) |
| E3. Predicción | [Informe E3](entregas/E3/informe.pdf) | [Proceso completo y comparación de modelos](entregas/E3/src/proyecto.ipynb) |

## ¿Que se hizo?

1. Trabaje con los mismos 286 usuarios para poder comparar los días. Revisé las fechas de las recetas y elimine las lecturas repetidas
2. Prepare una fila por usuario y día. Para estimar el día siguiente, usé solo los datos disponibles hasta el cierre de cada día
3. Compare dos promedios con una regresión de Poisson un modelo que sirve para estimar cantidades como el número de registros

## ¿Qué encontre?

Se midio los registros separaban el total estimado del total real de cada día. Estos son los errores promedio de los seis días de prueba.

| Método | Error absoluto medio del total diario |
|---|---:|
| Promedio general del entrenamiento | 6,50 registros |
| Promedio de los últimos siete días de cada usuario | 12,26 registros |
| Regresión de Poisson | 8,69 registros |

Para estimar el total diario elegiría el promedio general porque tuvo el menor error. Con solo seis días de prueba.

[Resultados por día](entregas/E3/anexos/evaluacion_diaria.csv) · [Decisiones del proyecto](decisiones.md) · [Datos de entrada](datos/README.md)


## Ejecución del proyecto

Se utilizó Python 3.12, VS Code y uv

1. Descargar el archivo datos_proyecto_INF3862.zip del Canvas.
2. Guardar en la carpeta datos sin descomprimir.
3. Abrir el terminal en la carpeta del proyecto
4. Ejecutar uv sync --frozen para instalar las dependencias
5. Ejecutar los siguientes comandos correspondientes a las entrega:
- E2: uv run python ejecutar.py E2
- E3: uv run python ejecutar.py E3



.

