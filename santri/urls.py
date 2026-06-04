from django.urls import path
from . import views

urlpatterns = [
    path("biodata/", views.biodata, name="biodata"),
    path("jadwal/", views.jadwal, name="jadwal"),
    path("galeri/", views.galeri, name="galeri"),
    path("feedback/", views.feedback, name="feedback"),
]