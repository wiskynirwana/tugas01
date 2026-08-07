<?php

use Illuminate\Support\Facades\Route;

Route::get('/', fn() => view('beranda'));
Route::get('/profil-jurusan', fn() => view('profil-jurusan'));
Route::get('/profil-guru', fn() => view('profil-guru'));
Route::get('/mata-pelajaran', fn() => view('mata-pelajaran'));
Route::get('/kontak', fn() => view('kontak'));
