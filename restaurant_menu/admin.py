from django.contrib import admin
from .models import item


class MenuItems(admin.ModelAdmin):
    list_display = ("meal", "status")
    list_filter = ("status",)
    search_fields = ("meal", "status")

admin.site.register(item, MenuItems)