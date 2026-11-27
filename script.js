document.querySelectorAll('.card').forEach(function (card) {
  var main = card.querySelector('.main-img');
  var label = card.querySelector('.color-label');
  card.querySelectorAll('.thumb').forEach(function (thumb) {
    thumb.addEventListener('click', function () {
      card.querySelectorAll('.thumb').forEach(function (t) { t.classList.remove('active'); });
      thumb.classList.add('active');
      main.src = thumb.getAttribute('data-full');
      main.alt = card.querySelector('h3').textContent + ' in ' + thumb.getAttribute('data-color');
      label.textContent = thumb.getAttribute('data-color');
    });
  });
});
