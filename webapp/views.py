from django.shortcuts import render

PAGE_TEMPLATES = [
    'index',
    'autoridades',
    'organigrama',
    'planificacion_estrategica',
    'sedes_campus',
    'carreras',
    'validacion_experiencia',
    'detalle_carreras',
    'registro_carreras',
    'biblioteca',
    'portal_empleo',
    'asociacion_graduados',
    'soporte_tecnico',
    'unidad_titulacion',
    'cec_tecno',
    'bienestar',
    'vinculacion',
    'investigacion',
    'proceso_admision',
    'becas_incentivos',
    'inscripcion',
    'contacto',
]


def index(request):
    from .models import MediaItem

    latest_media = MediaItem.objects.filter(published=True)[:3]
    return render(request, 'index.html', {
        'latest_media': latest_media,
    })


def autoridades(request):
    return render(request, 'autoridades.html')


def organigrama(request):
    return render(request, 'organigrama.html')


def planificacion_estrategica(request):
    return render(request, 'planificacion_estrategica.html')


def sedes_campus(request):
    return render(request, 'sedes_campus.html')


def carreras(request):
    return render(request, 'carreras.html')


def validacion_experiencia(request):
    return render(request, 'validacion_experiencia.html')


def detalle_carreras(request):
    return render(request, 'detalle_carreras.html')


def registro_carreras(request):
    return render(request, 'registro_carreras.html')


def biblioteca(request):
    return render(request, 'biblioteca.html')


def portal_empleo(request):
    return render(request, 'portal_empleo.html')


def asociacion_graduados(request):
    return render(request, 'asociacion_graduados.html')


def soporte_tecnico(request):
    return render(request, 'soporte_tecnico.html')


def unidad_titulacion(request):
    return render(request, 'unidad_titulacion.html')


def cec_tecno(request):
    return render(request, 'cec_tecno.html')


def bienestar(request):
    return render(request, 'bienestar.html')


def vinculacion(request):
    return render(request, 'vinculacion.html')


def investigacion(request):
    return render(request, 'investigacion.html')


def proceso_admision(request):
    return render(request, 'proceso_admision.html')


def becas_incentivos(request):
    return render(request, 'becas_incentivos.html')


def inscripcion(request):
    return render(request, 'inscripcion.html')


def contacto(request):
    return render(request, 'contacto.html')


def multimedia(request):
    from .models import MediaItem

    media_items = MediaItem.objects.filter(published=True)
    return render(request, 'multimedia.html', {
        'media_items': media_items,
    })


def upload_media(request):
    from .forms import MediaItemForm

    success = False
    if request.method == 'POST':
        form = MediaItemForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            success = True
            form = MediaItemForm()
    else:
        form = MediaItemForm()

    return render(request, 'upload_media.html', {
        'form': form,
        'success': success,
    })
