import csv
from datetime import datetime
from core.models import Car


file_path = 'media/vin_data.csv'  # или просто 'vin_data.csv', если рядом

with open(file_path, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    cars_to_create = []
    cars_to_update = []

    for row in reader:
        try:
            # Проверяем, существует ли машина с таким VIN
            car = Car.objects.filter(vin=row['vin']).first()

            if car:
                # Обновляем только пустые поля
                car.brand = car.brand or row['brand']
                car.mark = car.mark or row.get('mark') or ''
                car.model = car.model or row['model']
                car.color = car.color or row.get('color') or ''
                car.engine = car.engine or row.get('engine') or ''
                car.engine_value = car.engine_value or row.get('engine_value') or ''
                car.engine_type = car.engine_type or row.get('engine_type') or 'benzin'
                car.transmission = car.transmission or row.get('transmission') or 'akpp'
                car.year = car.year or datetime.strptime(row['year'], "%Y-%m-%d").date()
                car.price = car.price or float(row['price'])
                car.location = car.location or row['location']
                car.has_epts = car.has_epts or (row['has_epts'].lower() == 'true')
                car.status_postavki = car.status_postavki or row.get('status_postavki') or 'available'
                car.status = car.status or 'available'
                car.comment = car.comment or row.get('comment') or ''
                cars_to_update.append(car)
            else:
                # Создаем новую запись
                car = Car(
                    brand=row['brand'],
                    mark=row.get('mark') or '',
                    model=row['model'],
                    color=row.get('color') or '',
                    engine=row.get('engine') or '',
                    engine_value=row.get('engine_value') or '',
                    engine_type=row.get('engine_type') or 'benzin',
                    transmission=row.get('transmission') or 'akpp',
                    vin=row['vin'],
                    year=datetime.strptime(row['year'], "%Y-%m-%d").date(),
                    price=float(row['price']),
                    location=row['location'],
                    has_epts=row['has_epts'].lower() == 'true',
                    status_postavki=row.get('status_postavki') or 'available',
                    status='available',
                    comment=row.get('comment') or ''
                )
                cars_to_create.append(car)
        except Exception as e:
            print(f"❌ Ошибка в VIN {row.get('vin')}: {e}")

    # Сохраняем новые записи
    if cars_to_create:
        Car.objects.bulk_create(cars_to_create)
        print(f"✅ Создано новых машин: {len(cars_to_create)}")

    # Обновляем существующие записи
    if cars_to_update:
        Car.objects.bulk_update(
            cars_to_update,
            ['brand', 'mark', 'model', 'color', 'engine', 'engine_value', 'engine_type',
             'transmission', 'year', 'price', 'location', 'has_epts', 'status_postavki',
             'status', 'comment']
        )
        print(f"✅ Обновлено машин: {len(cars_to_update)}")
