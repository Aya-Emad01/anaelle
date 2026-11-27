import os

SITE = "/downloads/anaelle-site"

products = [
    {
        "name": "Signature Belt Bag",
        "confirmed": True,
        "desc": "The bag that started it all. A structured silhouette with our signature belt detail and gold-tone hardware.",
        "price": None,
        "photos": [
            ("post1-slide1-06ac5fc7.png", "Black & White"),
            ("post1-slide2-8cabf829.png", "Black & White"),
            ("post1-slide3-26a5351d.png", "Brown"),
            ("post1-slide4-4ec93bd4.png", "Brown"),
            ("post1-slide5-18f65ef8.png", "White"),
            ("post1-slide6-486d01bd.png", "White"),
        ],
        "colors": ["Black & White", "Brown", "White"],
    },
    {
        "name": "Scarf Mini",
        "confirmed": False,
        "desc": "A petite flap shoulder bag finished with a playful polka-dot scarf. Small in size, big on charm.",
        "price": None,
        "photos": [
            ("post2-slide1-3a84d5c6.png", "Black"),
            ("post2-slide2-0c3fc832.png", "Black"),
            ("post2-slide3-0a9e4692.png", "Brown"),
            ("post2-slide4-a4e5ad87.png", "Brown"),
            ("post2-slide5-def4035a.png", "Olive Green"),
            ("post2-slide6-dbd72c95.png", "Olive Green"),
        ],
        "colors": ["Black", "Brown", "Olive Green"],
    },
    {
        "name": "Knotted Tote",
        "confirmed": False,
        "desc": "A glossy everyday tote with hand-knotted handles. Roomy enough for your whole day.",
        "price": None,
        "photos": [
            ("img7.jpg", "Burgundy"),
            ("img1.jpg", "Burgundy"),
            ("post3-slide1-9c02aa9f.png", "Burgundy"),
            ("post3-slide2-93bf1535.png", "Burgundy"),
            ("post3-slide3-94d24c71.png", "Black"),
            ("post3-slide4-f8b99858.png", "Black"),
            ("post3-slide5-555f0e0b.png", "Beige"),
            ("post3-slide6-9fbeff79.png", "Beige"),
        ],
        "colors": ["Burgundy", "Black", "Beige"],
    },
    {
        "name": "Monogram Dome",
        "confirmed": False,
        "desc": "A classic dome shape in printed canvas with leather trim. Timeless, polished, unmistakable.",
        "price": None,
        "photos": [
            ("post4-slide1-5a67fe79.png", "Beige & Burgundy"),
            ("post4-slide2-8a838dfe.png", "Beige & Burgundy"),
            ("post4-slide3-9ff647b0.png", "Brown Checkered"),
            ("post4-slide4-8d71aebf.png", "Brown Checkered"),
            ("post4-slide5-d77bcca1.png", "Black"),
            ("post4-slide6-dc4e21de.png", "Black"),
            ("post4-slide7-fbae8af3.png", "Black"),
        ],
        "colors": ["Beige & Burgundy", "Brown Checkered", "Black"],
    },
    {
        "name": "City Shoulder Bag",
        "confirmed": False,
        "desc": "A sleek shoulder bag with a gold-letter clasp. Your everyday city companion.",
        "price": None,
        "photos": [
            ("post5-slide1-546cf0a5.png", "Red"),
            ("post5-slide2-94ae21c0.png", "Red"),
            ("post5-slide3-81f71e79.png", "Black"),
            ("post5-slide4-2f2e7a00.png", "Black"),
            ("post5-slide5-58c1e0a1.png", "Brown"),
        ],
        "colors": ["Red", "Black", "Brown"],
    },
    {
        "name": "Pink Monogram Bag",
        "confirmed": False,
        "desc": "Soft pink monogram canvas with a detachable strap. Goes with everything, everywhere.",
        "price": (300, 400),
        "photos": [
            ("image-92dcfa7c.jpg", "Pink"),
            ("image-f880a93e.jpg", "Pink"),
            ("image-f164cdbc.jpg", "Pink"),
            ("image-ef1228cc.jpg", "Pink"),
        ],
        "colors": ["Pink"],
    },
    {
        "name": "Black Monogram Bag",
        "confirmed": False,
        "desc": "The classic black monogram, dressed up or down. A forever piece.",
        "price": (300, 400),
        "photos": [
            ("image-fb74fe15.jpg", "Black"),
            ("image-a1869fac.jpg", "Black"),
            ("image-585043a7.jpg", "Black"),
            ("image-c152bc6a.jpg", "Black"),
            ("image-0f8bb6fb.jpg", "Black"),
        ],
        "colors": ["Black"],
    },
]

