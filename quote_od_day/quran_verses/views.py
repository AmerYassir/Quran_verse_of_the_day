from django.shortcuts import render
from quran_verses.services.services import QuranVersesService

def quran_verses_of_the_day(request):
    # This view can be used to display a verse of the day
    # For now, we will just return a placeholder message
    random_verse=QuranVersesService.get_random_verse()
    print(random_verse)
    print(type(random_verse))
    context = {
            'surah_name': random_verse.surah.name,
            'verse_number': random_verse.ayah_number,
            'verse_text_arabic': random_verse.text,
            # 'translation': random_verse.translation,
            'revelation_type': random_verse.surah.revelation_type,
            'verse_count': random_verse.surah.ayah_count
        }
    return render(request, 'quran_verses/verse_of_the_day.html', context)