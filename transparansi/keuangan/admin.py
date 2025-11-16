from django.contrib import admin
from .models import Pembayaran, DukunganSosial, SisaAnggaran, KegiatanGuru, KegiatanOrtuSiswa

class DukunganSosialAdmin(admin.ModelAdmin):
    list_display = ('deskripsi', 'jumlah', 'nama_siswa', 'kelas', 'nama_ortu', 'tanggal')
    fields = (
        'deskripsi',
        'jumlah',
        'nama_siswa',
        'kelas',
        'nama_ortu',
        'keterangan',
        'bukti_gambar',
    )

class PembayaranAdmin(admin.ModelAdmin):
    list_display = ('nama_pembayar', 'jumlah', 'nama_siswa', 'kelas', 'nama_ortu', 'tanggal')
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

admin.site.register(Pembayaran, PembayaranAdmin)
admin.site.register(DukunganSosial, DukunganSosialAdmin)
admin.site.register(SisaAnggaran)
admin.site.register(KegiatanGuru)
admin.site.register(KegiatanOrtuSiswa)
