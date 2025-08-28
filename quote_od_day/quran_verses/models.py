import random
from django.db import models

class Surah(models.Model):
    name = models.CharField(max_length=100)
    number = models.PositiveIntegerField(unique=True)
    ayah_count = models.PositiveIntegerField()
    revelation_type = models.CharField(max_length=50, blank=True, null=True)
    english_name = models.CharField(max_length=100, blank=True, null=True)
    english_name_translation = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Surah {self.number}: {self.name}"
    
    class Meta:
        ordering = ['number']
# Create your models here.
class QuranVerse(models.Model):
    text = models.TextField()
    translation = models.TextField(blank=True, null=True)
    surah_number = models.PositiveIntegerField()
    ayah_number = models.PositiveIntegerField()
    general_ayah_number = models.PositiveIntegerField()
    surah = models.ForeignKey(
        Surah, 
        on_delete=models.CASCADE,  # If surah is deleted, all its verses are deleted
        related_name='verses'      # Access verses from surah: surah.verses.all()
    )

    @staticmethod
    def select_random_verse(just_index=False):
        """
        Select a random quote from the database.
        """
        # Count all verses
        count = QuranVerse.objects.all().count()
        # If there are no verses, return an empty response with a 404 status code
        if count == 0:
            return None
        
        random_index = random.randint(0, count - 1)
        # Get that random quote
        if just_index:
            return random_index
        random_verse = QuranVerse.objects.all()[random_index]
        # Send the data as JSON
        return random_verse

    def __str__(self):
        return f"Surah {self.surah_number}, Ayah {self.ayah_number}: {self.text}"
    
    class Meta:
        ordering = ['surah_number', 'ayah_number']
        unique_together = ('surah_number', 'ayah_number')


class Translation(models.Model):
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('ur', 'Urdu'),
        ('fr', 'French'),
        ('es', 'Spanish'),
        ('id', 'Indonesian'),
        ('tr', 'Turkish'),
        # Add more as needed
    ]
    
    LANGUAGE_CHOICES_MAPPING = {
            'en': 'English',
            'ur': 'Urdu',
            'fr':'French',
            'es': 'Spanish',
            'id': 'Indonesian',
            'tr': 'Turkish',
            # Add more as needed
        }
    TRANSLATOR_CHOICES = [
        ('sahih_international', 'Sahih International'),
        ('yusuf_ali', 'Abdullah Yusuf Ali'),
        ('pickthall', 'Marmaduke Pickthall'),
        ('jawadi', 'Sayyid Ja\'far Subhani'),
        ('hamidullah', 'Muhammad Hamidullah'),
        # Add more translators
    ]

    verse = models.ForeignKey(QuranVerse, on_delete=models.CASCADE, related_name='translations')
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES)
    translator = models.CharField(max_length=50, choices=TRANSLATOR_CHOICES)
    text = models.TextField()

    class Meta:
        # Prevent duplicate translations for same verse+language+translator
        unique_together = ('verse', 'language', 'translator')
        verbose_name = "Translation"
        verbose_name_plural = "Translations"

    def __str__(self):
        return f"{self.get_language_display()} ({self.get_translator_display()}) - {self.verse}"