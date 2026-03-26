
# Sistema de Recomendaciones Inteligentes — Embotelladora AGA

---

## El Problema

Un vendedor de campo de **Embotelladora AGA** tiene menos de **7 minutos por cliente** para generar un pedido. Su trabajo es 100% reactivo: llega al punto de venta, pregunta "¿qué necesita?", toma el pedido y se va.

**Los datos existen**, pero están aislados en la nube. Historial de compras, productos del catálogo, contexto geográfico, datos demográficos... todo está disponible, pero el vendedor no tiene acceso a esa inteligencia en el momento crítico.

El resultado: **oportunidades de venta perdidas cada día**.

---

## Reto

Construir un **sistema de recomendaciones inteligentes** que transforme al vendedor de reactivo a proactivo.

### Objetivo

Crear una **API REST desplegada en la nube** que:

1. Recibe un ID de cliente
2. Analiza su historial de compras (SQL sobre datos transaccionales)
3. Aplica reglas de negocio inteligentes (cross-selling, up-selling, gap-filling)
4. Enriquece la decisión con contexto externo (APIs de clima, lugares, demografía, etc.)
5. Forma un "por qué" a la recomendación mediante Gen AI
6. Devuelve recomendaciones accionables en JSON

---

## Stack Tecnológico (Propuesto)

| Capa | Tecnología |
|---|---|
| API | Python + FastAPI |
| Base de datos | PostgreSQL (RDS Free Tier en AWS) |
| ORM / Queries | SQLAlchemy + SQL raw para reportes |
| Gen AI | OpenAI GPT-4o-mini o Google Gemini Flash (costo bajo) |
| Deploy | AWS Lambda + API Gateway **o** Railway/Render (gratuito) |
| Clima (preloaded) | CSV con histórico Open-Meteo (libre) |
| Demografía | API INEGI o dataset precargado |
| Cache | Redis (Upstash Free Tier) |

> **Nota sobre deploy gratuito:** Railway y Render ofrecen tier gratuito y son más simples que AWS para un hackathon. AWS Lambda + API Gateway es viable gratis dentro del free tier (1M requests/mes), pero tiene mayor complejidad de configuración.

---

## Áreas de Trabajo

| Área | Descripción |
|---|---|
| **Carga de datos** | Importar datos transaccionales, catálogo y contexto a la DB |
| **Queries de DB** | Consultas SQL para historial, tendencias, gaps de productos |
| **API endpoints** | Definición e implementación de los endpoints REST |
| **Lógica de negocio** | Algoritmos de upselling, cross-selling, recuperación |
| **Contexto externo** | Integración de clima, zona, demografía |
| **Gen AI** | Construcción del prompt y parseo de respuesta |
| **Deploy** | Publicar URL accesible desde el campo |
| **UI/UX** *(Bonus)* | Interfaz para el vendedor que consuma la API |

---

## Checklist de Implementación

- [ ] README.md con instrucciones de uso y repositorio en GitHub
- [ ] Definir esquema de base de datos (tablas, relaciones, índices)
- [ ] Cargar datos a la base de datos (script de seed)
- [ ] Precargar datos de clima histórico (no depender de API externa en primera versión)
- [ ] Escribir queries SQL base para cada regla de negocio
- [ ] Implementar endpoints de la API
- [ ] Integrar Gen AI para el razonamiento de la recomendación *(Bonus)*
- [ ] Definir e implementar autenticación (API Key mínimo)
- [ ] Deploy de la API en la nube con URL pública
- [ ] UI/UX para el vendedor *(Bonus)*
- [ ] Investigar viabilidad de AWS Free Tier vs alternativas

---

## Reglas de Negocio y Recomendaciones

### Tipos de Recomendación

| Tipo | Lógica | Ejemplo |
|---|---|---|
| **Upselling** | Cliente compra presentación chica → sugerir presentación más grande con mejor margen | 2L → 3L o garrafón |
| **Cross-selling** | Cliente nunca ha comprado producto X de una categoría que sí consume → sugerir X | Compra agua pero nunca gas |
| **Recuperación** | Producto que el cliente compraba y dejó de comprar hace N semanas | Agua mineral, sin compras en 30 días |
| **Contexto temporal** | Producto con mayor demanda según temporada o temperatura actual/histórica | Bebidas frías en verano |
| **Contexto geográfico** | Productos trending en un radio de ~2 km alrededor del cliente | Lo que más se vende en la zona |

### Factores del Algoritmo

- **Zona / Región** — coordenadas del punto de venta
- **Clima** — temperatura histórica y estacional (datos precargados)
- **Demografía (INEGI)** — densidad poblacional, nivel económico, hábitos de consumo
- **Competencia** — *(por investigar / fuente de datos a definir)*

