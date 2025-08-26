from django.urls import path
from . import views

urlpatterns = [
    path('random/', views.quran_verses_of_the_day, name='random_verse'),
]