def card_html(p, idx):
    photos = "".join(
        f'<button class="thumb{" active" if i==0 else ""}" data-full="imgs/{fn}" data-color="{c}" aria-label="Photo {i+1}: {c}"><img src="imgs/{fn}" alt="{p["name"]} in {c}" loading="lazy"></button>'
        for i, (fn, c) in enumerate(p["photos"])
    )
    first_fn, first_c = p["photos"][0]
    if p["price"]:
        new, old = p["price"]
        price = f'<div class="price"><span class="now">{new} EGP</span> <span class="was">{old} EGP</span> <span class="sale-tag">Sale</span></div>'
    else:
        price = ""
    chips = " · ".join(p["colors"])
    return f'''
      <article class="card" id="p{idx}">
        <div class="card-media">
          <img class="main-img" src="imgs/{first_fn}" alt="{p["name"]} in {first_c}">
          <span class="color-label">{first_c}</span>
        </div>
        <div class="thumbs">{photos}</div>
        <div class="card-body">
          <h3>{p["name"]}</h3>
          <p class="colors">{chips}</p>
          <p class="desc">{p["desc"]}</p>
          {price}
        </div>
      </article>'''

cards = "\n".join(card_html(p, i + 1) for i, p in enumerate(products))

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Anaelle | Bags & Accessories</title>
<meta name="description" content="Anaelle: handcrafted-look bags and accessories. Shop the collection and order via Instagram.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>

<header class="nav">
  <div class="nav-inner">
    <a class="wordmark" href="#top">ANAELLE</a>
    <nav class="nav-links">
      <a href="#collection">Collection</a>
      <a href="#order">Order</a>
      <a href="#contact">Contact</a>
    </nav>
  </div>
</header>

<section class="hero" id="top">
  <div class="hero-text">
    <p class="eyebrow">Bags & Accessories</p>
    <h1>Anaelle</h1>
    <p class="tagline">Pieces made to be carried everywhere.<br>From morning coffee to midnight plans.</p>
    <a class="btn" href="#collection">Shop the Collection</a>
  </div>
  <div class="hero-media">
    <img src="imgs/img7.jpg" alt="Anaelle knotted tote in burgundy">
  </div>
</section>

<section class="collection" id="collection">
  <div class="section-head">
    <h2>The Collection</h2>
    <p class="section-sub">Each style, in every color we carry.</p>
  </div>
  <div class="grid">
{cards}
  </div>
</section>

<section class="order" id="order">
  <div class="order-inner">
    <h2>How to Order</h2>
    <p>See something you love? Send us a message on Instagram with the bag and color you want, and we'll take it from there.</p>
    <a class="btn btn-gold" href="https://instagram.com/anaelle.eg" target="_blank" rel="noopener">Order via Instagram DM</a>
  </div>
</section>

