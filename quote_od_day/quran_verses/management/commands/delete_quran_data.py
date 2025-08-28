from django.core.management.base import BaseCommand
from django.db import transaction
from quran_verses.models import QuranVerse,Surah,Translation

class Command(BaseCommand):
    help = 'Safely delete all objects from MyModel'
    
    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING(
            f'''This will delete ALL {Surah._meta.verbose_name_plural} 
            ({Surah.objects.count()} objects) and \n
            This will delete ALL {QuranVerse._meta.verbose_name_plural} 
            ({QuranVerse.objects.count()} objects) '''
        ))
        
        confirm = input('Are you absolutely sure? (type "YES" to confirm): ')
        if confirm != 'YES':
            self.stdout.write(self.style.WARNING('Operation cancelled'))
            return
        
        with transaction.atomic():
            surah_count, _ = Surah.objects.all().delete()
            verses_count, _ = QuranVerse.objects.all().delete()
            translation_count, _ = Translation.objects.all().delete()
        
        self.stdout.write(self.style.SUCCESS(f'Deleted {surah_count} surah objects'))
        self.stdout.write(self.style.SUCCESS(f'Deleted {verses_count} verse objects'))
        self.stdout.write(self.style.SUCCESS(f'Deleted {translation_count} translated verse objects'))