---

## API Core

### Entrada

```json
{
  "cliente_id": "12345"
}
```

### Salida (propuesta)

```json
{
  "cliente_id": "12345",
  "nombre": "Tienda El Sol",
  "recomendaciones": [
    {
      "tipo": "upselling",
      "producto": "Garrafón 20L",
      "razon": "Actualmente compra botellas de 2L con alta frecuencia. El garrafón reduce costo por litro un 30%.",
      "incremento_venta_estimado": "MXN 120"
    },
    {
      "tipo": "cross-selling",
      "producto": "Gas LP 10kg",
      "razon": "El 78% de tiendas en su zona con perfil similar compran gas. Nunca ha pedido este producto.",
      "incremento_venta_estimado": "MXN 350"
    },
    {
      "tipo": "recuperacion",
      "producto": "Agua Mineral 600ml",
      "razon": "Compraba este producto regularmente. Última compra hace 45 días.",
      "incremento_venta_estimado": "MXN 80"
    }
  ],
  "generado_en": "2026-03-26T10:30:00Z"
}
```

### Endpoints Propuestos

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/recommendations/{cliente_id}` | Recomendaciones completas para un cliente |
| `GET` | `/clients/{cliente_id}/profile` | Perfil del cliente: historial, productos, frecuencia |
| `GET` | `/clients/{cliente_id}/gaps` | Productos que no ha comprado vs. perfil de su zona |
| `GET` | `/products/trending` | Productos trending por zona y temporada |
| `GET` | `/health` | Health check |

### Funciones Internas

1. **`get_client_profile(cliente_id)`**
   - Historial de compras con presentación y frecuencia
   - Tipo de producto más comprado
   - Productos comprados y última fecha de compra

2. **`get_best_products(region, season, client_type)`**
   - Productos top por tipo de cliente
   - Filtros por región, temporada y popularidad

3. **`build_recommendations(profile, context)`**
   - Upselling: producto con mayor salto de margen y presentación más grande
   - Cross-selling: producto más vendido en zona que el cliente no tiene
   - Recuperación: producto con mayor ganancia entre los que dejó de comprar
   - Contexto temporal: clasificar por estación/temperatura
   - Contexto geográfico: tendencias en radio de ~2 km

4. **`generate_reasoning(recommendations)`** *(Gen AI)*
   - Construir prompt con resultados de las reglas
   - Llamar a LLM (GPT-4o-mini / Gemini Flash)
   - Retornar texto de razonamiento por recomendación

---

## ⚠️ Gaps y Riesgos Identificados

### Aspectos no definidos que requieren atención

1. **Esquema de base de datos** — No están definidas las tablas, columnas ni relaciones. Es el primer bloqueador. ¿Qué formato tienen los datos transaccionales de entrada?

2. **Autenticación y autorización** — La API no menciona ningún mecanismo de seguridad. Mínimo se necesita una API Key por vendedor para evitar acceso no autorizado a datos de clientes.

3. **Latencia y SLA** — Con menos de 7 minutos por visita, la API debe responder en < 2 segundos. Se necesita estrategia de caché (Redis) para perfiles de cliente precalculados.

4. **Conectividad offline / intermitente** — Los vendedores de campo pueden tener cobertura limitada. ¿Qué sucede si la API no responde? ¿Hay fallback?

5. **Modelo LLM y costos** — No está definido el LLM a usar ni cómo controlar costos en producción. GPT-4o-mini o Gemini Flash son opciones económicas (~$0.001 por llamada).

6. **Fuente de datos de competencia** — Se menciona "investigar competencia" pero no hay fuente de datos concreta. Sin esto, ese factor del algoritmo no se puede implementar.

7. **Privacidad de datos de clientes** — Se manejan datos transaccionales y geográficos de clientes. Verificar cumplimiento con Ley Federal de Protección de Datos (México).

8. **Versionado de la API** — Sin versionado (`/v1/...`) cualquier cambio rompe a los consumidores existentes.

9. **Logging y monitoreo** — No hay plan para observabilidad. En producción se necesita saber cuándo falla y qué recomendaciones se generan.

10. **Feedback loop** — No hay mecanismo para saber si las recomendaciones fueron aceptadas o rechazadas. Sin esto, no se puede mejorar el algoritmo con el tiempo.

11. **Número de recomendaciones** — ¿Cuántas recomendaciones se devuelven? ¿En qué orden de prioridad? Esto impacta directamente la UX del vendedor.

12. **Datos históricos de clima** — Se menciona precargarlos, pero no se especifica la fuente ni el formato. [Open-Meteo](https://open-meteo.com/) tiene API gratuita con histórico por coordenadas.

