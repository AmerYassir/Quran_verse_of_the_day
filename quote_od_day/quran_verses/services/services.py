import json
from quran_verses.models import QuranVerse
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

    def get_random_verse(self):
        """
        Retrieve a random Quran verse.
        """
        pass


class QuranWebLoader:
    """
    Class to load Quran verses from a web source.
    """

    def __init__(self, baseurl=settings.QURAN_API_BASE_URL,endpoint="surah"):
        """
        Initialize the QuranWebLoader with a URL.
        """
        self.baseurl = baseurl
        self.endpoint = endpoint


    def _fetch_quran(self):
        """
        Fetch Quran verses and surahs from the specified URL.
        """
        url= os.path.join(self.baseurl, self.endpoint)
        try:
            response = requests.get(url)
            response.raise_for_status()
            parsed_response = response.json()  # Assuming the response is in JSON format
            # with open('../quran.json', 'r') as json_file:
            #     parsed_response = json.load(json_file)
            if 'data' in parsed_response:
                return parsed_response['data']
            
            return None
        except requests.RequestException as e:
            print(f"Error fetching verses: {e}")
            return None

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
        print(f"parsed surah {parsed_surah }")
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
            return len(created_surahs)  # Return the number of created Surahs
        except Exception as e:
            print(f"Error saving Surahs: {e}")
            return None
        
    def _save_verses(self, parsed_verses=None):
        """
        Save a Quran verse to the database.
        """
        verses_objects=[
            QuranVerse(
                general_ayah_number=verse['general_ayah_number'],
                ayah_number=verse['ayah_number'],
                surah_number=verse['surah_number'],
                text=verse['text'],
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
        surahs_count = self._save_surahs(parsed_surahs)  # Your fetch function
        verses_count = self._save_verses(parsed_verses) 
        if not surahs_count :
            raise Exception('error while saving surahs')
        if not verses_count :
            raise Exception('error while saving verses')
        return surahs_count, verses_count