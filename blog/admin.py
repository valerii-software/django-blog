from django.contrib import admin
from blog.models import Post, Comment


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'pub_date')


class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'post', 'pub_date')


admin.site.register(Post, PostAdmin)
admin.site.register(Comment, CommentAdmin)
