from django.contrib import admin
from blog.models import Post, Comment, Tag


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'pub_date')
    filter_horizontal = ('tags',)


class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'post', 'pub_date')


class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)


admin.site.register(Post, PostAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Tag, TagAdmin)
