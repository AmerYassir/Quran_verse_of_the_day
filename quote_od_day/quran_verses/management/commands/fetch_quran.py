import traceback
from django.core.management.base import BaseCommand
from django.conf import settings
from quran_verses.services.quran_web_loader.alquran_cloud_loader import AlQuranWebLoader  # Your functions

class Command(BaseCommand):
    help = 'Fetch verses and surahs from API and save them to database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--lang',
            type=str,
            choices=['en', 'ar', 'fr', 'es', 'de'],
            default='ar',
            help='Language code for the translation (default: ar)',
        )

    def handle(self, *args, **options):
        """
        Handle the command to fetch surahs from the Quran API and save them to the database.
        """
        self.stdout.write(self.style.SUCCESS('Starting to fetch surahs...'))
        # Ensure the base URL is set
        if not settings.QURAN_API_BASE_URL:
            self.stderr.write(self.style.ERROR('QURAN_API_BASE_URL is not set in settings!'))
            return
        if not settings.QURAN_API_BASE_URL.startswith('http'):
            self.stderr.write(self.style.ERROR('QURAN_API_BASE_URL must start with http or https!'))
            return
        self.stdout.write(self.style.SUCCESS(f'Using base URL: {settings.QURAN_API_BASE_URL}'))

        
        try:
            lang = options['lang']
            # Fetch surahs data (implement your logic elsewhere)
            loader = AlQuranWebLoader(baseurl=settings.QURAN_API_BASE_URL, endpoint=f'quran/{lang}.asad')

            saved_surahs_count, saved_verses_count = loader.fetch_and_save_quran()

            self.stdout.write(
                self.style.SUCCESS(f'Successfully processed {saved_surahs_count} surahs')
            )
            self.stdout.write(
                self.style.SUCCESS(f'Successfully processed {saved_verses_count} surahs')
            )
            
        except Exception as e:
            self.stderr.write(self.style.ERROR(f'Error: {e}'))
            self.stderr.write(self.style.ERROR(traceback.format_exc()))
            # Optional: raise CommandError(str(e)) if you want to stop execution
