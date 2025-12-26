from . import views
from django.urls import path
from django.views.generic.base import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
	path('', views.index,name='home_index'),
	path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain')),
	path('sitemap.xml', TemplateView.as_view(template_name='sitemap.xml', content_type='text/xml')),
]