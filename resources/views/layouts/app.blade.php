<!DOCTYPE html>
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
                    <span class="text-white text-xs font-bold">RPL</span>
                </div>
                <div class="leading-tight">
                    <p class="text-white text-sm font-semibold leading-none">RPL</p>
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

<footer class="bg-[#071e3d] text-gray-400 pt-10 pb-5">
    <div class="max-w-5xl mx-auto px-4">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-7 pb-7 border-b border-white/10">
            <div>
                <p class="text-white font-semibold text-sm mb-1">Jurusan RPL</p>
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
                        <i class="fab fa-instagram text-pink-400"></i> @RPL.smkn1subang
                    </a>
                    <a href="mailto:rpl@smkn1subang.sch.id" class="flex items-center gap-2 hover:text-blue-400">
                        <i class="fas fa-envelope text-blue-400"></i> RPL@smkn1subang.sch.id
                    </a>
                </div>
            </div>
        </div>
        <p class="text-center text-xs text-gray-600 mt-5">&#169; 2025 Jurusan RPL &mdash; SMK Negeri 1 Subang</p>
    </div>
</footer>
<script>
    const t=document.getElementById('nav-toggle'),m=document.getElementById('mobile-nav'),o=document.getElementById('icon-open'),c=document.getElementById('icon-close');
    t.addEventListener('click',()=>{m.classList.toggle('hidden');o.classList.toggle('hidden');c.classList.toggle('hidden');});
</script>
@stack('scripts')
</body>
</html>
