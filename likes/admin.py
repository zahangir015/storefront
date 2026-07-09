from django.contrib import admin

from .models import LikedItem


@admin.register(LikedItem)
class LikedItemAdmin(admin.ModelAdmin):
    list_display = ('user', 'content_type', 'object_id')
    search_fields = ('user__username',)
    list_filter = ('content_type',)
