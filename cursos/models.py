from django.db import models

# Create your models here.
'''
Clase Curso --> Aquí se crea la tabla de "Curso", el cual se ingresa los datos de Titulo, Profesor (Vinculado a la tabla  de Profesor), Descripción, Activo y Creado en.

Para el Meta de Curso sirve para la utilización de caracteres tanto en sinonimos y plurares dentro de la plataforma, eso sirve para todo los modulos creados dentro de los modelos.

Para la tabla de "Curso" esta ligado a un Foreingkey el cual va nombrado como modulos, el cual su trabajo consiste en 
'''
from django.db import models

class Curso(models.Model):
    titulo = models.CharField(max_length=200, verbose_name='Título del curso')
    # profesor = models.ForeignKey('Profesor', on_delete=models.CASCADE) # Lo conectaremos luego
    descripcion = models.TextField(verbose_name='Descripción')
    activo = models.BooleanField(default=True, verbose_name='¿Está activo?')
    creado_en = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"

    def __str__(self):
        return self.titulo

class Modulo(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='modulos')
    titulo = models.CharField(max_length=200, verbose_name='Titulo del Módulo')
    duracion_minutos = models.IntegerField(default=15, verbose_name='Duración en minutos')
    completado = models.BooleanField(default=False, verbose_name='¿Completado?')
    orden = models.IntegerField(default=1, verbose_name='Orden de la clase')

    class Meta:
        verbose_name = "Módulo"
        verbose_name_plural = "Módulos"
        ordering = ['orden']
    
    def __str__(self):
        return f"{self.orden}. {self.titulo} ({self.curso.titulo})"

class Alumno(models.Model):
    nombre_alumno = models.CharField(max_length=100, verbose_name='Nombre Completo')
    rut_alumno  = models.CharField(max_length=12, primary_key=True, verbose_name='Rut del Alumno')
    correo = models.EmailField(unique=True, verbose_name='Correo Electrónico')
    fecha_registro = models.DateField(auto_now_add=True, verbose_name='Fecha de Registro')
    
    class Meta:
        verbose_name = "Alumno"
        verbose_name_plural = "Alumnos"

    def __str__(self):
        return f"{self.nombre_alumno} ({self.rut_alumno})"

class Profesor(models.Model):
    rut_profesor = models.CharField(max_length=12, primary_key=True, verbose_name='Rut del Profesor')
    nombre_profesor = models.CharField(max_length=100, verbose_name='Nombre del Profesor')
    correo = models.EmailField(unique=True, verbose_name='Correo Electrónico')
    especialidad = models.CharField(max_length=100, verbose_name='Especialidad (Ej: Inglés Avanzado)')

    class Meta:
        verbose_name = "Profesor"
        verbose_name_plural = "Profesores"

    def __str__(self):
        return f"{self.nombre_profesor} - {self.especialidad}"

class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, related_name='mis_cursos')
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='alumnos_inscritos')
    fecha = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Inscripción"
        verbose_name_plural = "Inscripciones"
        unique_together = ['alumno', 'curso']

    def __str__(self):
        return f"{self.alumno.nombre_alumno} matriculado en: {self.curso.titulo}"

class Progreso(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE)
    modulo = models.ForeignKey(Modulo, on_delete=models.CASCADE)
    completado = models.BooleanField(default=False, verbose_name="¿Viste la clase completa?")
    fecha_completa = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Progreso"
        verbose_name_plural  = "Progresos"
        unique_together = ['alumno', 'modulo']

    def __str__(self):
        estado = "Completado" if self.completado else "Pendiente"
        return f"{self.alumno.nombre_alumno} - {self.modulo.titulo}: {estado}"