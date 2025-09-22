from django.contrib import admin
from .models import Artista, Obra, ImagenObra, Exhibicion

class ImagenObraInline(admin.TabularInline):
    model = ImagenObra
    extra = 1

class ObraAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'artista', 'tipo', 'anio', 'disponible')
    list_filter = ('tipo', 'disponible', 'anio')
    search_fields = ('titulo', 'descripcion', 'tecnica')
    inlines = [ImagenObraInline]

class ArtistaAdmin(admin.ModelAdmin):
    search_fields = ('nombre',)

class ExhibicionAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha_inicio', 'fecha_fin', 'esta_activa')
    filter_horizontal = ('obras',)

admin.site.register(Artista, ArtistaAdmin)
admin.site.register(Obra, ObraAdmin)
admin.site.register(Exhibicion, ExhibicionAdmin)
