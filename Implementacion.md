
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

* Upselling: Mejorar margenes con diferentes presentaciones (2L a 3L)
* Cross-selling: Si un cliente no ha comprado X producto, recomendar X producto.
* Recuperacion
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

* Funcion que identifque cliente (delimitar cliente)
* Queries y sugerencias:
  * Lista de productos, contexto y oportunidad de incremento
    * Upscaling
    * Cross-selling ()
    * Recuperacion (producto y ultima vente de dicho producto)
    * Contexto temporal
    * Contexto geografico
  * Alimentar la GenAI con los resultados (upscaling,etc. increment de venta y contexto)