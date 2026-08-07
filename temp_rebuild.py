import os

base = r'C:\laragon\www\project01\resources\views'

# ── LAYOUT ────────────────────────────────────────────────────────────────────
layout = """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>@yield('title', 'TJKT - SMKN 1 Subang')</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
    <style>body{font-family:'Inter',sans-serif}</style>
</head>
<body class="bg-white text-slate-800">

<nav class="bg-[#0b2545] sticky top-0 z-50">
    <div class="max-w-5xl mx-auto px-4">
        <div class="flex items-center justify-between h-14">
            <a href="/" class="flex items-center gap-2.5">
                <div class="w-8 h-8 rounded bg-blue-500 flex items-center justify-center shrink-0">
                    <span class="text-white text-xs font-bold">TK</span>
                </div>
                <div class="leading-tight">
                    <p class="text-white text-sm font-semibold leading-none">TJKT</p>
                    <p class="text-blue-300 text-xs leading-none mt-0.5">SMKN 1 Subang</p>
                </div>
            </a>
            <div class="hidden md:flex items-center gap-0.5 text-sm">
                <a href="/" class="text-gray-300 hover:text-white px-3 py-1.5 rounded transition-colors {{ request()->is('/') ? 'text-white' : '' }}">Beranda</a>
                <a href="/profil-jurusan" class="text-gray-300 hover:text-white px-3 py-1.5 rounded transition-colors {{ request()->is('profil-jurusan') ? 'text-white' : '' }}">Profil</a>
                <a href="/profil-guru" class="text-gray-300 hover:text-white px-3 py-1.5 rounded transition-colors {{ request()->is('profil-guru') ? 'text-white' : '' }}">Guru</a>
                <a href="/mata-pelajaran" class="text-gray-300 hover:text-white px-3 py-1.5 rounded transition-colors {{ request()->is('mata-pelajaran') ? 'text-white' : '' }}">Mata Pelajaran</a>
                <a href="/kontak" class="text-gray-300 hover:text-white px-3 py-1.5 rounded transition-colors {{ request()->is('kontak') ? 'text-white' : '' }}">Kontak</a>
            </div>
            <button id="nav-toggle" class="md:hidden text-gray-300 p-1">
                <i id="icon-open" class="fas fa-bars"></i>
                <i id="icon-close" class="fas fa-times hidden"></i>
            </button>
        </div>
        <div id="mobile-nav" class="hidden md:hidden border-t border-white/10 py-2">
            <a href="/" class="block text-gray-300 hover:text-white text-sm px-2 py-2">Beranda</a>
            <a href="/profil-jurusan" class="block text-gray-300 hover:text-white text-sm px-2 py-2">Profil Jurusan</a>
            <a href="/profil-guru" class="block text-gray-300 hover:text-white text-sm px-2 py-2">Profil Guru</a>
            <a href="/mata-pelajaran" class="block text-gray-300 hover:text-white text-sm px-2 py-2">Mata Pelajaran</a>
            <a href="/kontak" class="block text-gray-300 hover:text-white text-sm px-2 py-2">Kontak</a>
        </div>
    </div>
</nav>

@yield('content')
"""

with open(base + r'\\layouts\\app.blade.php', 'w', encoding='utf-8') as f:
    f.write(layout)

footer_part = """
<footer class="bg-[#071e3d] text-gray-400 pt-10 pb-5">
    <div class="max-w-5xl mx-auto px-4">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-7 pb-7 border-b border-white/10">
            <div>
                <p class="text-white font-semibold text-sm mb-1">Jurusan TJKT</p>
                <p class="text-blue-400 text-xs mb-3">SMK Negeri 1 Subang</p>
                <p class="text-xs leading-relaxed">Jl. Arief Rahman Hakim No. 35, Subang, Jawa Barat 41213</p>
                <p class="text-xs mt-1">Telp. 0260-411410</p>
            </div>
            <div>
                <p class="text-white text-xs font-semibold mb-3">Halaman</p>
                <ul class="space-y-1.5 text-xs">
                    <li><a href="/" class="hover:text-white">Beranda</a></li>
                    <li><a href="/profil-jurusan" class="hover:text-white">Profil Jurusan</a></li>
                    <li><a href="/profil-guru" class="hover:text-white">Profil Guru</a></li>
                    <li><a href="/mata-pelajaran" class="hover:text-white">Mata Pelajaran</a></li>
                    <li><a href="/kontak" class="hover:text-white">Kontak</a></li>
                </ul>
            </div>
            <div>
                <p class="text-white text-xs font-semibold mb-3">Kontak Jurusan</p>
                <div class="space-y-2 text-xs">
                    <a href="https://wa.me/6282112345678" class="flex items-center gap-2 hover:text-green-400">
                        <i class="fab fa-whatsapp text-green-400"></i> 0821-1234-5678
                    </a>
                    <a href="https://instagram.com/tjkt.smkn1subang" class="flex items-center gap-2 hover:text-pink-400">
                        <i class="fab fa-instagram text-pink-400"></i> @tjkt.smkn1subang
                    </a>
                    <a href="mailto:tjkt@smkn1subang.sch.id" class="flex items-center gap-2 hover:text-blue-400">
                        <i class="fas fa-envelope text-blue-400"></i> tjkt@smkn1subang.sch.id
                    </a>
                </div>
            </div>
        </div>
        <p class="text-center text-xs text-gray-600 mt-5">&#169; 2025 Jurusan TJKT &mdash; SMK Negeri 1 Subang</p>
    </div>
</footer>
<script>
    const t=document.getElementById('nav-toggle'),m=document.getElementById('mobile-nav'),o=document.getElementById('icon-open'),c=document.getElementById('icon-close');
    t.addEventListener('click',()=>{m.classList.toggle('hidden');o.classList.toggle('hidden');c.classList.toggle('hidden');});
</script>
@stack('scripts')
</body>
</html>"""

