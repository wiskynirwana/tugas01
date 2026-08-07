@extends('layouts.app')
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
        </p>
    </div>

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
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Akreditasi</td><td class="py-2 font-medium text-slate-700"> A </td></tr>
                </table>
            </div>
            <div class="bg-white border border-slate-200 rounded p-5">
                <table class="w-full text-sm">
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400 w-40">Sekolah</td><td class="py-2 font-medium text-slate-700">SMK Negeri 1 Subang</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Alamat</td><td class="py-2 font-medium text-slate-700">Jl. Arief Rahman Hakim No. 35, Subang</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Jumlah Siswa</td><td class="py-2 font-medium text-slate-700">72 siswa</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Guru Produktif</td><td class="py-2 font-medium text-slate-700">6 guru</td></tr>
                    <tr class="border-b border-slate-100"><td class="py-2 text-slate-400">Lab</td><td class="py-2 font-medium text-slate-700">1 lab komputer</td></tr>
                    <tr><td class="py-2 text-slate-400">Kontak</td><td class="py-2 font-medium text-slate-700">081233255882</td></tr>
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
            <div class="border border-slate-200 rounded p-5"><i class="fas fa-wifi text-blue-500 mb-3"></i><p class="font-medium text-slate-700 text-sm mb-1">Koneksi Internet</p><p class="text-slate-500 text-xs">Internet 1000 Mbps</p></div>
        </div>
    </div>
</section>
@endsection
