# Decisiones del proyecto

| Fecha | Etapa | Decisión | Motivo |
|---|---|---|---|
| 09-12-2026 | E1 | Contar registros de comidas en vez de estimar calorías. | Una receta puede tener varias porciones y no sabemos cuánto comió cada persona. |
| 09-12-2026 | E1 | Usar la hora UTC y mantener el mismo grupo de usuarios. | Así comparo los días con el mismo horario y el mismo grupo. |
| 09-12-2026 | E1 a E2 | Guardar cuándo ocurrió cada lectura y cuándo llegó. | Si el reloj se sincronizó tarde, la aplicación todavía no tenía ese dato cuando hizo la predicción. |
| 09-12-2026 | E2 | Conservar la primera lectura válida de cada reloj para el mismo instante. | Si el reloj envía dos veces la misma lectura, sumaría pasos de más. Si falta el pulso, todavía puedo usar los pasos. |
| 09-12-2026 | E2 | Comprobar que la receta exista y ya esté publicada al registrar la comida. | Encontré registros con recetas que todavía no aparecían en el catálogo de esa fecha. |
| 09-12-2026 | E2 | Usar DuckDB y guardar las lecturas limpias en Parquet por día. | Puedo consultar un día por separado. Para el resumen final usé una sola tabla porque ocupa poco espacio. |
| 09-12-2026 | E3 | Comparar la regresión de Poisson con dos promedios. | Quería saber si el modelo mejoraba una estimación sencilla. Entrené con los primeros días y evalué con los siguientes. |
| 09-12-2026 | E3 | Elegir el promedio general para estimar el total diario. | Fue el método con menor error en los seis días de prueba. Revisaría más semanas antes de usarlo en la aplicación. |
