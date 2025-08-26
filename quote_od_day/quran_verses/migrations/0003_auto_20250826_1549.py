from django.db import migrations, models
import django.db.models.deletion

def copy_surah_number_to_foreign_key(apps, schema_editor):
    Verse = apps.get_model('quran_verses', 'QuranVerse')
    Surah = apps.get_model('quran_verses', 'Surah')

    # Create a mapping of surah number to Surah instance
    surah_map = {surah.number: surah for surah in Surah.objects.all()}

    for verse in Verse.objects.all():
        if verse.surah_number in surah_map:
            verse.surah_id = surah_map[verse.surah_number].id
        else:
            # Handle missing surahs — maybe create one?
            surah = Surah.objects.create(number=verse.surah_number, name=f"Surah {verse.surah_number}")
            verse.surah_id = surah.id
        verse.save()

def reverse_func(apps, schema_editor):
    # Reverse is tricky, but for safety you might skip or log
    pass

class Migration(migrations.Migration):
    dependencies = [
        ('quran_verses', '0002_quranverse_general_ayah_number'),  # Set correct dependency
    ]

    operations = [
        # Step 1: Add the new foreign key field, allow NULL temporarily
        migrations.AddField(
            model_name='QuranVerse',
            name='surah',
            field=models.ForeignKey(
                to='quran_verses.Surah',
                on_delete=django.db.models.deletion.CASCADE,
                null=True,  # Allow null temporarily
                blank=True
            ),
        ),
        # Step 2: Populate the new field using surah_number
        migrations.RunPython(copy_surah_number_to_foreign_key, reverse_func),
        
        # Step 3: Make the field non-nullable (if you want it required)
        migrations.AlterField(
            model_name='QuranVerse',
            name='surah',
            field=models.ForeignKey(
                to='quran_verses.Surah',
                on_delete=django.db.models.deletion.CASCADE,
                null=False,
                blank=False
            ),
        ),
        
        # Step 4 (Optional): Remove the old surah_number field
        # migrations.RemoveField(
        #     model_name='QuranVerse',
        #     name='surah_number',
        # ),
    ]