<footer class="footer" id="contact">
  <p class="footer-mark">ANAELLE</p>
  <div class="socials">
    <a href="https://instagram.com/anaelle.eg" target="_blank" rel="noopener" aria-label="Instagram">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="2.5" y="2.5" width="19" height="19" rx="5.5"/><circle cx="12" cy="12" r="4.4"/><circle cx="17.6" cy="6.4" r="1.15" fill="currentColor" stroke="none"/></svg>
      <span>Instagram</span>
    </a>
    <a href="https://tiktok.com/@anaelle.eg" target="_blank" rel="noopener" aria-label="TikTok">
      <svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.8 3c.4 2 1.9 3.6 4 3.9v3c-1.6 0-3-.5-4-1.3v6.6c0 3.5-2.5 5.8-5.7 5.8-3 0-5.4-2.3-5.4-5.3 0-3.1 2.6-5.5 5.9-5.2v3.1c-1.5-.3-2.8.7-2.8 2.1 0 1.3 1.1 2.3 2.4 2.3 1.5 0 2.6-1.1 2.6-2.9V3h3z"/></svg>
      <span>TikTok</span>
    </a>
    <a href="https://facebook.com/profile.php?id=61591596042997" target="_blank" rel="noopener" aria-label="Facebook">
      <svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8.5V6.8c0-.8.5-1 .9-1h2.4V2.5H14c-2.6 0-3.9 1.9-3.9 4.1v1.9H7.8V12h2.3v9.5H14V12h2.6l.4-3.5H14z"/></svg>
      <span>Facebook</span>
    </a>
  </div>
  <p class="copyright">&copy; 2026 Anaelle. All rights reserved.</p>
</footer>

<script src="script.js"></script>
</body>
</html>'''

css = ''':root {
  --cream: #faf6ec;
  --cream-2: #f3ecdc;
  --gold: #b9975b;
  --gold-dark: #9a7a40;
  --ink: #2f2820;
  --muted: #7d7264;
  --line: #e4dac4;
}

* { margin: 0; padding: 0; box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  background: var(--cream);
  color: var(--ink);
  font-family: 'Jost', sans-serif;
  font-weight: 300;
  line-height: 1.6;
}
img { display: block; }

h1, h2, h3, .wordmark, .footer-mark {
  font-family: 'Cormorant Garamond', serif;
  font-weight: 500;
  letter-spacing: .04em;
}

/* Nav */
.nav {
  position: sticky; top: 0; z-index: 50;
  background: rgba(250, 246, 236, .92);
  backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--line);
}
.nav-inner {
  max-width: 1180px; margin: 0 auto; padding: 14px 24px;
  display: flex; align-items: center; justify-content: space-between;
}
.wordmark { font-size: 22px; letter-spacing: .28em; color: var(--ink); text-decoration: none; }
.nav-links a {
  color: var(--muted); text-decoration: none; font-size: 13px;
  letter-spacing: .18em; text-transform: uppercase; margin-left: 28px;
  transition: color .2s;
}
.nav-links a:hover { color: var(--gold-dark); }

/* Hero */
.hero {
  max-width: 1180px; margin: 0 auto; padding: 72px 24px 88px;
  display: grid; grid-template-columns: 1.1fr .9fr; gap: 56px; align-items: center;
}
.eyebrow {
  color: var(--gold-dark); font-size: 13px; letter-spacing: .3em;
  text-transform: uppercase; margin-bottom: 18px;
}
.hero h1 { font-size: clamp(56px, 8vw, 96px); line-height: 1; margin-bottom: 22px; }
.tagline { color: var(--muted); font-size: 19px; margin-bottom: 36px; }
.hero-media img {
  width: 100%; aspect-ratio: 4 / 5; object-fit: cover;
  border-radius: 4px; box-shadow: 0 24px 60px rgba(47, 40, 32, .16);
}

