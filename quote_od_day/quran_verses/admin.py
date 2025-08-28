from django.contrib import admin
from .models import Surah,QuranVerse,Translation

admin.site.register(Surah)
admin.site.register(QuranVerse)

@admin.register(Translation)
class TranslationAdmin(admin.ModelAdmin):
    list_display = ('verse', 'language', 'translator', 'text_preview')
    list_filter = ('language', 'translator')
    search_fields = ['text', 'verse__arabic_text']

    def text_preview(self, obj):
        return obj.text[:60] + "..." if len(obj.text) > 60 else obj.text
    text_preview.short_description = "Translation"