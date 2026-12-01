from django.shortcuts               import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http                    import HttpRequest, HttpResponse
from .forms                         import InspectionForm, ReturnForm, CorrectionForm
from .models                        import Inspection
from django.db                      import transaction
from employees.models               import Employee
from rentals.models                 import Rental
from django.contrib                 import messages
from django.views.decorators.http import require_POST

# Create your views here.

@login_required
@transaction.atomic
def add_inspection(request: HttpRequest) -> HttpResponse:

    data = request.POST if request.method == "POST" else None
    form = ReturnForm(
        data, request.FILES or None,
        instance=Inspection(type=Inspection.Type.RETURN),
    )
    form.fields["employee"].queryset = Employee.objects.filter(isactive=True)
    form.fields["rental"].queryset = Rental.objects.filter(
        status=Rental.Status.OPEN
    ).exclude(inspections__type=Inspection.Type.RETURN)

    if request.method == "POST" and form.is_valid():
        f = form.save(commit=False)
        rental = get_object_or_404(Rental.objects.select_for_update(), pk=f.rental_id)

        if rental.status != Rental.Status.OPEN or rental.inspections.filter(type=f.type).exists():
            form.add_error("rental", "A locação já foi encerrada ou já tem devolução.")
        elif f.mileage < rental.reservation.vehicle.current_km:
            form.add_error("mileage", "A quilometragem é menor que a atual do veículo.")
        else:
            f.save()
            form.save_m2m()
            return redirect("inspections:list_inspections")

    template_name = "inspections/add_inspection.html"
    
    context       = {
        "form": form
    }
    return render(request, template_name, context)

@login_required
def list_inspections(request: HttpRequest) -> HttpResponse:
    template_name = "inspections/list_inspections.html"
    inspections   = Inspection.objects.select_related("rental", "employee").all()
    context = {
        "inspections" : inspections,
    }
    return render(request, template_name, context)

@login_required
@transaction.atomic
def edit_inspection(request: HttpRequest, id: int) -> HttpResponse:
    rows = Inspection.objects.select_related("rental")
    if request.method == "POST":
        rows = rows.select_for_update()
    inspection = get_object_or_404(rows, id=id)

    if inspection.rental.status != Rental.Status.OPEN:
        messages.error(request, "A locação já foi encerrada.")
        return redirect("inspections:list_inspections")
    if request.method == "POST":
        form = CorrectionForm(request.POST, request.FILES, instance=inspection)
        if form.is_valid():
            form.save()
            return redirect("inspections:list_inspections")
    else:
        form = CorrectionForm(instance=inspection)

    template_name = "inspections/add_inspection.html"
    context = {"form": form}
    return render(request, template_name, context)
    template_name = "inspections/add_inspection.html"
    form          = InspectionForm(instance = inspection)
    context       = {
        "form": form
    }
    return render(request, template_name, context)

@login_required
@require_POST
@transaction.atomic
def delete_inspection(request: HttpRequest, id: int) -> HttpResponse:
    rows = Inspection.objects.select_related("rental").select_for_update()
    inspection = get_object_or_404(rows, id=id)

    if inspection.type == Inspection.Type.RETURN and inspection.rental.status == Rental.Status.OPEN:
        inspection.delete()
    else:
        messages.error(request, "Só é possível excluir a devolução de uma locação aberta.")

    return redirect("inspections:list_inspections")
