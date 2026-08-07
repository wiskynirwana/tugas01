@extends('layouts.app')
@section('title', 'Mata Pelajaran - RPL SMKN 1 Subang')
@section('content')

<section class="bg-[#0b2545] py-14">
    <div class="max-w-5xl mx-auto px-4">
        <a href="javascript:history.back()" class="inline-flex items-center gap-2 text-blue-400 hover:text-blue-300 text-sm mb-7">
            <i class="fas fa-arrow-left text-xs"></i> Kembali
        </a>
        <h1 class="text-3xl font-bold text-white mb-3">Mata Pelajaran</h1>
        <p class="text-gray-300 text-sm max-w-lg">Struktur kurikulum Jurusan RPL mencakup mata pelajaran produktif.</p>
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



    </div>
</section>
@endsection
