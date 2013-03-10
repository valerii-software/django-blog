from django.conf.urls import patterns, url

urlpatterns = patterns('blog.views',
    url(r'^$', 'post_list', name='post_list'),
    url(r'^post/(?P<post_id>\d+)/$', 'post_detail', name='post_detail'),
)
