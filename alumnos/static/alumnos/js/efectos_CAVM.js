// Efecto 1: las tarjetas aparecen una por una
document.querySelectorAll('.tarjeta_CAVM').forEach(function (tarjeta, i) {
    setTimeout(function () {
        tarjeta.classList.add('visible_CAVM');
    }, 300 * (i + 1));
});

// Efecto 2: el título cambia de color al pasar el mouse
var titulo_CAVM = document.getElementById('titulo_CAVM');
titulo_CAVM.addEventListener('mouseover', function () {
    titulo_CAVM.style.color = '#fde047';
    titulo_CAVM.style.letterSpacing = '3px';
});
titulo_CAVM.addEventListener('mouseout', function () {
    titulo_CAVM.style.color = 'white';
    titulo_CAVM.style.letterSpacing = 'normal';
});
