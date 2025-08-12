from django.db import models

# Create your models here.
class Car(models.Model):
    
    brand = models.CharField(max_length=100, verbose_name="Бренд")
    
    mark = models.CharField(max_length=100, null=True, blank=True, verbose_name="Марка")
    
    model = models.CharField(max_length=100, verbose_name="Модель")
    
    color = models.CharField(max_length=50, null=True, blank=True, verbose_name="Цвет")

    comment = models.TextField(null=True, blank=True, verbose_name="Комментарий")
    
    engine = models.CharField(max_length=100, null=True, blank=True, verbose_name="Мощность л.с.")
    
    engine_value = models.CharField(max_length=50, null=True, blank=True, verbose_name="Объем двигателя л.")

    engine_type = models.CharField(
        max_length=20,
        choices=[
            ('benzin', 'Бензин'),
            ('diesel', 'Дизель')
        ],
        default='benzin',
        verbose_name="Тип двигателя"
    )

    transmission = models.CharField(
        max_length=20,
        choices=[
            ('akpp', 'АКПП'),
            ('mkpp', 'МКПП'),
        ],
        default='akpp',
        verbose_name="Тип КПП"
    )
    
    vin = models.CharField(max_length=17, unique=True, 
    verbose_name="VIN номер")
    
    year = models.DateField(verbose_name="Год выпуска")
    
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")

    location = models.CharField(max_length=100, verbose_name="Стоянка")

    has_epts = models.BooleanField(default=False, verbose_name="Есть ЭПТС?")

    status_postavki = models.CharField(
        max_length=20,
        choices=[
            ('available', 'В наличии'),
            ('in_road', 'В пути')
        ],
        default='available',
        verbose_name="Статус поставки"
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('available', 'Доступна'),
            ('reserved', 'Зарезервирована'),
            ('sold', 'Продана')
        ],
        default='available',
        verbose_name="Бронь"
    )
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Добавлена")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлена")


    def __str__(self):
        return f"{self.brand} {self.model} ({self.vin})"