.btn {
  display: inline-block; padding: 14px 34px;
  border: 1px solid var(--gold); color: var(--gold-dark);
  text-decoration: none; font-size: 13px; letter-spacing: .22em; text-transform: uppercase;
  transition: background .25s, color .25s;
}
.btn:hover { background: var(--gold); color: #fff; }
.btn-gold { background: var(--gold); color: #fff; }
.btn-gold:hover { background: var(--gold-dark); border-color: var(--gold-dark); }

/* Collection */
.collection { max-width: 1180px; margin: 0 auto; padding: 24px 24px 90px; }
.section-head { text-align: center; margin-bottom: 56px; }
.section-head h2 { font-size: clamp(34px, 4vw, 48px); }
.section-sub { color: var(--muted); font-size: 15px; letter-spacing: .06em; }

.grid {
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 40px 28px;
}
.card {
  background: #fff; border: 1px solid var(--line); border-radius: 4px;
  overflow: hidden; display: flex; flex-direction: column;
  transition: box-shadow .25s, transform .25s;
}
.card:hover { box-shadow: 0 18px 44px rgba(47, 40, 32, .12); transform: translateY(-3px); }
.card-media { position: relative; background: var(--cream-2); }
.main-img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; }
.color-label {
  position: absolute; left: 12px; bottom: 12px;
  background: rgba(250, 246, 236, .92); color: var(--ink);
  font-size: 11px; letter-spacing: .16em; text-transform: uppercase;
  padding: 5px 12px; border-radius: 2px;
}
.thumbs {
  display: flex; gap: 8px; padding: 12px 14px 0; overflow-x: auto;
}
.thumb {
  flex: 0 0 52px; height: 66px; padding: 0; cursor: pointer;
  border: 1px solid var(--line); border-radius: 3px; overflow: hidden;
  background: none; opacity: .65; transition: opacity .2s, border-color .2s;
}
.thumb img { width: 100%; height: 100%; object-fit: cover; }
.thumb.active { border-color: var(--gold); opacity: 1; }
.card-body { padding: 16px 20px 24px; }
.card-body h3 { font-size: 25px; margin-bottom: 4px; }
.colors { color: var(--gold-dark); font-size: 12px; letter-spacing: .14em; text-transform: uppercase; margin-bottom: 10px; }
.desc { color: var(--muted); font-size: 14.5px; margin-bottom: 14px; }
.price .now { font-size: 19px; font-weight: 500; color: var(--ink); }
.price .was { color: var(--muted); text-decoration: line-through; font-size: 14px; margin-left: 8px; }
.sale-tag {
  margin-left: 10px; background: var(--gold); color: #fff;
  font-size: 10.5px; letter-spacing: .18em; text-transform: uppercase;
  padding: 3px 9px; border-radius: 2px; vertical-align: 2px;
}

/* Order */
.order {
  background: var(--cream-2); border-top: 1px solid var(--line); border-bottom: 1px solid var(--line);
  padding: 88px 24px; text-align: center;
}
.order-inner { max-width: 620px; margin: 0 auto; }
.order h2 { font-size: clamp(32px, 4vw, 44px); margin-bottom: 16px; }
.order p { color: var(--muted); font-size: 16.5px; margin-bottom: 32px; }

/* Footer */
.footer { padding: 64px 24px 40px; text-align: center; }
.footer-mark { font-size: 20px; letter-spacing: .3em; margin-bottom: 24px; }
.socials { display: flex; justify-content: center; gap: 36px; margin-bottom: 32px; }
.socials a {
  display: flex; align-items: center; gap: 9px;
  color: var(--muted); text-decoration: none; font-size: 13px;
  letter-spacing: .14em; text-transform: uppercase; transition: color .2s;
}
.socials a:hover { color: var(--gold-dark); }
.socials svg { width: 20px; height: 20px; }
.copyright { color: var(--muted); font-size: 12.5px; letter-spacing: .08em; }

@media (max-width: 980px) {
  .grid { grid-template-columns: repeat(2, 1fr); }
  .hero { grid-template-columns: 1fr; padding: 48px 24px 64px; gap: 40px; }
  .hero-media { max-width: 440px; }
}
@media (max-width: 620px) {
  .grid { grid-template-columns: 1fr; gap: 32px; }
  .nav-links a { margin-left: 16px; font-size: 11.5px; }
  .wordmark { font-size: 18px; }
  .hero h1 { font-size: 52px; }
  .socials { gap: 22px; }
  .socials a span { display: none; }
}
'''

js = '''document.querySelectorAll('.card').forEach(function (card) {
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
'''

with open(os.path.join(SITE, "index.html"), "w") as f:
    f.write(html)
with open(os.path.join(SITE, "style.css"), "w") as f:
    f.write(css)
with open(os.path.join(SITE, "script.js"), "w") as f:
    f.write(js)
print("built", os.listdir(SITE))
