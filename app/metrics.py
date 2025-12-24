from prometheus_client import Counter, Histogram, Gauge
from flask import request
import time

# Счетчики
REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total HTTP Requests',
    ['method', 'endpoint', 'status']
)

# Гистограмма для времени ответа
REQUEST_LATENCY = Histogram(
    'http_request_duration_seconds',
    'HTTP request latency in seconds',
    ['method', 'endpoint'],
    buckets=[0.01, 0.05, 0.1, 0.5, 1, 2, 5]
)

# Gauge для времени работы приложения
APP_UPTIME = Gauge(
    'app_uptime_seconds',
    'Application uptime in seconds'
)

# Gauge для информации о приложении
APP_INFO = Gauge(
    'app_info',
    'Application information',
    ['version', 'environment']
)

# Время запуска приложения
start_time = time.time()

def setup_metrics(app):
    # Устанавливаем начальное значение uptime
    APP_UPTIME.set_function(lambda: time.time() - start_time)
    
    # Устанавливаем информацию о приложении
    APP_INFO.labels(version='1.0.0', environment='development').set(1)
    
    @app.before_request
    def before_request():
        request.start_time = time.time()
    
    @app.after_request
    def after_request(response):
        if hasattr(request, 'start_time'):
            resp_time = time.time() - request.start_time
            REQUEST_LATENCY.labels(
                request.method,
                request.endpoint if request.endpoint else request.path
            ).observe(resp_time)
            
            # Инкрементируем счетчик запросов
            REQUEST_COUNT.labels(
                request.method,
                request.endpoint if request.endpoint else request.path,
                str(response.status_code)
            ).inc()
        
        return response