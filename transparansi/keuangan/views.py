from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models.functions import TruncMonth
from django.db.models import Sum
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from .models import Pembayaran, DukunganSosial, SisaAnggaran, KegiatanGuru, KegiatanOrtuSiswa

@login_required
def delete_my_account(request):
    user = request.user
    user.delete()
    messages.success(request, "Akun berhasil dihapus.")
    return redirect('login')

@login_required
def my_profile(request):
    return render(request, 'my_profile.html', {
        'user': request.user
    })

@login_required
def edit_my_profile(request):
    user = request.user

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Update username
        user.username = username

        # Jika password tidak kosong → update password
        if password.strip() != "":
            user.set_password(password)

        user.save()
        messages.success(request, "Profil berhasil diperbarui! Silakan login ulang.")

        return redirect('login')

    return render(request, 'edit_my_profile.html', {
        'user': user
    })


def user_list(request):
    users = User.objects.all()
    return render(request, 'data_pengguna.html', {'users': users})

@login_required(login_url='login')  # pastikan user harus login dulu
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

def kegiatan_guru(request):
    data = KegiatanGuru.objects.all().order_by('-tanggal')
    return render(request, 'kegiatan_guru.html', {'data': data})

def kegiatan_ortu(request):
    data = KegiatanOrtuSiswa.objects.all().order_by('-tanggal')
    return render(request, 'kegiatan_ortu.html', {'data': data})



# Login page
def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')  # arahkan ke dashboard setelah login
        else:
            messages.error(request, 'Username atau password salah')
    return render(request, 'login.html')

# Logout page
def logout_page(request):
    logout(request)
    return redirect('login')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if password != password2:
            messages.error(request, "Password tidak sama")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username sudah terpakai")
        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request, "Akun berhasil dibuat")
            return redirect('login')

    return render(request, 'register.html')

def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Update username
        user.username = username

        # Kalau password diisi → update password
        if password.strip() != "":
            user.set_password(password)

        user.save()
        messages.success(request, "User berhasil diperbarui!")

        return redirect('user_list')

    return render(request, 'edit_user.html', {'user': user})


def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    messages.success(request, "User berhasil dihapus!")
    return redirect('user_list')