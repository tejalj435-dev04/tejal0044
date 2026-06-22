from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from flask import views
from store import views # Replace 'store' with whatever your app folder is named
# Admin site branding
admin.site.site_header = "CHEMIST ONLINE ADMIN"

urlpatterns = [
    path('admin/order/<int:order_id>/invoice/', views.download_invoice, name='admin_order_invoice'),
    # 1. The Django Admin Panel
    path('admin/', admin.site.urls),
    path('', include('store.urls')),
   
]

# Standard way to handle images in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)