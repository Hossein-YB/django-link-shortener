from django.contrib import admin
from .models import ShortLink


@admin.register(ShortLink)
class ShortLinkAdmin(admin.ModelAdmin):
    fields = ('user', 'original_link', )
    list_display = ('user', 'short_code', 'original_link', 'is_active', 'click_count', 'created_at')
    list_filter = ('created_at', 'is_active')
    list_editable = ('is_active',)
    search_fields = ('short_code', 'original_link')
    list_display_links = ('short_code', )