with open(base + r'\\layouts\\app.blade.php', 'a', encoding='utf-8') as f:
    f.write(footer_part)

# ── BERANDA ───────────────────────────────────────────────────────────────────
beranda = """@extends('layouts.app')
@section('title', 'Beranda - RPL SMKN 1 Subang')
@section('content')

<section class="bg-[#0b2545] py-16">
    <div class="max-w-5xl mx-auto px-4">
        <p class="text-blue-400 text-xs font-semibold uppercase tracking-wider mb-3">SMK Negeri 1 Subang</p>
        <h1 class="text-3xl md:text-4xl font-bold text-white mb-4 leading-tight">
            Jurusan Rekayasa<br>Perangkat Lunak
        </h1>
        <p class="text-gray-300 text-base max-w-lg mb-8 leading-relaxed">
            Menyiapkan siswa yang siap kerja di bidang pemrograman, pengembangan aplikasi,
            dan rekayasa perangkat lunak profesional.
        </p>
        <div class="flex flex-wrap gap-3">
            <a href="/profil-jurusan" class="bg-blue-600 hover:bg-blue-700 text-white text-sm font-medium px-5 py-2.5 rounded transition-colors">Profil Jurusan</a>
            <a href="/kontak" class="border border-white/40 hover:border-white text-white text-sm px-5 py-2.5 rounded transition-colors">Hubungi Kami</a>
        </div>
    </div>
</section>

<section class="bg-[#0d2a52] py-6">
    <div class="max-w-5xl mx-auto px-4">
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-center">
            <div><p class="text-2xl font-bold text-white">312</p><p class="text-blue-300 text-xs mt-1">Siswa Aktif</p></div>
            <div><p class="text-2xl font-bold text-white">14</p><p class="text-blue-300 text-xs mt-1">Guru &amp; Staff</p></div>
            <div><p class="text-2xl font-bold text-white">Unggul</p><p class="text-blue-300 text-xs mt-1">Akreditasi</p></div>
            <div><p class="text-2xl font-bold text-white">2007</p><p class="text-blue-300 text-xs mt-1">Tahun Berdiri</p></div>
        </div>
    </div>
</section>

<section class="py-14 bg-white">
    <div class="max-w-5xl mx-auto px-4">
        <div class="grid md:grid-cols-2 gap-10 items-start">
            <div>
                <h2 class="text-2xl font-bold text-slate-800 mb-4">Tentang Jurusan RPL</h2>
                <p class="text-slate-500 text-sm leading-relaxed mb-3">
                    Jurusan RPL SMKN 1 Subang dibuka sejak 2007 dan sudah menghasilkan ratusan lulusan yang bekerja di bidang IT, startup teknologi, maupun melanjutkan kuliah di perguruan tinggi negeri.
                </p>
                <p class="text-slate-500 text-sm leading-relaxed mb-6">
                    Dengan dua laboratorium komputer dan kurikulum yang terus diperbarui mengikuti perkembangan industri, siswa belajar membuat aplikasi nyata sejak kelas X.
                </p>
                <div class="flex gap-6">
                    <div><p class="text-xl font-bold text-blue-600">87%</p><p class="text-xs text-slate-400">Lulusan diterima kerja/kuliah</p></div>
                    <div><p class="text-xl font-bold text-blue-600">25+</p><p class="text-xs text-slate-400">Mitra perusahaan IT</p></div>
                    <div><p class="text-xl font-bold text-blue-600">2</p><p class="text-xs text-slate-400">Lab komputer aktif</p></div>
                </div>
            </div>
            <div class="bg-slate-100 h-64 rounded flex items-center justify-center text-slate-400 border border-slate-200">
                <div class="text-center"><i class="fas fa-image text-3xl mb-2 text-slate-300"></i><p class="text-sm">Foto Kegiatan Jurusan</p></div>
            </div>
        </div>
    </div>
</section>

<section class="py-14 bg-slate-50">
    <div class="max-w-5xl mx-auto px-4">
        <h2 class="text-2xl font-bold text-slate-800 mb-8">Kenapa Pilih RPL?</h2>
        <div class="grid md:grid-cols-3 gap-5">
            <div class="bg-white border border-slate-200 rounded p-5">
                <i class="fas fa-code text-blue-500 mb-3"></i>
                <h3 class="font-semibold text-slate-800 text-sm mb-2">Langsung Praktek Coding</h3>
                <p class="text-slate-500 text-sm leading-relaxed">Sejak kelas X siswa sudah mulai menulis kode dan membangun proyek nyata, bukan hanya teori di atas kertas.</p>
            </div>
            <div class="bg-white border border-slate-200 rounded p-5">
                <i class="fas fa-briefcase text-blue-500 mb-3"></i>
                <h3 class="font-semibold text-slate-800 text-sm mb-2">PKL di Perusahaan IT</h3>
                <p class="text-slate-500 text-sm leading-relaxed">Praktek kerja lapangan di perusahaan dan startup teknologi mitra sekolah di Subang, Bandung, dan Jakarta.</p>
            </div>
            <div class="bg-white border border-slate-200 rounded p-5">
                <i class="fas fa-laptop-code text-blue-500 mb-3"></i>
                <h3 class="font-semibold text-slate-800 text-sm mb-2">Portofolio Aplikasi</h3>
                <p class="text-slate-500 text-sm leading-relaxed">Setiap siswa kelas XII wajib membuat proyek akhir berupa aplikasi yang bisa dijadikan portofolio kerja.</p>
            </div>
        </div>
    </div>
</section>

<section class="py-14 bg-[#0b2545]">
    <div class="max-w-5xl mx-auto px-4">
        <div class="flex items-end justify-between mb-7">
            <h2 class="text-xl font-bold text-white">Guru Jurusan RPL</h2>
            <a href="/profil-guru" class="text-blue-400 hover:text-blue-300 text-sm">Lihat semua &rarr;</a>
        </div>
        <div class="grid md:grid-cols-3 gap-4">
            <div class="bg-white/5 border border-white/10 rounded p-5 flex items-center gap-4">
                <div class="w-12 h-12 rounded-full bg-blue-700 flex items-center justify-center shrink-0">
                    <span class="text-white font-bold text-sm">DH</span>
                </div>
                <div>
                    <p class="text-white text-sm font-medium">Dudung Hermawan, M.Kom</p>
                    <p class="text-blue-300 text-xs mt-0.5">Kepala Jurusan RPL</p>
                </div>
            </div>
            <div class="bg-white/5 border border-white/10 rounded p-5 flex items-center gap-4">
                <div class="w-12 h-12 rounded-full bg-indigo-700 flex items-center shrink-0 justify-center">
                    <span class="text-white font-bold text-sm">AR</span>
                </div>
                <div>
                    <p class="text-white text-sm font-medium">Asep Rukmana, S.Kom</p>
                    <p class="text-blue-300 text-xs mt-0.5">Guru Pemrograman Web</p>
                </div>
            </div>
            <div class="bg-white/5 border border-white/10 rounded p-5 flex items-center gap-4">
                <div class="w-12 h-12 rounded-full bg-sky-700 flex items-center shrink-0 justify-center">
                    <span class="text-white font-bold text-sm">NS</span>
                </div>
                <div>
                    <p class="text-white text-sm font-medium">Neni Sulastri, S.Kom</p>
                    <p class="text-blue-300 text-xs mt-0.5">Guru Basis Data</p>
                </div>
            </div>
        </div>
    </div>
</section>

<section class="py-14 bg-white">
    <div class="max-w-5xl mx-auto px-4">
        <div class="flex items-end justify-between mb-7">
            <h2 class="text-xl font-bold text-slate-800">Info &amp; Pengumuman</h2>
        </div>
        <div class="border border-slate-200 rounded divide-y divide-slate-200">
            <div class="p-4 hover:bg-slate-50">
                <div class="flex items-start gap-4">
                    <span class="text-xs text-slate-400 shrink-0 mt-0.5 w-24">20 Jan 2025</span>
                    <div>
                        <span class="text-xs bg-blue-100 text-blue-700 px-2 py-0.5 rounded font-medium">Pengumuman</span>
                        <p class="text-sm font-medium text-slate-800 mt-1">Jadwal Ujian Kompetensi Keahlian (UKK) 2025</p>
                        <p class="text-sm text-slate-500 mt-1">UKK dilaksanakan 10-14 Februari 2025. Siswa kelas XII wajib hadir tepat waktu dan membawa berkas yang diperlukan.</p>
                    </div>
                </div>
            </div>
            <div class="p-4 hover:bg-slate-50">
                <div class="flex items-start gap-4">
                    <span class="text-xs text-slate-400 shrink-0 mt-0.5 w-24">8 Jan 2025</span>
                    <div>
                        <span class="text-xs bg-green-100 text-green-700 px-2 py-0.5 rounded font-medium">PKL</span>
                        <p class="text-sm font-medium text-slate-800 mt-1">Pendaftaran PKL Semester Genap 2025</p>
                        <p class="text-sm text-slate-500 mt-1">Pendaftaran PKL dibuka 10 Januari 2025. Daftar perusahaan mitra tersedia di ruang jurusan RPL.</p>
                    </div>
                </div>
            </div>
            <div class="p-4 hover:bg-slate-50">
                <div class="flex items-start gap-4">
                    <span class="text-xs text-slate-400 shrink-0 mt-0.5 w-24">2 Jan 2025</span>
                    <div>
                        <span class="text-xs bg-purple-100 text-purple-700 px-2 py-0.5 rounded font-medium">Lomba</span>
                        <p class="text-sm font-medium text-slate-800 mt-1">Seleksi Tim LKS Provinsi Jawa Barat 2025</p>
                        <p class="text-sm text-slate-500 mt-1">Dibuka seleksi untuk mewakili sekolah di LKS bidang Web Technology dan IT Network Systems tingkat Jawa Barat.</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>

<section class="py-12 bg-[#0b2545]">
    <div class="max-w-3xl mx-auto px-4 text-center">
        <h2 class="text-2xl font-bold text-white mb-3">Ada pertanyaan?</h2>
        <p class="text-gray-400 text-sm mb-6">Hubungi jurusan RPL lewat WhatsApp atau Instagram untuk info pendaftaran, PKL, dan kegiatan jurusan.</p>
        <div class="flex flex-wrap justify-center gap-3">
            <a href="https://wa.me/6282112345678" class="flex items-center gap-2 bg-green-600 hover:bg-green-700 text-white text-sm px-5 py-2.5 rounded transition-colors">
                <i class="fab fa-whatsapp"></i> WhatsApp
            </a>
            <a href="/kontak" class="border border-white/30 hover:border-white/70 text-white text-sm px-5 py-2.5 rounded transition-colors">
                Info Kontak
            </a>
        </div>
    </div>
</section>
@endsection"""

