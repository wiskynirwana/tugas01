@extends('layouts.app')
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
                    <p class="font-semibold text-slate-800 text-sm">Wiskuy</p>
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
                    <p class="font-semibold text-slate-800 text-sm">Ryo</p>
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
                    <p class="font-semibold text-slate-800 text-sm">Azhar</p>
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
                    <p class="font-semibold text-slate-800 text-sm">Galih</p>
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
                    <p class="font-semibold text-slate-800 text-sm">Dudung</p>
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
                    <p class="font-semibold text-slate-800 text-sm">Dede</p>
                    <p class="text-blue-600 text-xs mt-0.5">Guru Produktif</p>
                    <p class="text-slate-400 text-xs mt-2">Pemrograman Dasar &amp; Algoritma</p>
                </div>
            </div>

        </div>
    </div>
</section>
@endsection
