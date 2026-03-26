
### Implementacion

* README.md con instrucciones de uso y repositorio en Github
* Cargar los datos a una base de datos
* Queries para luego convertir en API endpoints para cumplir las reglas de negocio (cliente que nunca ha consumido X, sugerir X)\
* Investigar que tan factible seria hacer deploy de este sistema en AWS gratis
* Definir el stack
* Definir los API endpoints
    * Reglas del negocio
    * Sugerencia final (razonamiento de sugerencia) (* Bonus con IA generativa)
* Bonus: UI/UX con vendedor que consuma la API

* Precargar datos de clima historico para no depender inicialmente de consumir una API de clima.


## Areas

* API endpoint definition
* Implementacion detras de los endpoints
    * Algoritmos y logica para las recomendaciones de las ventas
    * Uso de APIs externas
    * Uso de los queries
* Deploy de la URL y API
* UI/UX
* Carga de datos en DB
* Queries de DB
* Razonamiento y IA generativa

## Recomendaciones

* Upselling: Mejorar margenes con diferentes presentaciones (2L a 3L).
* Cross-selling: Si un cliente no ha comprado X producto, recomendar. X producto.
* Recuperacion.
* Algoritmo de recomendaciones basado en:
  * Competencia (investigar)
  * Zona
  * Clima
  * Demografia (INEGI)
    * Densidad
    * Nivel economico
    * Habitos?

## API Core

* Entrada:
  * ID
* Salida:
  * JSON con recomendaciones y razonamiento

* Funcion que identifique cliente (delimitar cliente)
  * Historico de ventas
    * Presentacion
  * Tipo de producto mas vendido
  * Productos comprados y la ultima vez que los compro
* Funcion para identificar los mejores productos por:
  * Tipo de cliente
  * Region
  * Temporada
  * Popularidad
* Queries y funciones con sugerencias:
  * Lista de productos, contexto y oportunidad de incremento
    * Upselling () - Seleccionar el producto con mayor de incremento de margen y con presentacion mas grande?
    * Cross-selling () - Producto mas vendido y de ahi sugerir opciones
    * Recuperacion (producto y ultima vente de dicho producto) - Delimitar al producto que represente mayor ganancia (evemtualmente mejorar sugerencia tal vez considerando ultima vez que se sugirio)
    * Contexto temporal - Clasificar producto por estacion, temperatura, popularidad?
    * Contexto geografico - Recomendar productos en tendencia dentro de una region delimitada en area (2km?)
  * Alimentar la GenAI con los resultados (upselling,etc. increment de venta y contexto)