with open(base + r'\\beranda.blade.php', 'w', encoding='utf-8') as f:
    f.write(beranda)

# ── PROFIL JURUSAN ────────────────────────────────────────────────────────────
profil_jurusan = """@extends('layouts.app')
@section('title', 'Profil Jurusan - RPL SMKN 1 Subang')
@section('content')

<section class="bg-[#0b2545] py-14">
    <div class="max-w-5xl mx-auto px-4">
        <a href="javascript:history.back()" class="inline-flex items-center gap-2 text-blue-400 hover:text-blue-300 text-sm mb-7">
            <i class="fas fa-arrow-left text-xs"></i> Kembali
        </a>
        <h1 class="text-3xl font-bold text-white mb-3">Profil Jurusan RPL</h1>
        <p class="text-gray-300 text-sm max-w-xl leading-relaxed">
            Kompetensi Keahlian Rekayasa Perangkat Lunak, SMK Negeri 1 Subang.
            Terakreditasi Unggul oleh BAN-SM.
        </p>
    </div>
</section>

<section class="py-12 bg-white">
    <div class="max-w-5xl mx-auto px-4">
        <div class="grid md:grid-cols-2 gap-10">
            <div>
                <h2 class="text-lg font-bold text-slate-800 mb-4 flex items-center gap-2">
                    <span class="w-1 h-5 bg-blue-600 rounded inline-block"></span> Visi
                </h2>
                <p class="text-slate-600 text-sm leading-relaxed border-l-2 border-blue-200 pl-4 italic">
                    Menjadi kompetensi keahlian yang unggul dalam menghasilkan tenaga ahli rekayasa perangkat lunak yang kompeten, berkarakter, dan siap bersaing di era industri digital.
                </p>
            </div>
            <div>
                <h2 class="text-lg font-bold text-slate-800 mb-4 flex items-center gap-2">
                    <span class="w-1 h-5 bg-blue-600 rounded inline-block"></span> Misi
                </h2>
                <ol class="space-y-2.5">
                    <li class="flex gap-3 text-sm text-slate-600">
                        <span class="shrink-0 font-semibold text-blue-600">1.</span>
                        Menyelenggarakan pembelajaran berbasis proyek yang relevan dengan kebutuhan industri perangkat lunak.
                    </li>
                    <li class="flex gap-3 text-sm text-slate-600">
                        <span class="shrink-0 font-semibold text-blue-600">2.</span>
                        Membekali siswa dengan kemampuan pemrograman, desain sistem, dan pengujian perangkat lunak.
                    </li>
                    <li class="flex gap-3 text-sm text-slate-600">
                        <span class="shrink-0 font-semibold text-blue-600">3.</span>
                        Menjalin kemitraan aktif dengan perusahaan IT untuk PKL dan penyerapan tenaga kerja lulusan.
                    </li>
                    <li class="flex gap-3 text-sm text-slate-600">
                        <span class="shrink-0 font-semibold text-blue-600">4.</span>
                        Membentuk lulusan yang disiplin, jujur, dan mampu bekerja secara profesional dalam tim.
                    </li>
                </ol>
            </div>
        </div>
    </div>
</section>

<section class="py-12 bg-slate-50">
    <div class="max-w-5xl mx-auto px-4">
        <h2 class="text-lg font-bold text-slate-800 mb-7 flex items-center gap-2">
            <span class="w-1 h-5 bg-blue-600 rounded inline-block"></span> Data Jurusan
        </h2>
        <div class="grid md:grid-cols-2 gap-5">
            <div class="bg-white border border-slate-200 rounded p-5">
                <table class="w-full text-sm">
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400 w-40">Nama Jurusan</td><td class="py-2 font-medium text-slate-700">Rekayasa Perangkat Lunak</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Singkatan</td><td class="py-2 font-medium text-slate-700">RPL</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Program Keahlian</td><td class="py-2 font-medium text-slate-700">Teknologi Informasi</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Akreditasi</td><td class="py-2 font-medium text-slate-700">Unggul (BAN-SM)</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Tahun Berdiri</td><td class="py-2 font-medium text-slate-700">2007</td></tr>
                    <tr><td class="py-2 text-slate-400">Kepala Jurusan</td><td class="py-2 font-medium text-slate-700">Dudung Hermawan, M.Kom</td></tr>
                </table>
            </div>
            <div class="bg-white border border-slate-200 rounded p-5">
                <table class="w-full text-sm">
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400 w-40">Sekolah</td><td class="py-2 font-medium text-slate-700">SMK Negeri 1 Subang</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Alamat</td><td class="py-2 font-medium text-slate-700">Jl. Arief Rahman Hakim No. 35, Subang</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Jumlah Siswa</td><td class="py-2 font-medium text-slate-700">312 siswa (3 rombel/angkatan)</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Guru Produktif</td><td class="py-2 font-medium text-slate-700">6 guru</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Laboratorium</td><td class="py-2 font-medium text-slate-700">2 lab komputer (60 unit PC)</td></tr>
                    <tr><td class="py-2 text-slate-400">Kontak</td><td class="py-2 font-medium text-slate-700">0260-411410</td></tr>
                </table>
            </div>
        </div>
    </div>
</section>

<section class="py-12 bg-white">
    <div class="max-w-5xl mx-auto px-4">
        <h2 class="text-lg font-bold text-slate-800 mb-7 flex items-center gap-2">
            <span class="w-1 h-5 bg-blue-600 rounded inline-block"></span> Fasilitas
        </h2>
        <div class="grid md:grid-cols-3 gap-4">
            <div class="border border-slate-200 rounded p-5"><i class="fas fa-desktop text-blue-500 mb-3"></i><p class="font-medium text-slate-700 text-sm mb-1">Lab Komputer I</p><p class="text-slate-500 text-xs">30 unit PC, koneksi internet, untuk mata pelajaran pemrograman dan web development.</p></div>
            <div class="border border-slate-200 rounded p-5"><i class="fas fa-server text-blue-500 mb-3"></i><p class="font-medium text-slate-700 text-sm mb-1">Lab Komputer II</p><p class="text-slate-500 text-xs">30 unit PC, fokus untuk desain grafis, basis data, dan pengujian perangkat lunak.</p></div>
            <div class="border border-slate-200 rounded p-5"><i class="fas fa-wifi text-blue-500 mb-3"></i><p class="font-medium text-slate-700 text-sm mb-1">Koneksi Internet</p><p class="text-slate-500 text-xs">Internet fiber dedicated khusus lab RPL untuk keperluan praktik online dan download tools.</p></div>
        </div>
    </div>
</section>
@endsection"""

