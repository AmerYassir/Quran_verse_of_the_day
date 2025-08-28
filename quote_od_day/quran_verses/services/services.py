import json
from quran_verses.models import QuranVerse,Translation
import requests
import os
from django.conf import settings
from quran_verses.models import Surah

class QuranVersesService:
    """
    Service class for Quran verses operations.
    """

    def __init__(self):
        """
        Initialize the QuranVersesService.
        """
        pass
    

    def get_all_verses(self):
        """
        Retrieve all Quran verses.
        """
        pass

    def get_verse(self, ayah_number, surah_number):
        """
        Retrieve a specific Quran verse by its ID.
        """
        ayah= QuranVerse.objects.filter(surah_number=surah_number, ayah_number=ayah_number).first()
    
    @staticmethod
    def get_verse_by_number(ayah_number, lang='ar'):
        """
        Retrieve a specific Quran verse by its number.
        """
        ayah_number %= 6235
        if ayah_number == 0:
            ayah_number = 6235
        print(f"Fetching verse number: {ayah_number} in language: {lang}")
        ayah= QuranVerse.objects.filter(general_ayah_number=ayah_number).first()
        if lang!='ar':
            print(ayah.id)
            print(lang)
            language=Translation.LANGUAGE_CHOICES_MAPPING[lang]
            translated_ayah = Translation.objects.filter(verse=ayah.id,language=language).first()
            print(translated_ayah)
            ayah.text=translated_ayah.text
        return ayah

    def get_verses_by_surah(self, surah_number):
        """
        Retrieve all verses from a specific Surah.
        """
        pass

    def get_verses_by_range(self, start_ayah, end_ayah, surah_number):
        """
        Retrieve verses within a specific range in a Surah.
        """
        pass

    @staticmethod
    def get_random_verse_index():
        """
        Retrieve a random Quran verse.
        """
        return QuranVerse.select_random_verse(just_index=True)
        