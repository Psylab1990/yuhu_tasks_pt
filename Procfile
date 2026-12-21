web: gunicorn yuhu_tasks.wsgi:application --bind 0.0.0.0:$PORT
worker: celery -A yuhu_tasks worker -l info