with open(base + r'\\profil-jurusan.blade.php', 'w', encoding='utf-8') as f:
    f.write(profil_jurusan)

# ── PROFIL GURU ───────────────────────────────────────────────────────────────
profil_guru = """@extends('layouts.app')
@section('title', 'Profil Guru - RPL SMKN 1 Subang')
@section('content')

<section class="bg-[#0b2545] py-14">
    <div class="max-w-5xl mx-auto px-4">
        <a href="javascript:history.back()" class="inline-flex items-center gap-2 text-blue-400 hover:text-blue-300 text-sm mb-7">
            <i class="fas fa-arrow-left text-xs"></i> Kembali
        </a>
        <h1 class="text-3xl font-bold text-white mb-3">Profil Guru</h1>
        <p class="text-gray-300 text-sm max-w-lg">Tenaga pengajar Jurusan RPL SMK Negeri 1 Subang.</p>
    </div>
</section>

<section class="py-12 bg-white">
    <div class="max-w-5xl mx-auto px-4">
        <h2 class="text-base font-semibold text-slate-700 mb-6 pb-2 border-b border-slate-200">Guru Produktif</h2>
        <div class="grid md:grid-cols-2 lg:grid-cols-3 gap-5 mb-10">

            <div class="border border-slate-200 rounded overflow-hidden">
                <div class="h-48 bg-[#0d2a52] flex items-center justify-center relative">
                    <img src="/images/guru/dudung-hermawan.jpg" alt="Dudung Hermawan" class="w-full h-full object-cover"
                         onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-[#0d2a52] hidden items-center justify-center">
                        <span class="text-white text-3xl font-bold">DH</span>
                    </div>
                </div>
                <div class="p-4">
                    <p class="font-semibold text-slate-800 text-sm">Dudung Hermawan, M.Kom</p>
                    <p class="text-blue-600 text-xs mt-0.5">Kepala Jurusan RPL</p>
                    <p class="text-slate-400 text-xs mt-2">Rekayasa Perangkat Lunak &amp; OOP</p>
                </div>
            </div>

            <div class="border border-slate-200 rounded overflow-hidden">
                <div class="h-48 bg-indigo-900 flex items-center justify-center relative">
                    <img src="/images/guru/asep-rukmana.jpg" alt="Asep Rukmana" class="w-full h-full object-cover"
                         onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-indigo-900 hidden items-center justify-center">
                        <span class="text-white text-3xl font-bold">AR</span>
                    </div>
                </div>
                <div class="p-4">
                    <p class="font-semibold text-slate-800 text-sm">Asep Rukmana, S.Kom</p>
                    <p class="text-blue-600 text-xs mt-0.5">Guru Produktif</p>
                    <p class="text-slate-400 text-xs mt-2">Pemrograman Web &amp; Framework</p>
                </div>
            </div>

            <div class="border border-slate-200 rounded overflow-hidden">
                <div class="h-48 bg-slate-700 flex items-center justify-center relative">
                    <img src="/images/guru/neni-sulastri.jpg" alt="Neni Sulastri" class="w-full h-full object-cover"
                         onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-slate-700 hidden items-center justify-center">
                        <span class="text-white text-3xl font-bold">NS</span>
                    </div>
                </div>
                <div class="p-4">
                    <p class="font-semibold text-slate-800 text-sm">Neni Sulastri, S.Kom</p>
                    <p class="text-blue-600 text-xs mt-0.5">Guru Produktif</p>
                    <p class="text-slate-400 text-xs mt-2">Basis Data &amp; Sistem Informasi</p>
                </div>
            </div>

            <div class="border border-slate-200 rounded overflow-hidden">
                <div class="h-48 bg-teal-900 flex items-center justify-center relative">
                    <img src="/images/guru/rudi-mulyana.jpg" alt="Rudi Mulyana" class="w-full h-full object-cover"
                         onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-teal-900 hidden items-center justify-center">
                        <span class="text-white text-3xl font-bold">RM</span>
                    </div>
                </div>
                <div class="p-4">
                    <p class="font-semibold text-slate-800 text-sm">Rudi Mulyana, S.T</p>
                    <p class="text-blue-600 text-xs mt-0.5">Guru Produktif</p>
                    <p class="text-slate-400 text-xs mt-2">Pemrograman Mobile &amp; Desktop</p>
                </div>
            </div>

            <div class="border border-slate-200 rounded overflow-hidden">
                <div class="h-48 bg-sky-900 flex items-center justify-center relative">
                    <img src="/images/guru/jajang-suryana.jpg" alt="Jajang Suryana" class="w-full h-full object-cover"
                         onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-sky-900 hidden items-center justify-center">
                        <span class="text-white text-3xl font-bold">JS</span>
                    </div>
                </div>
                <div class="p-4">
                    <p class="font-semibold text-slate-800 text-sm">Jajang Suryana, S.Kom</p>
                    <p class="text-blue-600 text-xs mt-0.5">Guru Produktif</p>
                    <p class="text-slate-400 text-xs mt-2">Desain UI/UX &amp; Grafis</p>
                </div>
            </div>

            <div class="border border-slate-200 rounded overflow-hidden">
                <div class="h-48 bg-violet-900 flex items-center justify-center relative">
                    <img src="/images/guru/dede-suryadi.jpg" alt="Dede Suryadi" class="w-full h-full object-cover"
                         onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-violet-900 hidden items-center justify-center">
                        <span class="text-white text-3xl font-bold">DS</span>
                    </div>
                </div>
                <div class="p-4">
                    <p class="font-semibold text-slate-800 text-sm">Dede Suryadi, S.T</p>
                    <p class="text-blue-600 text-xs mt-0.5">Guru Produktif</p>
                    <p class="text-slate-400 text-xs mt-2">Pemrograman Dasar &amp; Algoritma</p>
                </div>
            </div>

        </div>

        <h2 class="text-base font-semibold text-slate-700 mb-5 pb-2 border-b border-slate-200">Guru Normatif &amp; Adaptif</h2>
        <div class="grid md:grid-cols-2 gap-3">
            <div class="flex items-center gap-4 border border-slate-200 rounded p-4">
                <div class="w-12 h-12 rounded-full bg-rose-800 flex items-center justify-center shrink-0 overflow-hidden relative">
                    <img src="/images/guru/siti-rahayu.jpg" alt="" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-rose-800 hidden items-center justify-center rounded-full"><span class="text-white text-sm font-bold">SR</span></div>
                </div>
                <div><p class="text-sm font-medium text-slate-800">Siti Rahayu, S.Pd</p><p class="text-xs text-blue-600">Matematika</p></div>
            </div>
            <div class="flex items-center gap-4 border border-slate-200 rounded p-4">
                <div class="w-12 h-12 rounded-full bg-emerald-800 flex items-center justify-center shrink-0 overflow-hidden relative">
                    <img src="/images/guru/titi-nurlaela.jpg" alt="" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-emerald-800 hidden items-center justify-center rounded-full"><span class="text-white text-sm font-bold">TN</span></div>
                </div>
                <div><p class="text-sm font-medium text-slate-800">Titi Nurlaela, S.Pd</p><p class="text-xs text-blue-600">Bahasa Inggris</p></div>
            </div>
            <div class="flex items-center gap-4 border border-slate-200 rounded p-4">
                <div class="w-12 h-12 rounded-full bg-orange-800 flex items-center justify-center shrink-0 overflow-hidden relative">
                    <img src="/images/guru/ahmad-fauzi.jpg" alt="" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-orange-800 hidden items-center justify-center rounded-full"><span class="text-white text-sm font-bold">AF</span></div>
                </div>
                <div><p class="text-sm font-medium text-slate-800">Ahmad Fauzi, S.Pd.I</p><p class="text-xs text-blue-600">Pendidikan Agama Islam</p></div>
            </div>
            <div class="flex items-center gap-4 border border-slate-200 rounded p-4">
                <div class="w-12 h-12 rounded-full bg-slate-700 flex items-center justify-center shrink-0 overflow-hidden relative">
                    <img src="/images/guru/yani-mulyani.jpg" alt="" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 bg-slate-700 hidden items-center justify-center rounded-full"><span class="text-white text-sm font-bold">YM</span></div>
                </div>
                <div><p class="text-sm font-medium text-slate-800">Yani Mulyani, S.Pd</p><p class="text-xs text-blue-600">Bahasa Indonesia &amp; PKn</p></div>
            </div>
        </div>

        <p class="text-xs text-slate-400 mt-6 bg-slate-50 border border-slate-200 rounded p-3">
            <i class="fas fa-info-circle mr-1"></i>
            Foto guru disimpan di <code>public/images/guru/</code> — nama file sesuai yang ada di kode (contoh: <code>dudung-hermawan.jpg</code>). Kalau belum ada foto, tampil kotak warna dengan inisial.
        </p>
    </div>
</section>
@endsection"""

