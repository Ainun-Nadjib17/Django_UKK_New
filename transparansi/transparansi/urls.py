from django.contrib import admin
from django.urls import path
from keuangan import views

# Tambahkan ini ⬇️
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('pembayaran/', views.pembayaran_page, name='pembayaran'),
    path('dukungan/', views.dukungan_page, name='dukungan'),
    path('tentang-kami/', views.tentang_kami, name='tentang_kami'),
    path('api/traffic/', views.dashboard_data, name='get_traffic_data'),
    path('dashboard/data/', views.dashboard_data, name='dashboard_data'),
    
]

# Tambahkan ini ⬇️
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
