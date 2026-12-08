import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

# [CAVM] Q permite combinar condiciones con OR (|) y AND (&) dentro de filter().
from django.db.models import Q

from .models import Alumno
from .forms import AlumnoForm, RegistroForm

from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape


# [CAVM] Función auxiliar que usan el listado y el PDF, para aplicar el mismo criterio.
# Si hay término, filter() deja solo los alumnos cuyo nombre O apellidos lo contengan
# (icontains = contiene, sin distinguir mayúsculas).
def filtrar_alumnos_CAVM(termino_CAVM):
    alumnos_CAVM = Alumno.objects.all()
    if termino_CAVM:
        alumnos_CAVM = alumnos_CAVM.filter(
            Q(nombre__icontains=termino_CAVM) | Q(apellidos__icontains=termino_CAVM)
        )
    return alumnos_CAVM


# [CAVM] Lee el parámetro 'q' de la URL (?q=texto) con request.GET.get.
# Envía 'q' a la plantilla para que el campo conserve lo escrito.
def alumno_list(request):
    q_CAVM = request.GET.get('q', '').strip()
    alumnos_CAVM = filtrar_alumnos_CAVM(q_CAVM)
    return render(request, 'alumnos/alumno_list.html', {'alumnos': alumnos_CAVM, 'q': q_CAVM})


@login_required
def create_alumno(request):
    if request.method == 'POST':
        form_CAVM = AlumnoForm(request.POST)
        if form_CAVM.is_valid():
            form_CAVM.save()
            return redirect('alumno_list')
    else:
        form_CAVM = AlumnoForm()
    return render(request, 'alumnos/alumno_form.html', {'form': form_CAVM, 'titulo': 'Crear alumno'})


@login_required
def update_alumno(request, pk):
    alumno_CAVM = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        form_CAVM = AlumnoForm(request.POST, instance=alumno_CAVM)
        if form_CAVM.is_valid():
            form_CAVM.save()
            return redirect('alumno_list')
    else:
        form_CAVM = AlumnoForm(instance=alumno_CAVM)
    return render(request, 'alumnos/alumno_form.html', {'form': form_CAVM, 'titulo': 'Editar alumno'})


@login_required
def delete_alumno(request, pk):
    alumno_CAVM = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        alumno_CAVM.delete()
        return redirect('alumno_list')
    return render(request, 'alumnos/alumno_confirm_delete.html', {'alumno': alumno_CAVM})


# [CAVM] El PDF también lee 'q' y usa la misma función de filtrado,
# por lo que imprime solo los alumnos buscados.
def generar_pdf_alumno(request):
    q_CAVM = request.GET.get('q', '').strip()
    alumnos_CAVM = filtrar_alumnos_CAVM(q_CAVM)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="alumnos.pdf"'
    pdf = canvas.Canvas(response, pagesize=letter)
    pdf.setTitle("Reporte de Alumnos")

    width, height = letter
    pdf.drawString(100, height - 50, "Reporte de Alumnos")
    if q_CAVM:
        pdf.drawString(100, height - 65, f'Búsqueda: "{q_CAVM}"')

    # Encabezado de la tabla
    encabezados = ["Nombre", "Apellidos", "Fecha de Nac."]
    x_inicial = 100
    y = height - 80
    for i, encabezado in enumerate(encabezados):
        pdf.drawString(x_inicial + i * 150, y, encabezado)

    y -= 10
    pdf.line(100, y, width - 100, y)

    y -= 20
    for alumno in alumnos_CAVM:
        pdf.drawString(100, y, alumno.nombre)
        pdf.drawString(250, y, alumno.apellidos)
        pdf.drawString(400, y, str(alumno.fecha_nac))
        y -= 20

    fecha_generacion = datetime.date.today().strftime("%d-%m-%Y")
    pdf.drawString(30, 20, f"Fecha de generación: {fecha_generacion}")

    pdf.showPage()
    pdf.save()
    return response


def register(request):
    if request.method == 'POST':
        form_CAVM = RegistroForm(request.POST)
        if form_CAVM.is_valid():
            form_CAVM.save()
            return redirect('login')
    else:
        form_CAVM = RegistroForm()
    return render(request, 'alumnos/registration/register.html', {'form': form_CAVM})
def inicio_CAVM(request):
    # Página de inicio con CSS y efectos JavaScript
    return render(request, 'alumnos/inicio_CAVM.html')