with open(base + r'\\profil-guru.blade.php', 'w', encoding='utf-8') as f:
    f.write(profil_guru)

# ── KONTAK ────────────────────────────────────────────────────────────────────
kontak = """@extends('layouts.app')
@section('title', 'Kontak - RPL SMKN 1 Subang')
@section('content')

<section class="bg-[#0b2545] py-14">
    <div class="max-w-5xl mx-auto px-4">
        <a href="javascript:history.back()" class="inline-flex items-center gap-2 text-blue-400 hover:text-blue-300 text-sm mb-7">
            <i class="fas fa-arrow-left text-xs"></i> Kembali
        </a>
        <h1 class="text-3xl font-bold text-white mb-3">Kontak</h1>
        <p class="text-gray-300 text-sm">Hubungi jurusan RPL SMKN 1 Subang melalui salah satu media berikut.</p>
    </div>
</section>

<section class="py-12 bg-white">
    <div class="max-w-5xl mx-auto px-4">
        <div class="grid md:grid-cols-3 gap-5 mb-10">

            <a href="https://wa.me/6282112345678"
               class="group block border border-slate-200 rounded p-6 hover:border-green-300 hover:bg-green-50 transition-colors">
                <div class="w-10 h-10 rounded-full bg-green-100 flex items-center justify-center mb-4">
                    <i class="fab fa-whatsapp text-green-600 text-xl"></i>
                </div>
                <p class="font-semibold text-slate-800 text-sm mb-1">WhatsApp</p>
                <p class="text-green-600 text-sm font-medium mb-2">0821-1234-5678</p>
                <p class="text-slate-500 text-xs leading-relaxed">Chat langsung dengan admin jurusan. Jam kerja Senin&ndash;Jumat 07.00&ndash;15.00 WIB.</p>
                <p class="text-green-600 text-xs mt-3 group-hover:underline">Buka WhatsApp &rarr;</p>
            </a>

            <a href="https://instagram.com/tjkt.smkn1subang"
               class="group block border border-slate-200 rounded p-6 hover:border-pink-300 hover:bg-pink-50 transition-colors">
                <div class="w-10 h-10 rounded-full bg-pink-100 flex items-center justify-center mb-4">
                    <i class="fab fa-instagram text-pink-600 text-xl"></i>
                </div>
                <p class="font-semibold text-slate-800 text-sm mb-1">Instagram</p>
                <p class="text-pink-600 text-sm font-medium mb-2">@rpl.smkn1subang</p>
                <p class="text-slate-500 text-xs leading-relaxed">Follow untuk info kegiatan, pengumuman, dan update terbaru jurusan RPL.</p>
                <p class="text-pink-600 text-xs mt-3 group-hover:underline">Buka Instagram &rarr;</p>
            </a>

            <a href="mailto:rpl@smkn1subang.sch.id"
               class="group block border border-slate-200 rounded p-6 hover:border-blue-300 hover:bg-blue-50 transition-colors">
                <div class="w-10 h-10 rounded-full bg-blue-100 flex items-center justify-center mb-4">
                    <i class="fas fa-envelope text-blue-600 text-xl"></i>
                </div>
                <p class="font-semibold text-slate-800 text-sm mb-1">Email</p>
                <p class="text-blue-600 text-sm font-medium mb-2">rpl@smkn1subang.sch.id</p>
                <p class="text-slate-500 text-xs leading-relaxed">Untuk keperluan formal seperti permohonan PKL, kerjasama, dan surat resmi.</p>
                <p class="text-blue-600 text-xs mt-3 group-hover:underline">Kirim Email &rarr;</p>
            </a>

        </div>

        <div class="grid md:grid-cols-2 gap-5">
            <div class="bg-slate-50 border border-slate-200 rounded p-6">
                <p class="font-semibold text-slate-700 text-sm mb-4 flex items-center gap-2">
                    <i class="fas fa-map-marker-alt text-blue-500"></i> Alamat Sekolah
                </p>
                <p class="text-slate-600 text-sm leading-relaxed">
                    SMK Negeri 1 Subang<br>
                    Jl. Arief Rahman Hakim No. 35<br>
                    Kabupaten Subang, Jawa Barat 41213
                </p>
                <p class="text-slate-600 text-sm mt-2">Telp. 0260-411410</p>
                <p class="text-slate-600 text-sm">Email: info@smkn1subang.sch.id</p>
            </div>
            <div class="bg-slate-50 border border-slate-200 rounded p-6">
                <p class="font-semibold text-slate-700 text-sm mb-4 flex items-center gap-2">
                    <i class="fas fa-clock text-blue-500"></i> Jam Operasional
                </p>
                <div class="space-y-2 text-sm text-slate-600">
                    <div class="flex justify-between"><span>Senin &ndash; Kamis</span><span class="font-medium">07.00 &ndash; 15.30</span></div>
                    <div class="flex justify-between"><span>Jumat</span><span class="font-medium">07.00 &ndash; 11.30</span></div>
                    <div class="flex justify-between"><span>Sabtu &ndash; Minggu</span><span class="text-slate-400">Libur</span></div>
                    <p class="text-xs text-slate-400 mt-3 pt-3 border-t border-slate-200">WhatsApp bisa dihubungi di luar jam sekolah, dibalas di hari kerja.</p>
                </div>
            </div>
        </div>
    </div>
</section>
@endsection"""

