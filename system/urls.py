from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from system import settings


urlpatterns = [
	path('', include('home.urls'), name='home'),
    path('admin/', admin.site.urls),
    path('dashboard/', include('dashboard.urls')),
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
