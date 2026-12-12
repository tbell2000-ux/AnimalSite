from django.urls import path
from . import views

app_name = "animals"
urlpatterns = [
    path("", views.home, name="home"),
    path("animals/", views.animal_list, name="list"),
    path("continents/", views.continent_select, name="continents"),
    path("continents/<slug:slug>/", views.continent_animals, name="continent_detail"),
    path("animals/<slug:slug>/", views.animal_detail, name="detail"),
]
