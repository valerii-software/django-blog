from django.conf.urls import patterns, url

urlpatterns = patterns('blog.views',
    url(r'^$', 'post_list', name='post_list'),
    url(r'^post/(?P<post_id>\d+)/$', 'post_detail', name='post_detail'),
    url(r'^tag/(?P<tag_id>\d+)/$', 'tag_posts', name='tag_posts'),
)
