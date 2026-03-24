from django.shortcuts import render, get_object_or_404
from .models import Curso

# Create your views here.
''''
La vista se encarga de cargar la página principal del alumno. Y desde aquí y más adelante buscaremos los cursos dentro de la base de datos.
'''

def panel_estudiante(request):
    # 1. Buscaremos en la base de datos los cursos que tengan la clase True
    cursos_activos = Curso.objects.filter(activo = True)

    # 2. Preparamos la bandeja con los datos los cuales se enviaran al HTML
    contexto = {
        'nombre_alumno': 'Fernado', # Despues esto lograra cambiar de manera automatica (Cambiar despues
        'tareas_pendientes': 2,
        'cursos_activos': cursos_activos
    }
    return render(request, 'cursos/menu.html',contexto)


def detalle_curso(request, curso_id):
    # 1. Se busca el curso exacto utilizando el ID que viene desde el url
    curso_actual = get_object_or_404 (Curso, id=curso_id)

    '''
    2. Se buscan los modulos desarrollados (Clases) los cuales pertencen.
    '''

    modulos_del_curso = curso_actual.modulos.all()

    '''3. Se prepara la bandeja'''
    contexto = {
        'curso': curso_actual,
        'modulos': modulos_del_curso,
    }

    '''4. Se envia la información al html creado'''
    return render (request, 'cursos/clase.html', contexto)