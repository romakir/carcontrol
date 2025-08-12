from django.contrib import admin
from django import forms
from .models import Car

class CarAdminForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = '__all__'
        widgets = {
            'year': forms.Select(choices=[(f"{y}-01-01", y) for y in range(2015, 2031)]),
        }

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    form = CarAdminForm
    list_display = ('brand', 'mark', 'model', 'color', 'comment', 'engine', 'engine_type', 'transmission', 'vin', 'get_year', 'has_epts', 'status', 'price', 'location')
    search_fields = ('brand', 'model', 'vin')
    list_filter = ('mark', 'location')

    def get_year(self, obj):
        if obj.year:
            return obj.year.year
        return "-"
    get_year.short_description = 'Год выпуска'
