from django.contrib import admin
from django import forms
from django.db import models
from django.utils.safestring import mark_safe

from .models import *

admin.site.site_header = 'Restaurant'
admin.site.site_title = 'Restaurant'


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    exclude = ('user',)
    readonly_fields = ('created_at',)

    formfield_overrides = {
        models.TextField:{
            'widget':forms.Textarea(attrs={
                'rows':3,
                'cols':40,
            })
        }
    }

@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'description',
        'composition',
        'price',
        'get_image',
        'category',
        'created_at',
    )

    list_filter = ('category',)
    list_display_links = ('name',)
    list_editable = ('category','price',)
    search_fields = ('name','description', 'category__name',)
    readonly_fields = ('created_at',)
    save_on_top = True

    inlines = [
        CommentInline
    ]
    @admin.display(description='Rasmi')
    def get_image(self,food):
        if food.image:
            return mark_safe(
                f'<img src="{food.image.url}" width="80px">'


            )
        return '-'

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Comment)    
class CommentAdmin(admin.ModelAdmin):
    list_display = ('food', 'user', 'created_at', )
    list_filter = ('created_at',)
    search_fields = ('text', 'food__name', 'user__username')
    readonly_fields = ('created_at',)


@admin.register(FoodMark)
class FoodMarkAdmin(admin.ModelAdmin):
    list_display = ('food','user')
    search_fields = ('food__name', 'user__username')