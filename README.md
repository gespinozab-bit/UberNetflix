# Sistema de Monitoreo para Uber y Netflix

Este proyecto simula un sistema de monitoreo para dos plataformas digitales: Uber y Netflix. La aplicacion genera metricas en tiempo real, las expone con FastAPI en formato Prometheus y permite visualizarlas desde Grafana.

## Objetivo del sistema

El objetivo es representar como una arquitectura de observabilidad puede ayudar a detectar saturacion, fallos, degradacion de rendimiento y posibles caidas en servicios digitales de alta demanda.

La aplicacion permite seleccionar el sistema activo, `uber` o `netflix`, y genera eventos automaticamente cada segundo. Tambien permite generar eventos manualmente usando el endpoint `POST /simulate`.

## Arquitectura

La solucion esta compuesta por tres servicios principales:

- `app`: aplicacion Python con FastAPI. Simula eventos de Uber o Netflix y expone las metricas en `/metrics`.
- `prometheus`: recolecta las metricas desde `app:8000/metrics` cada 5 segundos.
- `grafana`: visualiza las metricas recolectadas por Prometheus mediante un dashboard.

Flujo general:

```text
FastAPI app -> /metrics -> Prometheus -> Grafana
```

Estructura del proyecto:

```text
monitoreo-uber-netflix/
├── app/
│   ├── main.py
│   ├── metrics.py
│   ├── simulator.py
│   └── requirements.txt
├── prometheus/
│   └── prometheus.yml
├── grafana/
│   ├── dashboards/
│   │   └── dashboard.json
│   └── provisioning/
│       └── datasources/
│           └── prometheus.yml
├── docker-compose.yml
└── README.md
```

## Tecnologias usadas

- Python: lenguaje principal de la aplicacion.
- FastAPI: framework web para crear la API y exponer endpoints.
- prometheus_client: libreria para crear metricas compatibles con Prometheus.
- Prometheus: sistema de recoleccion y consulta de metricas.
- Grafana: plataforma para construir dashboards de observabilidad.
- Docker y Docker Compose: ejecucion de los servicios en contenedores.

## Como ejecutar el proyecto

Desde la raiz del proyecto, ejecutar:

```bash
docker compose up --build
```

Servicios disponibles:

- API FastAPI: http://localhost:8000
- Documentacion Swagger: http://localhost:8000/docs
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

## Como seleccionar Uber o Netflix

Para seleccionar Uber:

```bash
curl -X POST http://localhost:8000/select-system/uber
```

Para seleccionar Netflix:

```bash
curl -X POST http://localhost:8000/select-system/netflix
```

Para consultar el sistema activo:

```bash
curl http://localhost:8000/current-system
```

Para generar un evento manual:

```bash
curl -X POST http://localhost:8000/simulate
```

La aplicacion tambien genera eventos automaticamente cada segundo para el sistema seleccionado.

## Como entrar a Prometheus

Abrir en el navegador:

```text
http://localhost:9090
```

En la barra de consulta se pueden probar metricas como:

```promql
uber_events_per_second
uber_availability_percent
netflix_active_users
netflix_failure_rate_percent
```

Prometheus recolecta las metricas desde:

```text
app:8000/metrics
```

## Como entrar a Grafana

Abrir en el navegador:

```text
http://localhost:3000
```

Credenciales por defecto:

- Usuario: `admin`
- Contrasena: `admin`

Grafana queda conectado a Prometheus como datasource usando:

```text
http://prometheus:9090
```

## Metricas monitoreadas en Uber

- `uber_events_total`: total acumulado de eventos generados para Uber.
- `uber_events_per_second`: cantidad simulada de eventos por segundo.
- `uber_trip_latency_seconds`: latencia simulada de viajes en segundos.
- `uber_availability_percent`: porcentaje de disponibilidad del servicio.
- `uber_saturation_percent`: nivel de saturacion de la plataforma.

Estas metricas permiten observar si la plataforma esta recibiendo demasiadas solicitudes, si los viajes tardan mas de lo normal o si la disponibilidad comienza a bajar.

## Metricas monitoreadas en Netflix

- `netflix_active_users`: usuarios activos simulados en la plataforma.
- `netflix_load_time_seconds`: tiempo de carga simulado de contenido.
- `netflix_failures_total`: total acumulado de fallos.
- `netflix_failure_rate_percent`: porcentaje de fallos simulados.
- `netflix_availability_percent`: porcentaje de disponibilidad del servicio.

Estas metricas permiten identificar aumentos de usuarios, problemas de carga, fallos de reproduccion y disminucion de disponibilidad.

## Como las metricas ayudan a evitar caidas

El monitoreo permite detectar senales tempranas antes de una caida completa del servicio.

En Uber, un aumento en `uber_saturation_percent` junto con mayor `uber_trip_latency_seconds` puede indicar que la plataforma esta bajo alta demanda. Si ademas baja `uber_availability_percent`, el equipo podria escalar recursos o revisar componentes criticos antes de afectar a los usuarios.

En Netflix, un incremento en `netflix_active_users` combinado con mayor `netflix_load_time_seconds` y `netflix_failure_rate_percent` puede indicar problemas de capacidad o errores en streaming. Observar estas metricas en tiempo real ayuda a reaccionar antes de que el servicio se degrade para una gran cantidad de usuarios.

## Evidencias sugeridas

Para documentar el funcionamiento del proyecto, se sugieren capturas de pantalla de:

- Docker Compose ejecutando los servicios `app`, `prometheus` y `grafana`.
- Swagger UI en `http://localhost:8000/docs`.
- Respuesta del endpoint `GET /current-system`.
- Ejecucion de `POST /select-system/uber`.
- Ejecucion de `POST /select-system/netflix`.
- Endpoint `GET /metrics` mostrando metricas de Prometheus.
- Prometheus consultando `uber_events_per_second`.
- Prometheus consultando `netflix_active_users`.
- Grafana mostrando el dashboard con paneles de Uber.
- Grafana mostrando el dashboard con paneles de Netflix.
