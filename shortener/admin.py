from django.contrib import admin
from .models import ShortLink


@admin.register(ShortLink)
class ShortLinkAdmin(admin.ModelAdmin):
    fields = ('user', 'orginal_link', )
    list_display = ('user', 'short_code', 'orginal_link', 'click_count', 'created_at')
    list_filter = ('created_at', )
    list_display_links = ('short_code', )