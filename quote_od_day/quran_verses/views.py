from django.shortcuts import render,redirect
from quran_verses.services.services import QuranVersesService

def quran_verses_of_the_day(request,lang):
    # This view can be used to display a verse of the day
    # For now, we will just return a placeholder message
    random_index = QuranVersesService.get_random_verse_index()
    print(f"Redirecting to random verse index: {random_index} in language: {lang}")
    return redirect(f'/quran_verses/verse/{lang}/{random_index}')

def get_verse_by_number(request, lang, verse_num):
    print(f"Requested verse number: {verse_num} in language: {lang}")
    verse = QuranVersesService.get_verse_by_number(verse_num, lang)
    if verse:
        context = {
            'surah_name': verse.surah.name,
            'verse_number': verse.ayah_number,
            'verse_text_arabic': verse.text,
            # 'translation': verse.translation,
            'revelation_type': verse.surah.revelation_type,
            'verse_count': verse.surah.ayah_count
        }
        return render(request, 'quran_verses/verse_of_the_day.html', context)
    else:
        return render(request, 'quran_verses/verse_not_found.html', {'verse_num': verse_num})