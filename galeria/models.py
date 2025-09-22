from django.db import models

class Artista(models.Model):
    nombre = models.CharField(max_length=255)
    biografia = models.TextField(blank=True)
    sitio_web = models.URLField(blank=True)
    imagen = models.ImageField(upload_to='artistas/', blank=True, null=True)

    def __str__(self):
        return self.nombre


class Obra(models.Model):
    TIPO_OBRA = [
        ('pintura', 'Pintura'),
        ('escultura', 'Escultura'),
        ('fotografia', 'Fotografía'),
        ('instalacion', 'Instalación'),
        ('otro', 'Otro'),
    ]

    titulo = models.CharField(max_length=255)
    artista = models.ForeignKey(Artista, on_delete=models.CASCADE, related_name='obras')
    descripcion = models.TextField(blank=True)
    anio = models.PositiveIntegerField()
    tecnica = models.CharField(max_length=255, blank=True)
    dimensiones = models.CharField(max_length=255, blank=True)
    tipo = models.CharField(max_length=20, choices=TIPO_OBRA)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo


class ImagenObra(models.Model):
    obra = models.ForeignKey(Obra, on_delete=models.CASCADE, related_name='imagenes')
    imagen = models.ImageField(upload_to='obras/')
    descripcion = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Imagen de {self.obra.titulo}"


class Exhibicion(models.Model):
    titulo = models.CharField(max_length=255)
    descripcion = models.TextField(blank=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    obras = models.ManyToManyField(Obra, blank=True)

    def __str__(self):
        return self.titulo

    def esta_activa(self):
        from django.utils import timezone
        hoy = timezone.now().date()
        return self.fecha_inicio <= hoy <= self.fecha_fin
