from django.contrib import admin
from django.urls import path
from main.views import index
from django.conf import settings
from django.conf.urls.static import static
from main.views import item_detail

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='home'),
    path('item/<int:pk>/', item_detail, name='item_detail'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)