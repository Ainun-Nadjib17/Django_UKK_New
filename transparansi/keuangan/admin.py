from django.contrib import admin
from .models import Pembayaran, DukunganSosial, SisaAnggaran, KegiatanGuru, KegiatanOrtuSiswa

# Admin untuk DukunganSosial
class DukunganSosialAdmin(admin.ModelAdmin):
    list_display = ('deskripsi', 'jumlah', 'nama_siswa', 'kelas', 'nama_ortu', 'tanggal')
    list_display_links = ('deskripsi',)  # klik deskripsi untuk edit
    actions = ['delete_selected']  # aktifkan delete massal
    fields = (
        'deskripsi',
        'jumlah',
        'nama_siswa',
        'kelas',
        'nama_ortu',
        'keterangan',
        'bukti_gambar',
    )

# Admin untuk Pembayaran
class PembayaranAdmin(admin.ModelAdmin):
    list_display = ('nama_pembayar', 'jumlah', 'nama_siswa', 'kelas', 'nama_ortu', 'tanggal')
    list_display_links = ('nama_pembayar',)  # klik nama_pembayar untuk edit
    actions = ['delete_selected']  # aktifkan delete massal
    fields = (
        'nama_pembayar',
        'jumlah',
        'tanggal',
        'nama_siswa',
        'kelas',
        'nama_ortu',
        'keterangan',
        'bukti_gambar',
    )

# Admin untuk Kegiatan Guru
class KegiatanGuruAdmin(admin.ModelAdmin):
    list_display = ('nama_kegiatan', 'pengeluaran', 'tanggal')
    list_display_links = ('nama_kegiatan',)
    actions = ['delete_selected']
    fields = (
        'nama_kegiatan',
        'pengeluaran',
        'tanggal'
    )

# Admin untuk Kegiatan Ortu Siswa
class KegiatanOrtuSiswaAdmin(admin.ModelAdmin):
    list_display = ('nama_kegiatan', 'pengeluaran', 'tanggal')
    list_display_links = ('nama_kegiatan',)
    actions = ['delete_selected']
    fields = (
        'nama_kegiatan',
        'pengeluaran',
        'tanggal'
    )


# Admin default untuk model lain agar bisa edit dengan klik list item
class DefaultAdmin(admin.ModelAdmin):
    list_display = ('__str__',)  # tampilkan nama objek
    list_display_links = ('__str__',)  # klik untuk edit
    actions = ['delete_selected']  # aktifkan delete massal 

# Daftarkan semua model di admin
admin.site.register(Pembayaran, PembayaranAdmin)
admin.site.register(DukunganSosial, DukunganSosialAdmin)
admin.site.register(SisaAnggaran, DefaultAdmin)
admin.site.register(KegiatanGuru, KegiatanGuruAdmin)
admin.site.register(KegiatanOrtuSiswa, KegiatanOrtuSiswaAdmin)
