from django.http import Http404
from django.shortcuts import get_object_or_404, render
from .models import Animal

CONTINENTS = {
    "africa": {"name": "Africa", "regions": ["Africa"], "class_name": "africa"},
    "asia": {"name": "Asia", "regions": ["Asia"], "class_name": "asia"},
    "europe": {"name": "Europe", "regions": ["Europe"], "class_name": "europe"},
    "antarctica": {"name": "Antarctica", "regions": ["Antarctica"], "class_name": "antarctica"},
    "north-america": {
        "name": "North America",
        "regions": ["North America"],
        "class_name": "north-america",
    },
    "south-america": {
        "name": "South America",
        "regions": ["South America"],
        "class_name": "south-america",
    },
    "oceania": {"name": "Oceania", "regions": ["Oceania", "Australia"], "class_name": "oceania"},
}


def search_animals(animals, query):
    if not query:
        return animals
    return animals.filter(name__icontains=query)


def home(request):
    featured_animals = list(Animal.objects.filter(featured=True)[:3])
    if len(featured_animals) < 3:
        featured_ids = [animal.pk for animal in featured_animals]
        remaining = 3 - len(featured_animals)
        featured_animals.extend(
            Animal.objects.exclude(pk__in=featured_ids)[:remaining]
        )
    return render(request, "animals/home.html", {"featured_animals": featured_animals})


def zoo_map(request):
    return render(request, "animals/map.html")


def tickets(request):
    return render(request, "animals/tickets.html")


def support(request):
    return render(request, "animals/support.html")


def food_areas(request):
    return render(request, "animals/food.html")


def attractions(request):
    return render(request, "animals/attractions.html")


def kids_play(request):
    return render(request, "animals/kids_play.html")


def continent_select(request):
    continent_choices = []
    for slug, continent in CONTINENTS.items():
        count = Animal.objects.filter(continent__in=continent["regions"]).count()
        continent_choices.append({**continent, "slug": slug, "count": count})
    return render(request, "animals/continent_select.html", {"continents": continent_choices})


def continent_animals(request, slug):
    continent = CONTINENTS.get(slug)
    if continent is None:
        raise Http404("That continent could not be found.")
    query = request.GET.get("q", "").strip()
    animals = search_animals(
        Animal.objects.filter(continent__in=continent["regions"]), query
    )
    return render(request, "animals/continent_detail.html", {
        "continent": continent,
        "continent_slug": slug,
        "animals": animals,
        "query": query,
    })


def animal_list(request):
    animals = Animal.objects.all()
    query = request.GET.get("q", "").strip()
    continent = request.GET.get("continent", "").strip()
    animals = search_animals(animals, query)
    if continent:
        animals = animals.filter(continent__iexact=continent)
    continents = Animal.objects.order_by("continent").values_list("continent", flat=True).distinct()
    return render(request, "animals/animal_list.html", {
        "animals": animals, "continents": continents, "selected_continent": continent,
        "query": query,
    })


def animal_detail(request, slug):
    animal = get_object_or_404(Animal, slug=slug)
    return render(request, "animals/animal_detail.html", {"animal": animal})
