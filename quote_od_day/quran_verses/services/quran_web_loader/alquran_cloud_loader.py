from quran_verses.services.quran_web_loader.base_loader import QuranWebLoaderBase

class AlQuranWebLoader(QuranWebLoaderBase):
    """
    derived class from base loader to load Quran verses from a https://alquran.cloud/api.
    """

    def _parse_surah(self, surah):
        """
        Parse the fetched response to extract Surahs.
        """
        parsed_surah = {}
        parsed_surah ={
            'number': surah['number'],
            'name': surah['name'],
            'english_name': surah['englishName'],
            'english_name_translation': surah['englishNameTranslation'],
            'revelation_type': surah['revelationType'],
            'ayah_count': len(surah['ayahs'])
        }
        # print(f"parsed surah {parsed_surah }")
        return parsed_surah
    
    def _parse_verse(self, verse,surah_number):
        """
        Parse the fetched response to extract Quran verses.
        """
        if not verse:
            return None
        parsed_verse = {}
        parsed_verse ={
            'ayah_number': verse['numberInSurah'],
            'general_ayah_number': verse['number'],
            'surah_number': surah_number,
            'text': verse['text'],
        }
        return parsed_verse

    def _parse_quran(self):
        """
        Parse the fetched response to extract Quran verses.
        """
        response = self._fetch_quran()
        if not response:
            return []
        parsed_surahs=[]
        parsed_verses = []
        for surah in response.get('surahs', []):
            parsed_surahs.append(self._parse_surah(surah))
            for verse in surah.get('ayahs', []):
                parsed_verses.append(self._parse_verse(verse,surah_number=surah['number']))
        return parsed_surahs,parsed_verses
    

