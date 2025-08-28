from abc import abstractmethod
import json
from quran_verses.models import QuranVerse,Translation
import requests
import os
from django.conf import settings
from quran_verses.models import Surah

class QuranWebLoaderBase:
    """
    Base abstract Class to load Quran verses from a web source.
    """

    def __init__(self, baseurl=settings.QURAN_API_BASE_URL,endpoint="surah",lang="ar",translator=None):
        """
        Initialize the QuranWebLoader with a URL.
        """
        self.translator = translator
        self.lang = lang
        self.baseurl = baseurl
        self.endpoint = endpoint

    @abstractmethod
    def _fetch_quran(self):
        """
        Fetch Quran verses and surahs from the specified URL.
        """
        url= os.path.join(self.baseurl, self.endpoint)
        try:
            response = requests.get(url)
            response.raise_for_status()
            parsed_response = response.json()  # Assuming the response is in JSON format
            #for fast testing
            # with open('/home/amer_abdaljalil/qoute_pro/quran.json', 'r') as file:
            #     parsed_response = json.load(file)
            
            if 'data' in parsed_response:
                return parsed_response['data']
            
            return None
        except requests.RequestException as e:
            print(f"Error fetching verses: {e}")
            return None

    @abstractmethod
    def _parse_surah(self, surah):
        """
        Parse the fetched response to extract Surahs.
        """
        pass

    @abstractmethod
    def _parse_verse(self, verse,surah_number):
        """
        Parse the fetched response to extract Quran verses.
        """
        pass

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
    
    def _save_surahs(self,parsed_surahs=None):
        """
        Save a Surah to the database.
        """
        surahs_objects=[
            Surah(
                number=surah['number'],
                name=surah['name'],
                english_name=surah['english_name'],
                english_name_translation=surah['english_name_translation'],
                revelation_type=surah['revelation_type'],
                ayah_count=surah['ayah_count']
            ) for surah in parsed_surahs
        ]
        print(f"Saving {len(surahs_objects)} Surahs to the database...")
        print(f"Surahs objects: {surahs_objects}")
        try:
            created_surahs = Surah.objects.bulk_create(surahs_objects)
            surahs_ids={surah.number: surah.id for surah in created_surahs}
            return len(created_surahs), surahs_ids # Return the number of created Surahs
        except Exception as e:
            print(f"Error saving Surahs: {e}")
            return None
        
    def _save_verses(self, parsed_verses=None,surahs_ids=None):
        """
        Save a Quran verse to the database.
        """
        verses_objects=[
            QuranVerse(
                general_ayah_number=verse['general_ayah_number'],
                ayah_number=verse['ayah_number'],
                surah_number=verse['surah_number'],
                text=verse['text'],
                surah_id=surahs_ids.get(verse['surah_number'])
            ) for verse in parsed_verses
        ]
        print(f"Saving {len(verses_objects)} verses to the database...")
        print(f"Verses objects: {verses_objects}")
        try:
            created_verses = QuranVerse.objects.bulk_create(verses_objects)
            return len(created_verses)  # Return the number of created verses
        except Exception as e:
            print(f"Error saving verses: {e}")
            return None
        

    def fetch_and_save_quran(self):
        """
        external use method 
        Usage: fetch ,parse and save surahs into Surah model, and verses into QuranVerse model
        """
        parsed_surahs,parsed_verses = self._parse_quran()
        surahs_count,surahs_ids = self._save_surahs(parsed_surahs)  # Your fetch function
        verses_count = self._save_verses(parsed_verses,surahs_ids) 
        if not surahs_count :
            raise Exception('error while saving surahs')
        if not verses_count :
            raise Exception('error while saving verses')
        return surahs_count, verses_count
    
    def add_translation(self):
        parsed_surahs,parsed_verses = self._parse_quran()
        print(Translation.LANGUAGE_CHOICES_MAPPING[self.lang])
        translation_objects=[
            Translation(
                verse_id=QuranVerse.objects.get(general_ayah_number=verse['general_ayah_number']).id,
                language=Translation.LANGUAGE_CHOICES_MAPPING[self.lang],
                text=verse.get('text',''),
                translator=self.translator if self.translator else None
            ) for verse in parsed_verses
        ]
        try:
            created_verses = Translation.objects.bulk_create(translation_objects)
            return len(created_verses)  # Return the number of created verses
        except Exception as e:
            print(f"Error saving verses: {e}")
            return None