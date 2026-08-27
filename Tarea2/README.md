# Tarea 2 - Dashboard Analítico en Power BI

## Descripción del dataset

El dataset contiene información de **309 dinosaurios**. Incluye datos como nombre, especie, nombre científico, dieta, tipo, región donde vivió, longitud estimada, período geológico, antigüedad, taxonomía, autor de la clasificación y enlace de referencia.

El objetivo del análisis es resumir la información mediante indicadores y visualizaciones que permitan comparar características de los dinosaurios por dieta, período geológico, ubicación y tamaño.

## Transformaciones realizadas

Antes de construir el dashboard se realizaron las siguientes transformaciones:

- Eliminación de una columna vacía sobrante.
- Revisión y asignación de tipos de datos.
- Conservación de valores numéricos faltantes como nulos para no alterar promedios.
- Sustitución de valores categóricos faltantes por `Unknown` en campos seleccionados.
- Creación de `age_midpoint_mya`, que representa el punto medio entre la edad máxima y mínima estimada.
- Creación de `period_order`, utilizada para ordenar cronológicamente los períodos geológicos.
- Creación de `length_category`, que clasifica la longitud en:
  - Small: menos de 5 m
  - Medium: de 5 a menos de 10 m
  - Large: de 10 a menos de 20 m
  - Very Large: 20 m o más
- Creación de `length_category_order` para ordenar las categorías de tamaño.
- Creación de `record_count`, con valor 1 por registro, para facilitar los conteos en las visualizaciones.

No fue necesario crear relaciones entre tablas porque el dataset utilizado se encuentra consolidado en una sola tabla.

## KPIs

Los principales indicadores utilizados en el dashboard son:

| KPI | Resultado |
|---|---:|
| Total de dinosaurios | 309 |
| Longitud promedio | 7.18 m |
| Países/regiones diferentes | 32 |
| Longitud máxima | 35 m |

### Interpretación de KPIs

El conjunto de datos contiene **309 registros** distribuidos en **32 países o regiones**. La longitud promedio registrada es de aproximadamente **7.18 metros**, mientras que la longitud máxima alcanza **35 metros**. Estos indicadores permiten obtener una visión general del tamaño y la cobertura geográfica del dataset.

## Visualizaciones

### Distribución de dinosaurios por dieta

La mayor parte de los registros corresponde a dinosaurios herbívoros.

- Herbívoros: 185
- Carnívoros: 94
- Omnívoros: 27
- Unknown: 2
- Herbívoros/omnívoros: 1

Los herbívoros representan aproximadamente el **60 %** de los registros, por lo que son el grupo alimenticio predominante en el dataset.

### Dinosaurios por período geológico

El período con mayor cantidad de registros es **Late Cretaceous**, con 139 dinosaurios.

| Período | Registros |
|---|---:|
| Late Triassic | 16 |
| Early Jurassic | 20 |
| Mid Jurassic | 26 |
| Late Jurassic | 43 |
| Early Cretaceous | 64 |
| Late Cretaceous | 139 |

Esto muestra una mayor representación de dinosaurios pertenecientes al Cretácico tardío dentro del conjunto de datos analizado.

### Países con mayor cantidad de registros

Los países con mayor representación son:

1. USA - 78
2. China - 48
3. Mongolia - 46
4. Argentina - 26
5. United Kingdom - 21
6. Canada - 14

Esto indica que una proporción importante de los registros del dataset se concentra en Estados Unidos, China y Mongolia.

### Longitud según antigüedad estimada

El gráfico de dispersión relaciona la longitud estimada de cada dinosaurio con su antigüedad media. Esta visualización permite identificar diferencias de tamaño entre registros pertenecientes a distintas épocas geológicas y detectar posibles valores extremos.

## Segmentadores

El dashboard utiliza segmentadores para permitir el análisis interactivo por:

- Período geológico (`period_stage`)
- Dieta (`diet`)
- Tipo de dinosaurio (`type`)

Los filtros actualizan de forma dinámica los KPIs y las visualizaciones.

## Captura del dashboard

> Agregar en el repositorio una captura final del dashboard.

Ejemplo de estructura recomendada:

```text
Tarea2/
├── README.md
├── data_clean.csv
├── PowerBIDash.png
└── Tarea2.pbix
```

![Dashboard de Power BI](PowerBiDash.png)

## Conclusión

El dashboard permite resumir y explorar de forma visual las principales características del dataset. Los resultados muestran una predominancia de dinosaurios herbívoros, una mayor concentración de registros durante el Cretácico tardío y una fuerte representación geográfica de Estados Unidos, China y Mongolia. Los KPIs y filtros permiten analizar los datos de forma rápida y facilitan la interpretación de la información para apoyar la toma de decisiones basada en datos.
