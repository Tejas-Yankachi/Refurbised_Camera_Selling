from django.contrib import admin

from .models import Camera, ContactMessage, Review


@admin.register(Camera)
class CameraAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "highlight", "rating")
    list_filter = ("rating",)
    search_fields = ("name", "highlight", "short_description")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("user_name", "camera", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("user_name", "comment", "camera__name")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("created_at",)
