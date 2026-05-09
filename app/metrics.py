from prometheus_client import Counter, Gauge, Histogram


# Cuenta todos los eventos procesados por el simulador de Uber.
uber_events_total = Counter(
    "uber_events_total",
    "Total de eventos generados para Uber.",
)

# Mide cuántos eventos por segundo está procesando Uber en la simulación.
uber_events_per_second = Gauge(
    "uber_events_per_second",
    "Eventos por segundo simulados para Uber.",
)

# Registra la latencia de viajes de Uber, desde la solicitud hasta la asignación/finalización simulada.
uber_trip_latency_seconds = Histogram(
    "uber_trip_latency_seconds",
    "Latencia simulada de viajes de Uber en segundos.",
    buckets=(0.1, 0.25, 0.5, 1, 2, 3, 5, 8, 13),
)

# Representa el porcentaje de disponibilidad del servicio de Uber.
uber_availability_percent = Gauge(
    "uber_availability_percent",
    "Disponibilidad simulada de Uber en porcentaje.",
)

# Representa qué tan saturada está la plataforma Uber por demanda o carga operativa.
uber_saturation_percent = Gauge(
    "uber_saturation_percent",
    "Saturacion simulada de Uber en porcentaje.",
)

# Usuarios activos simultáneos viendo contenido en Netflix.
netflix_active_users = Gauge(
    "netflix_active_users",
    "Usuarios activos simulados en Netflix.",
)

# Tiempo de carga del reproductor, catalogo o contenido de Netflix.
netflix_load_time_seconds = Histogram(
    "netflix_load_time_seconds",
    "Tiempo de carga simulado de Netflix en segundos.",
    buckets=(0.1, 0.25, 0.5, 1, 1.5, 2, 3, 5, 8),
)

# Cuenta total de fallas simuladas en Netflix, como errores de streaming o carga.
netflix_failures_total = Counter(
    "netflix_failures_total",
    "Total de fallas simuladas en Netflix.",
)

# Porcentaje de solicitudes o sesiones fallidas en Netflix.
netflix_failure_rate_percent = Gauge(
    "netflix_failure_rate_percent",
    "Tasa de fallas simulada de Netflix en porcentaje.",
)

# Representa el porcentaje de disponibilidad del servicio de Netflix.
netflix_availability_percent = Gauge(
    "netflix_availability_percent",
    "Disponibilidad simulada de Netflix en porcentaje.",
)
