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


