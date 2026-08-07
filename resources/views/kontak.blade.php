@extends('layouts.app')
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
        </div>
    </div>
</section>
@endsection
