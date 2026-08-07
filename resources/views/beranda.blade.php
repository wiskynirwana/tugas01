@extends('layouts.app')
@section('title', 'Beranda - RPL SMKN 1 Subang')
@section('content')

<section class="bg-[#0b2545] py-14">
    <div class="max-w-5xl mx-auto px-4">
        <p class="text-blue-300 text-xs mb-2">SMK Negeri 1 Subang</p>
        <h1 class="text-3xl font-bold text-white mb-3">Rekayasa Perangkat Lunak</h1>
        <p class="text-gray-300 text-sm max-w-lg leading-relaxed">
            Kompetensi keahlian yang mempersiapkan siswa menjadi tenaga terampil
            di bidang pengembangan perangkat lunak, pemrograman, dan sistem informasi.
        </p>
    </div>
</section>

<section class="py-12 bg-white">
    <div class="max-w-5xl mx-auto px-4">
        <div class="grid md:grid-cols-2 gap-10 items-start">
            <div>
                <h2 class="text-xl font-semibold text-slate-800 mb-3">Tentang Jurusan</h2>
                <p class="text-slate-600 text-sm leading-relaxed mb-3">
                    Jurusan RPL SMK Negeri 1 Subang sudah meluluskan
                    ratusan siswa yang kini bekerja di bidang IT maupun melanjutkan ke perguruan tinggi.
                </p>
                <p class="text-slate-600 text-sm leading-relaxed">
                    Didukung dua laboratorium komputer, kurikulum terus disesuaikan dengan kebutuhan
                    industri sehingga siswa langsung bisa mempraktikkan ilmu yang dipelajari.
                </p>
                <div class="mt-5 flex gap-3 flex-wrap">
                    <a href="/profil-jurusan" class="bg-[#0b2545] hover:bg-[#0d2a52] text-white text-sm px-4 py-2 rounded transition-colors">Profil Jurusan</a>
                    <a href="/kontak" class="border border-slate-300 hover:border-slate-500 text-slate-700 text-sm px-4 py-2 rounded transition-colors">Kontak</a>
                </div>
            </div>
            <div class="bg-slate-100 h-52 rounded flex items-center justify-center border border-slate-200">
                <div class="text-center text-slate-400">
                    <i class="fas fa-image text-3xl mb-2 block text-slate-300"></i>
                    <p class="text-xs">Foto Kegiatan Jurusan</p>
                </div>
            </div>
        </div>
    </div>
</section>

<section class="py-12 bg-slate-50 border-t border-slate-200">
    <div class="max-w-5xl mx-auto px-4">
        <h2 class="text-xl font-semibold text-slate-800 mb-6">Guru Jurusan RPL</h2>
        <div class="grid grid-cols-2 md:grid-cols-3 gap-4">
            <div class="bg-white border border-slate-200 rounded overflow-hidden">
                <div class="h-40 flex items-center justify-center relative" style="background:#0d2a52">
                    <img src="/images/guru/dudung-hermawan.jpg" alt="Dudung Hermawan, M.Kom" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 hidden items-center justify-center" style="background:#0d2a52">
                        <span class="text-white text-2xl font-bold">DH</span>
                    </div>
                </div>
                <div class="p-3">
                    <p class="text-sm font-medium text-slate-800">Wiskuy</p>
                    <p class="text-xs text-slate-500 mt-0.5">Kepala Jurusan</p>
                </div>
            </div>
            <div class="bg-white border border-slate-200 rounded overflow-hidden">
                <div class="h-40 flex items-center justify-center relative" style="background:#312e81">
                    <img src="/images/guru/asep-rukmana.jpg" alt="Asep Rukmana, S.Kom" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 hidden items-center justify-center" style="background:#312e81">
                        <span class="text-white text-2xl font-bold">AR</span>
                    </div>
                </div>
                <div class="p-3">
                    <p class="text-sm font-medium text-slate-800">Ryo</p>
                    <p class="text-xs text-slate-500 mt-0.5">Guru Produktif</p>
                </div>
            </div>
            <div class="bg-white border border-slate-200 rounded overflow-hidden">
                <div class="h-40 flex items-center justify-center relative" style="background:#374151">
                    <img src="/images/guru/neni-sulastri.jpg" alt="Neni Sulastri, S.Kom" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 hidden items-center justify-center" style="background:#374151">
                        <span class="text-white text-2xl font-bold">NS</span>
                    </div>
                </div>
                <div class="p-3">
                    <p class="text-sm font-medium text-slate-800">Azhar</p>
                    <p class="text-xs text-slate-500 mt-0.5">Guru Produktif</p>
                </div>
            </div>
            <div class="bg-white border border-slate-200 rounded overflow-hidden">
                <div class="h-40 flex items-center justify-center relative" style="background:#134e4a">
                    <img src="/images/guru/rudi-mulyana.jpg" alt="Rudi Mulyana, S.T" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 hidden items-center justify-center" style="background:#134e4a">
                        <span class="text-white text-2xl font-bold">RM</span>
                    </div>
                </div>
                <div class="p-3">
                    <p class="text-sm font-medium text-slate-800">Galih</p>
                    <p class="text-xs text-slate-500 mt-0.5">Guru Produktif</p>
                </div>
            </div>
            <div class="bg-white border border-slate-200 rounded overflow-hidden">
                <div class="h-40 flex items-center justify-center relative" style="background:#0c4a6e">
                    <img src="/images/guru/jajang-suryana.jpg" alt="Jajang Suryana, S.Kom" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 hidden items-center justify-center" style="background:#0c4a6e">
                        <span class="text-white text-2xl font-bold">JS</span>
                    </div>
                </div>
                <div class="p-3">
                    <p class="text-sm font-medium text-slate-800">Dudung</p>
                    <p class="text-xs text-slate-500 mt-0.5">Guru Produktif</p>
                </div>
            </div>
            <div class="bg-white border border-slate-200 rounded overflow-hidden">
                <div class="h-40 flex items-center justify-center relative" style="background:#4c1d95">
                    <img src="/images/guru/dede-suryadi.jpg" alt="Dede Suryadi, S.T" class="w-full h-full object-cover" onerror="this.style.display='none';this.nextElementSibling.style.display='flex'">
                    <div class="absolute inset-0 hidden items-center justify-center" style="background:#4c1d95">
                        <span class="text-white text-2xl font-bold">DS</span>
                    </div>
                </div>
                <div class="p-3">
                    <p class="text-sm font-medium text-slate-800">Dede</p>
                    <p class="text-xs text-slate-500 mt-0.5">Guru Produktif</p>
                </div>
            </div>
        </div>
        <div class="mt-4 text-right">
            <a href="/profil-guru" class="text-blue-600 hover:underline text-sm">Lihat semua guru &rarr;</a>
        </div>
    </div>
</section>

@endsection
