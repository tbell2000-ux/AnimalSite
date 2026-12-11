from django.urls import path
from . import views

app_name = "animals"
urlpatterns = [
    path("", views.home, name="home"),
    path("animals/", views.animal_list, name="list"),
    path("animals/<slug:slug>/", views.animal_detail, name="detail"),
]
