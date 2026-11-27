document.documentElement.classList.add('js');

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

if ('IntersectionObserver' in window) {
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('in');
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });
} else {
  document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('in'); });
}

/* Safety net: never leave content hidden if the observer misbehaves */
setTimeout(function () {
  document.querySelectorAll('.reveal:not(.in)').forEach(function (el) { el.classList.add('in'); });
}, 1500);
