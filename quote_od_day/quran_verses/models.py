from django.db import models

# Create your models here.
class QuranVerse(models.Model):
    text = models.TextField()
    translation = models.TextField(blank=True, null=True)
    surah_number = models.PositiveIntegerField()
    ayah_number = models.PositiveIntegerField()
    general_ayah_number = models.PositiveIntegerField()


    def __str__(self):
        return f"Surah {self.surah_number}, Ayah {self.ayah_number}: {self.text}"
    
    class Meta:
        ordering = ['surah_number', 'ayah_number']
        unique_together = ('surah_number', 'ayah_number')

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

