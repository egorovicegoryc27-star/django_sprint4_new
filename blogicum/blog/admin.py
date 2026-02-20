from django.contrib import admin
from .models import Category, Location, Post, Comment


class PostInline(admin.StackedInline):
    model = Post
    extra = 0


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_published', 'created_at')
    list_editable = ('is_published',)
    prepopulated_fields = {'slug': ('title',)}
    inlines = [PostInline]
    search_fields = ('title', 'description')
    list_filter = ('is_published',)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published', 'created_at')
    list_editable = ('is_published',)
    search_fields = ('name',)
    list_filter = ('is_published',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'author', 'category', 'location', 
        'is_published', 'pub_date', 'created_at'
    )
    list_editable = ('is_published', 'category', 'location')
    list_filter = ('is_published', 'category', 'location', 'author', 'pub_date')
    search_fields = ('title', 'text')
    date_hierarchy = 'pub_date'
    raw_id_fields = ('author',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'text', 'author', 'image')
        }),
        ('Даты', {
            'fields': ('pub_date', 'created_at', 'updated_at')
        }),
        ('Классификация', {
            'fields': ('category', 'location', 'is_published')
        }),
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'text_short', 'created_at', 'updated_at')
    list_filter = ('author', 'created_at')
    search_fields = ('text', 'author__username', 'post__title')
    readonly_fields = ('created_at', 'updated_at')
    
    def text_short(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text
    text_short.short_description = 'Текст комментария'