with open(base + r'\\kontak.blade.php', 'w', encoding='utf-8') as f:
    f.write(kontak)

# ── MATA PELAJARAN ────────────────────────────────────────────────────────────
mapel = """@extends('layouts.app')
@section('title', 'Mata Pelajaran - RPL SMKN 1 Subang')
@section('content')

<section class="bg-[#0b2545] py-14">
    <div class="max-w-5xl mx-auto px-4">
        <a href="javascript:history.back()" class="inline-flex items-center gap-2 text-blue-400 hover:text-blue-300 text-sm mb-7">
            <i class="fas fa-arrow-left text-xs"></i> Kembali
        </a>
        <h1 class="text-3xl font-bold text-white mb-3">Mata Pelajaran</h1>
        <p class="text-gray-300 text-sm max-w-lg">Struktur kurikulum Jurusan RPL mencakup mata pelajaran normatif, adaptif, dan produktif.</p>
    </div>
</section>

<section class="py-12 bg-white">
    <div class="max-w-5xl mx-auto px-4 space-y-10">

        <div>
            <h2 class="text-base font-semibold text-slate-700 mb-5 pb-2 border-b border-slate-200 flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-blue-600 inline-block"></span> Produktif
            </h2>
            <div class="grid md:grid-cols-2 gap-3">
                <div class="border border-slate-200 rounded p-4 flex items-start justify-between gap-4">
                    <div><p class="text-sm font-medium text-slate-800">Dasar-Dasar Pemrograman</p><p class="text-xs text-slate-500 mt-1">Algoritma, flowchart, dan pengantar bahasa pemrograman.</p></div>
                    <span class="shrink-0 text-xs bg-blue-100 text-blue-700 px-2 py-0.5 rounded">Kelas X</span>
                </div>
                <div class="border border-slate-200 rounded p-4 flex items-start justify-between gap-4">
                    <div><p class="text-sm font-medium text-slate-800">Sistem Komputer &amp; Jaringan Dasar</p><p class="text-xs text-slate-500 mt-1">Hardware, software, dan konfigurasi jaringan komputer.</p></div>
                    <span class="shrink-0 text-xs bg-blue-100 text-blue-700 px-2 py-0.5 rounded">Kelas X</span>
                </div>
                <div class="border border-slate-200 rounded p-4 flex items-start justify-between gap-4">
                    <div><p class="text-sm font-medium text-slate-800">Pemrograman Web &amp; Perangkat Bergerak</p><p class="text-xs text-slate-500 mt-1">HTML, CSS, JavaScript, PHP, dan pengantar Android.</p></div>
                    <span class="shrink-0 text-xs bg-indigo-100 text-indigo-700 px-2 py-0.5 rounded">Kelas XI</span>
                </div>
                <div class="border border-slate-200 rounded p-4 flex items-start justify-between gap-4">
                    <div><p class="text-sm font-medium text-slate-800">Basis Data</p><p class="text-xs text-slate-500 mt-1">MySQL, ERD, normalisasi, dan query SQL tingkat lanjut.</p></div>
                    <span class="shrink-0 text-xs bg-indigo-100 text-indigo-700 px-2 py-0.5 rounded">Kelas XI</span>
                </div>
                <div class="border border-slate-200 rounded p-4 flex items-start justify-between gap-4">
                    <div><p class="text-sm font-medium text-slate-800">Pemrograman Berorientasi Objek</p><p class="text-xs text-slate-500 mt-1">Konsep OOP, Java/Python, desain pola, dan implementasi proyek.</p></div>
                    <span class="shrink-0 text-xs bg-indigo-100 text-indigo-700 px-2 py-0.5 rounded">Kelas XI</span>
                </div>
                <div class="border border-slate-200 rounded p-4 flex items-start justify-between gap-4">
                    <div><p class="text-sm font-medium text-slate-800">Desain Grafis &amp; UI/UX</p><p class="text-xs text-slate-500 mt-1">Prinsip desain, Figma, Canva, dan pengembangan antarmuka aplikasi.</p></div>
                    <span class="shrink-0 text-xs bg-indigo-100 text-indigo-700 px-2 py-0.5 rounded">Kelas XI</span>
                </div>
                <div class="border border-slate-200 rounded p-4 flex items-start justify-between gap-4">
                    <div><p class="text-sm font-medium text-slate-800">Rekayasa Perangkat Lunak</p><p class="text-xs text-slate-500 mt-1">SDLC, manajemen proyek perangkat lunak, dan dokumentasi teknis.</p></div>
                    <span class="shrink-0 text-xs bg-violet-100 text-violet-700 px-2 py-0.5 rounded">Kelas XII</span>
                </div>
                <div class="border border-slate-200 rounded p-4 flex items-start justify-between gap-4">
                    <div><p class="text-sm font-medium text-slate-800">Pengujian Perangkat Lunak</p><p class="text-xs text-slate-500 mt-1">Unit testing, debugging, dan validasi kualitas aplikasi.</p></div>
                    <span class="shrink-0 text-xs bg-violet-100 text-violet-700 px-2 py-0.5 rounded">Kelas XII</span>
                </div>
            </div>
        </div>

        <div>
            <h2 class="text-base font-semibold text-slate-700 mb-5 pb-2 border-b border-slate-200 flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-indigo-500 inline-block"></span> Adaptif
            </h2>
            <div class="grid md:grid-cols-3 gap-3">
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">Matematika</p><p class="text-xs text-slate-500 mt-1">Logika, statistik, dan matriks yang relevan dengan pemrograman.</p></div>
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">Bahasa Inggris</p><p class="text-xs text-slate-500 mt-1">Komunikasi teknis, baca dokumentasi, dan English for IT.</p></div>
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">Fisika</p><p class="text-xs text-slate-500 mt-1">Dasar elektronika dan komponen hardware.</p></div>
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">IPS</p><p class="text-xs text-slate-500 mt-1">Wawasan sosial dan ekonomi digital.</p></div>
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">Kewirausahaan</p><p class="text-xs text-slate-500 mt-1">Peluang usaha IT, manajemen produk digital, dan startup.</p></div>
            </div>
        </div>

        <div>
            <h2 class="text-base font-semibold text-slate-700 mb-5 pb-2 border-b border-slate-200 flex items-center gap-2">
                <span class="w-2 h-2 rounded-full bg-emerald-500 inline-block"></span> Normatif
            </h2>
            <div class="grid md:grid-cols-2 gap-3">
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">Pendidikan Agama &amp; Budi Pekerti</p></div>
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">Pendidikan Pancasila &amp; Kewarganegaraan</p></div>
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">Bahasa Indonesia</p></div>
                <div class="bg-slate-50 border border-slate-200 rounded p-4"><p class="text-sm font-medium text-slate-800">Pendidikan Jasmani, Olahraga &amp; Kesehatan</p></div>
            </div>
        </div>

        <div class="bg-blue-50 border border-blue-200 rounded p-5">
            <p class="text-sm font-semibold text-slate-800 mb-3">Total Jam Pelajaran per Minggu</p>
            <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm text-slate-600">
                <div><p class="font-medium text-slate-800">Produktif</p><p class="text-blue-600 font-bold text-lg">18 JP</p></div>
                <div><p class="font-medium text-slate-800">Adaptif</p><p class="text-blue-600 font-bold text-lg">14 JP</p></div>
                <div><p class="font-medium text-slate-800">Normatif</p><p class="text-blue-600 font-bold text-lg">8 JP</p></div>
                <div><p class="font-medium text-slate-800">Total</p><p class="text-slate-800 font-bold text-lg">40 JP</p></div>
            </div>
        </div>

    </div>
</section>
@endsection"""

with open(base + r'\\mata-pelajaran.blade.php', 'w', encoding='utf-8') as f:
    f.write(mapel)
print("mata-pelajaran OK")
print("\\n=== SEMUA FILE SELESAI ===")
