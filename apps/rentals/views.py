from django.shortcuts               import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http                    import HttpRequest, HttpResponse
from .forms                         import RentalForm
from .models                        import Rental

# Create your views here.
@login_required
def add_rental(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = RentalForm(request.POST, request.FILES)
        if form.is_valid():
            f = form.save(commit = False)
            f.save()
            form.save_m2m()
            return redirect("rentals:list_rentals")

    template_name = "rentals/add_rental.html"
    form          = RentalForm()
    context       = {
        "form": form
    }
    return render(request, template_name, context)

@login_required
def list_rentals(request: HttpRequest) -> HttpResponse:
    template_name = "rentals/list_rentals.html"
    rentals   = Rental.objects.select_related("reservation", "opened_by", "closed_by").all()
    context = {
        "rentals" : rentals,
    }
    return render(request, template_name, context)

@login_required
def edit_rental(request: HttpRequest, id: int) -> HttpResponse:
    rental = get_object_or_404(Rental, id = id)
    if request.method == "POST":
        form = RentalForm(request.POST, request.FILES, instance = rental)
        if form.is_valid():
            form.save()
            return redirect("rentals:list_rentals")

    template_name = "rentals/add_rental.html"
    form          = RentalForm(instance = rental)
    context       = {
        "form": form
    }
    return render(request, template_name, context)

@login_required
def delete_rental(request: HttpRequest, id: int) -> HttpResponse:
    rental = Rental.objects.get(id = id)
    rental.delete()
    return redirect("rentals:list_rentals")
