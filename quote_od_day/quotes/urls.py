from django.urls import path
from . import views

urlpatterns = [
    path('random/', views.quote_of_the_day, name='random_quote'),
]