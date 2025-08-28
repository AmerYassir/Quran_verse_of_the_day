from django.urls import path
from . import views

urlpatterns = [
    path('verse/<str:lang>/<int:verse_num>/', views.get_verse_by_number, name='verse-by-number'),
    path('verse/<str:lang>/random/', views.quran_verses_of_the_day, name='random-verse'),
    # Optional: Add support for surah:verse format
    # path('verse/<str:lang>/<int:surah_num>:<int:verse_num>/', views.get_verse_by_surah_verse, name='verse-by-surah-verse'),
]