from django.contrib import admin
from .models import Plant, Country, Comment


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'scientific_name',
        'category',
        'is_edible',
        'created_at',
    )

    list_filter = ('category', 'is_edible', 'countries')
    search_fields = ('name', 'scientific_name')
    filter_horizontal = ('countries',)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'plant', 'created_at')
    search_fields = ('full_name', 'content')