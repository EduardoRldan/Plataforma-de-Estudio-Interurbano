from django.contrib import admin
from .models import Curso, Modulo, Profesor, Progreso, Alumno, Inscripcion
# Register your models here.

# Registramos las tablas para agregar los datos al servidor

admin.site.register([Curso, Modulo, Profesor, Progreso, Alumno, Inscripcion])


