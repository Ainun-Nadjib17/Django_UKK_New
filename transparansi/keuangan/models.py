from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


def kegiatan_guru(request):
    data = KegiatanGuru.objects.all().order_by('-tanggal')
    return render(request, 'kegiatan_guru.html', {'data': data})

def kegiatan_ortu(request):
    data = KegiatanOrtuSiswa.objects.all().order_by('-tanggal')
    return render(request, 'kegiatan_ortu.html', {'data': data})

class Pembayaran(models.Model):
    nama_pembayar = models.CharField(max_length=100)
    jumlah = models.IntegerField()
    tanggal = models.DateField()
    nama_siswa = models.CharField(max_length=100, null=True, blank=True)
    kelas = models.CharField(max_length=10, null=True, blank=True)
    nama_ortu = models.CharField(max_length=100, null=True, blank=True)
    keterangan = models.TextField(null=True, blank=True)
    bukti_gambar = models.ImageField(upload_to='bukti_pembayaran/', null=True, blank=True)

    def __str__(self):
        return f"{self.nama_pembayar} - {self.jumlah}"


class DukunganSosial(models.Model):
    deskripsi = models.CharField(max_length=255)
    jumlah = models.IntegerField()
    tanggal = models.DateField(auto_now_add=True)
    nama_siswa = models.CharField(max_length=100, null=True, blank=True)
    kelas = models.CharField(max_length=10, null=True, blank=True)
    nama_ortu = models.CharField(max_length=100, null=True, blank=True)
    keterangan = models.TextField(null=True, blank=True)
    bukti_gambar = models.ImageField(upload_to='bukti_dukungan/', null=True, blank=True)

    def __str__(self):
        return self.deskripsi


class SisaAnggaran(models.Model):
    total_anggaran = models.IntegerField()
    sisa = models.IntegerField()
    update_terakhir = models.DateField(auto_now=True)

    def __str__(self):
        return f"Sisa: {self.sisa}"


class KegiatanGuru(models.Model):
    nama_kegiatan = models.CharField(max_length=200)
    pengeluaran = models.IntegerField()
    tanggal = models.DateField()

    def __str__(self):
        return self.nama_kegiatan


class KegiatanOrtuSiswa(models.Model):
    nama_kegiatan = models.CharField(max_length=200)
    pengeluaran = models.IntegerField()
    tanggal = models.DateField()

    def __str__(self):
        return self.nama_kegiatan


# ProfilSiswa di level atas
class ProfilSiswa(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nama_siswa = models.CharField(max_length=100)
    nama_ortu = models.CharField(max_length=100)

    def __str__(self):
        return self.nama_siswa


# Signal: buat profil otomatis ketika user dibuat
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        ProfilSiswa.objects.create(user=instance, nama_siswa=instance.username, nama_ortu='')


# Signal: save profil hanya kalau profil ada
@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'profilsiswa'):
        instance.profilsiswa.save()
