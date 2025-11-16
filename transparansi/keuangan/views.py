from django.shortcuts import render
from django.db.models.functions import TruncMonth
from django.db.models import Sum
from django.http import JsonResponse
from .models import Pembayaran, DukunganSosial, SisaAnggaran, KegiatanGuru, KegiatanOrtuSiswa


def dashboard(request):
    # Hitungan / summary
    total_pembayaran = Pembayaran.objects.count()
    total_dukungan = DukunganSosial.objects.count()
    total_sisa = SisaAnggaran.objects.count()
    total_kegiatan_guru = KegiatanGuru.objects.count()
    total_kegiatan_ortu = KegiatanOrtuSiswa.objects.count()

    # Semua data
    semua_pembayaran = Pembayaran.objects.all()
    semua_dukungan = DukunganSosial.objects.all()
    semua_sisa = SisaAnggaran.objects.all()
    semua_kegiatan_guru = KegiatanGuru.objects.all()
    semua_kegiatan_ortu = KegiatanOrtuSiswa.objects.all()

    # Hitung persentase untuk trafik
    total = total_pembayaran + total_dukungan
    if total == 0:
        pembayaran_percent = 0
        dukungan_percent = 0
    else:
        pembayaran_percent = (total_pembayaran / total) * 100
        dukungan_percent = (total_dukungan / total) * 100

    # Data bulanan untuk grafik
    pembayaran_bulanan = Pembayaran.objects.annotate(month=TruncMonth('tanggal'))\
                            .values('month').annotate(total=Sum('jumlah')).order_by('month')
    dukungan_bulanan = DukunganSosial.objects.annotate(month=TruncMonth('tanggal'))\
                            .values('month').annotate(total=Sum('jumlah')).order_by('month')

    labels = [p['month'].strftime('%b %Y') for p in pembayaran_bulanan]
    pembayaran_data = [p['total'] for p in pembayaran_bulanan]
    dukungan_data = [d['total'] for d in dukungan_bulanan]

    context = {
        # Summary
        'total_pembayaran': total_pembayaran,
        'total_dukungan': total_dukungan,
        'total_sisa': total_sisa,
        'total_kegiatan_guru': total_kegiatan_guru,
        'total_kegiatan_ortu': total_kegiatan_ortu,

        # Table data
        'semua_pembayaran': semua_pembayaran,
        'semua_dukungan': semua_dukungan,
        'semua_sisa': semua_sisa,
        'semua_kegiatan_guru': semua_kegiatan_guru,
        'semua_kegiatan_ortu': semua_kegiatan_ortu,

        # Trafik
        'pembayaran_percent': pembayaran_percent,
        'dukungan_percent': dukungan_percent,

        # Grafik
        'chart_labels': labels,
        'chart_pembayaran': pembayaran_data,
        'chart_dukungan': dukungan_data,
    }

    return render(request, 'dashboard.html', context)


def dashboard_data(request):
    """
    View untuk AJAX fetch di dashboard.html
    """
    total_pembayaran = Pembayaran.objects.count()
    total_dukungan = DukunganSosial.objects.count()
    total = total_pembayaran + total_dukungan
    if total == 0:
        pembayaran_percent = 0
        dukungan_percent = 0
    else:
        pembayaran_percent = (total_pembayaran / total) * 100
        dukungan_percent = (total_dukungan / total) * 100

    # Data bulanan untuk chart
    pembayaran_bulanan = Pembayaran.objects.annotate(month=TruncMonth('tanggal'))\
                            .values('month').annotate(total=Sum('jumlah')).order_by('month')
    dukungan_bulanan = DukunganSosial.objects.annotate(month=TruncMonth('tanggal'))\
                            .values('month').annotate(total=Sum('jumlah')).order_by('month')

    labels = [p['month'].strftime('%b %Y') for p in pembayaran_bulanan]
    pembayaran_data = [p['total'] for p in pembayaran_bulanan]
    dukungan_data = [d['total'] for d in dukungan_bulanan]

    return JsonResponse({
        'pembayaran_percent': pembayaran_percent,
        'dukungan_percent': dukungan_percent,
        'chart_labels': labels,
        'chart_pembayaran': pembayaran_data,
        'chart_dukungan': dukungan_data,
    })


def pembayaran_page(request):
    semua_pembayaran = Pembayaran.objects.all()
    context = {'semua_pembayaran': semua_pembayaran}
    return render(request, 'pembayaran.html', context)


def dukungan_page(request):
    semua_dukungan = DukunganSosial.objects.all()
    context = {'semua_dukungan': semua_dukungan}
    return render(request, 'dukungan.html', context)

def tentang_kami(request):
    return render(request, 'tentang_kami.html')
