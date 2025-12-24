from flask import Flask, Response, request
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
import logging
from app.metrics import setup_metrics

# Инициализация приложения
app = Flask(__name__)

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Настройка метрик
setup_metrics(app)

@app.route('/')
def hello():
    logger.info("Кто-то зашел на главную страницу")
    return "привет, пользователь!"

@app.route('/health')
def health():
    logger.info("Проверка здоровья приложения")
    return {"status": "healthy"}, 200

@app.route('/metrics')
def metrics():
    """Эндпоинт для метрик Prometheus"""
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    logger.info(f"Запуск приложения на 0.0.0.0:5000")
    app.run(host='0.0.0.0', port=5000, debug=False)