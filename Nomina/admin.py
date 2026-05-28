from django.contrib import admin

# Register your models here.
from .models import Equipo
from .models import Estadio

class EquipoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'alias', 'fundacion', 'numero_titulos', 'estadio')
    list_filter = ('fundacion', 'numero_titulos')
    search_fields = ('nombre', 'alias')

class EstadioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'ciudad', 'capacidad')
    search_fields = ('nombre', 'ciudad')

#Register ypur model here
admin.site.register(Equipo, EquipoAdmin)
admin.site.register(Estadio, EstadioAdmin)