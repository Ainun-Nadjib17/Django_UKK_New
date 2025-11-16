from django.db import models

class Pembayaran(models.Model):
    nama_pembayar = models.CharField(max_length=100)
    jumlah = models.IntegerField()
    tanggal = models.DateField()

    # Field tambahan agar sama seperti DukunganSosial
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

    # Field tambahan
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

