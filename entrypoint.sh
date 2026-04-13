#!/bin/sh
python manage.py migrate --noinput
if [ -z "$(python manage.py shell -c 'from electronics.models import Category; print(Category.objects.exists())')" ]; then
    echo "Loading demo data..."
    python manage.py loaddata electronics/fixtures/demo_data.json
fi
exec gunicorn site_lubsana.wsgi:application --bind 0.0.0.0:8000
echo "CSRF_TRUSTED_ORIGINS = ['https://localhost', 'https://127.0.0.1']" >> /app/site_lubsana/settings.py
