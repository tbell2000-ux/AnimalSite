from django.shortcuts import get_object_or_404, render
from .models import Animal


def home(request):
    featured_animals = Animal.objects.filter(featured=True)[:3]
    if not featured_animals:
        featured_animals = Animal.objects.all()[:3]
    return render(request, "animals/home.html", {"featured_animals": featured_animals})


def animal_list(request):
    animals = Animal.objects.all()
    continent = request.GET.get("continent", "").strip()
    if continent:
        animals = animals.filter(continent__iexact=continent)
    continents = Animal.objects.order_by("continent").values_list("continent", flat=True).distinct()
    return render(request, "animals/animal_list.html", {
        "animals": animals, "continents": continents, "selected_continent": continent,
    })


def animal_detail(request, slug):
    animal = get_object_or_404(Animal, slug=slug)
    return render(request, "animals/animal_detail.html", {"animal": animal})
