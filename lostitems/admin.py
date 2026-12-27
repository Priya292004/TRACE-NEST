from django.contrib import admin
from .models import ItemCategory, LostItemReport


@admin.register(ItemCategory)
class ItemCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)


@admin.register(LostItemReport)
class LostItemReportAdmin(admin.ModelAdmin):
    list_display = (
        "reference", "item_name", "category", "owner", "last_seen_date",
        "status", "submitted_at",
    )
    list_filter = ("status", "category", "submitted_at")
    search_fields = ("reference", "item_name", "description", "owner__username")
    readonly_fields = ("reference", "submitted_at", "updated_at")
