from django.urls import path
from . import views

app_name = "animals"
urlpatterns = [
    path("", views.home, name="home"),
    path("map/", views.zoo_map, name="map"),
    path("tickets/", views.tickets, name="tickets"),
    path("support/", views.support, name="support"),
    path("food/", views.food_areas, name="food"),
    path("attractions/", views.attractions, name="attractions"),
    path("kids-play/", views.kids_play, name="kids_play"),
    path("animals/", views.animal_list, name="list"),
    path("continents/", views.continent_select, name="continents"),
    path("continents/<slug:slug>/", views.continent_animals, name="continent_detail"),
    path("animals/<slug:slug>/", views.animal_detail, name="detail"),
]
