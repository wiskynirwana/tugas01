import os
base = r'C:\laragon\www\project01\resources\views'

beranda = (
    "@extends('layouts.app')\n"
    "@section('title', 'Beranda - RPL SMKN 1 Subang')\n"
    "@section('content')\n\n"
    '<section class="bg-[#0b2545] py-14">\n'
    '    <div class="max-w-5xl mx-auto px-4">\n'
    '        <p class="text-blue-300 text-xs mb-2">SMK Negeri 1 Subang</p>\n'
    '        <h1 class="text-3xl font-bold text-white mb-3">Rekayasa Perangkat Lunak</h1>\n'
    '        <p class="text-gray-300 text-sm max-w-lg leading-relaxed">\n'
    '            Kompetensi keahlian yang mempersiapkan siswa menjadi tenaga terampil\n'
    '            di bidang pengembangan perangkat lunak, pemrograman, dan sistem informasi.\n'
    '        </p>\n'
    '    </div>\n'
    '</section>\n\n'
    '<section class="py-12 bg-white">\n'
    '    <div class="max-w-5xl mx-auto px-4">\n'
    '        <div class="grid md:grid-cols-2 gap-10 items-start">\n'
    '            <div>\n'
    '                <h2 class="text-xl font-semibold text-slate-800 mb-3">Tentang Jurusan</h2>\n'
    '                <p class="text-slate-600 text-sm leading-relaxed mb-3">\n'
    '                    Jurusan RPL SMK Negeri 1 Subang berdiri sejak 2007 dan sudah meluluskan\n'
    '                    ratusan siswa yang kini bekerja di bidang IT maupun melanjutkan ke perguruan tinggi.\n'
    '                </p>\n'
    '                <p class="text-slate-600 text-sm leading-relaxed">\n'
    '                    Didukung dua laboratorium komputer, kurikulum terus disesuaikan dengan kebutuhan\n'
    '                    industri sehingga siswa langsung bisa mempraktikkan ilmu yang dipelajari.\n'
    '                </p>\n'
    '                <div class="mt-5 flex gap-3 flex-wrap">\n'
    '                    <a href="/profil-jurusan" class="bg-[#0b2545] hover:bg-[#0d2a52] text-white text-sm px-4 py-2 rounded transition-colors">Profil Jurusan</a>\n'
    '                    <a href="/kontak" class="border border-slate-300 hover:border-slate-500 text-slate-700 text-sm px-4 py-2 rounded transition-colors">Kontak</a>\n'
    '                </div>\n'
    '            </div>\n'
    '            <div class="bg-slate-100 h-52 rounded flex items-center justify-center border border-slate-200">\n'
    '                <div class="text-center text-slate-400">\n'
    '                    <i class="fas fa-image text-3xl mb-2 block text-slate-300"></i>\n'
    '                    <p class="text-xs">Foto Kegiatan Jurusan</p>\n'
    '                </div>\n'
    '            </div>\n'
    '        </div>\n'
    '    </div>\n'
    '</section>\n\n'
    '<section class="py-12 bg-slate-50 border-t border-slate-200">\n'
    '    <div class="max-w-5xl mx-auto px-4">\n'
    '        <h2 class="text-xl font-semibold text-slate-800 mb-6">Guru Jurusan RPL</h2>\n'
    '        <div class="grid grid-cols-2 md:grid-cols-3 gap-4">\n'
)

guru_data = [
    ("dudung-hermawan", "DH", "0d2a52", "Dudung Hermawan, M.Kom", "Kepala Jurusan"),
    ("asep-rukmana",    "AR", "312e81", "Asep Rukmana, S.Kom",    "Guru Produktif"),
    ("neni-sulastri",   "NS", "374151", "Neni Sulastri, S.Kom",   "Guru Produktif"),
    ("rudi-mulyana",    "RM", "134e4a", "Rudi Mulyana, S.T",      "Guru Produktif"),
    ("jajang-suryana",  "JS", "0c4a6e", "Jajang Suryana, S.Kom",  "Guru Produktif"),
    ("dede-suryadi",    "DS", "4c1d95", "Dede Suryadi, S.T",      "Guru Produktif"),
]

for slug, init, color, name, role in guru_data:
    beranda += (
        f'            <div class="bg-white border border-slate-200 rounded overflow-hidden">\n'
        f'                <div class="h-40 flex items-center justify-center relative" style="background:#' + color + '">\n'
        f'                    <img src="/images/guru/{slug}.jpg" alt="{name}" class="w-full h-full object-cover" onerror="this.style.display=\'none\';this.nextElementSibling.style.display=\'flex\'">\n'
        f'                    <div class="absolute inset-0 hidden items-center justify-center" style="background:#' + color + '">\n'
        f'                        <span class="text-white text-2xl font-bold">{init}</span>\n'
        f'                    </div>\n'
        f'                </div>\n'
        f'                <div class="p-3">\n'
        f'                    <p class="text-sm font-medium text-slate-800">{name}</p>\n'
        f'                    <p class="text-xs text-slate-500 mt-0.5">{role}</p>\n'
        f'                </div>\n'
        f'            </div>\n'
    )

beranda += (
    '        </div>\n'
    '        <div class="mt-4 text-right">\n'
    '            <a href="/profil-guru" class="text-blue-600 hover:underline text-sm">Lihat semua guru &rarr;</a>\n'
    '        </div>\n'
    '    </div>\n'
    '</section>\n\n'
    '@endsection\n'
)

with open(base + r'\beranda.blade.php', 'w', encoding='utf-8') as f:
    f.write(beranda)
print("beranda OK")
