// ==========================
// Menampilkan jam realtime
// ==========================

function tampilJam(){

let waktu = new Date();

let jam = waktu.getHours();

let menit = waktu.getMinutes();

let detik = waktu.getSeconds();


// Jika kurang dari 10 tambahkan 0

if(jam<10){

jam="0"+jam;

}

if(menit<10){

menit="0"+menit;

}

if(detik<10){

detik="0"+detik;

}


document.getElementById(
"jam"
).innerHTML=
jam+":"+menit+":"+detik;

}


// Jalankan setiap 1 detik

setInterval(
tampilJam,
1000
);


// ==========================
// Dark mode
// ==========================

function gantiMode(){

document.body.classList.toggle(
"dark-mode"
);

}


// ==========================
// Validasi input
// ==========================

function validasi(){

let angka1=
document.getElementById(
"angka1"
).value;

if(angka1==""){

alert(
"Masukkan angka terlebih dahulu!"
);

return false;

}

return true;

}


// ==========================
// Efek klik tombol
// ==========================

let tombol=
document.querySelectorAll(
"button"
);

tombol.forEach(function(btn){

btn.addEventListener(
"click",

function(){

btn.style.transform=
"scale(0.95)";

setTimeout(function(){

btn.style.transform=
"scale(1)";

},200);

});

});
// =======================
// MENYIMPAN POSISI SCROLL
// =======================

window.onbeforeunload = function(){

localStorage.setItem(
"scrollPos",
window.scrollY
);

};

// =======================
// MENGEMBALIKAN SCROLL
// =======================

window.onload = function(){

let posisi =
localStorage.getItem(
"scrollPos"
);

if(posisi){

window.scrollTo({

top: parseInt(posisi),

behavior:"smooth"

});

}

};