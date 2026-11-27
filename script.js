document.querySelectorAll('.card').forEach(function (card) {
  var main = card.querySelector('.main-img');
  card.querySelectorAll('.thumb').forEach(function (thumb) {
    thumb.addEventListener('click', function () {
      card.querySelectorAll('.thumb').forEach(function (t) { t.classList.remove('active'); });
      thumb.classList.add('active');
      main.src = thumb.getAttribute('data-full');
    });
  });
});
