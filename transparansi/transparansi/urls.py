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
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('register/', views.register, name='register'),
    path('data_pengguna/', views.user_list, name='user_list'),
    path('users/edit/<int:user_id>/', views.edit_user, name='edit_user'),
    path('users/delete/<int:user_id>/', views.delete_user, name='delete_user'),
    path('profile/', views.my_profile, name='my_profile'),
    path('profile/edit/', views.edit_my_profile, name='edit_my_profile'),
    path('profile/delete/', views.delete_my_account, name='delete_my_account'),
    path('kegiatan_guru/', views.kegiatan_guru, name='kegiatan_guru'),
    path('kegiatan_ortu/', views.kegiatan_ortu, name='kegiatan_ortu'),

    
]

# Tambahkan ini ⬇️
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
