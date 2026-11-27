import os

SITE = "/downloads/anaelle-site"

# (code, name, arabic_desc, price_or_None, [photo files])
families = [
    ("The Scarf Collection", "A petite flap shoulder bag finished with a playful scarf.", [
        ("ANL-GR-01", "Olive Bloom", "شنطة زيتي بسكارف", (350, 400),
         ["post2-slide5-def4035a.png", "post2-slide6-dbd72c95.png"]),
        ("ANL-BK-02", "Noir Classic", "شنطة سوداء بسكارف", (350, 400),
         ["post2-slide1-3a84d5c6.png", "post2-slide2-0c3fc832.png"]),
        ("ANL-BR-03", "Mocha Elegance", "شنطة بني بسكارف", (350, 400),
         ["post2-slide3-0a9e4692.png", "post2-slide4-a4e5ad87.png"]),
    ]),
    ("The Tote Collection", "A glossy everyday tote with hand-knotted handles. Roomy enough for your whole day.", [
        ("ANL-BK-04", "Onyx Tote", "شنطة توت سوداء", (450, 550),
         ["post3-slide3-94d24c71.png", "post3-slide4-f8b99858.png"]),
        ("ANL-BG-05", "Latte Everyday", "شنطة توت بيج", (450, 550),
         ["post3-slide5-555f0e0b.png", "post3-slide6-9fbeff79.png"]),
        ("ANL-BRG-06", "Burgundy Shine", "شنطة توت برجاندي", (450, 550),
         ["img7.jpg", "img1.jpg", "post3-slide1-9c02aa9f.png", "post3-slide2-93bf1535.png"]),
    ]),
    ("The Belt Collection", "Our signature structured silhouette with a belt detail and gold-tone hardware.", [
        ("ANL-BW-07", "Duo Classic", "أبيض في أسود بحزام", (550, 700),
         ["post1-slide1-06ac5fc7.png", "post1-slide2-8cabf829.png"]),
        ("ANL-HV-08", "Havana Belt", "هافانا بحزام", (550, 700),
         ["post1-slide3-26a5351d.png", "post1-slide4-4ec93bd4.png"]),
        ("ANL-OW-09", "Ivory Pearl", "أوف وايت بحزام", (550, 700),
         ["post1-slide5-18f65ef8.png", "post1-slide6-486d01bd.png"]),
    ]),
    ("The Baguette Collection", "A sleek shoulder baguette with a gold-letter clasp. Your everyday city companion.", [
        ("ANL-BK-10", "Noir Mini", "باجيت سوداء لوجو", (350, 400),
         ["post5-slide3-81f71e79.png", "post5-slide4-2f2e7a00.png"]),
        ("ANL-BRG-11", "Ruby Charm", "باجيت نبيتي لوجو", (350, 400),
         ["post5-slide1-546cf0a5.png", "post5-slide2-94ae21c0.png"]),
        ("ANL-BR-12", "Hazelnut Chic", "باجيت بني لوجو", (350, 400),
         ["post5-slide5-58c1e0a1.png"]),
    ]),
    ("The Monogram Collection", "Monogram canvas with a detachable strap. Goes with everything, everywhere.", [
        ("ANL-BK-13", "Sparkle Monogram", "سوداء مونو جرام", (300, 400),
         ["image-fb74fe15.jpg", "image-a1869fac.jpg", "image-585043a7.jpg", "image-c152bc6a.jpg", "image-0f8bb6fb.jpg"]),
        ("ANL-BG-14", "Vintage Monogram", "بيج مونو جرام", (300, 400),
         ["image-92dcfa7c.jpg", "image-f880a93e.jpg", "image-f164cdbc.jpg", "image-ef1228cc.jpg"]),
    ]),
    ("The Mini Dome Collection", "A classic dome shape in printed canvas with leather trim. Timeless and polished.", [
        ("ANL-BK-16", "Petite Noir", "ميني دوم سوداء", (250, 300),
         ["post4-slide6-dc4e21de.png", "post4-slide7-fbae8af3.png", "post4-slide5-d77bcca1.png"]),
        ("ANL-RD-17", "Rouge Dome", "ميني دوم نبيتي في بيج", (250, 300),
         ["post4-slide1-5a67fe79.png", "post4-slide2-8a838dfe.png"]),
        ("ANL-BR-18", "Checkered Mini", "ميني دوم كاروهات بني", (250, 300),
         ["post4-slide3-9ff647b0.png", "post4-slide4-8d71aebf.png"]),
    ]),
]

SOLD_OUT = {"ANL-BK-02","ANL-BK-04","ANL-BG-05","ANL-BW-07","ANL-HV-08","ANL-BK-16","ANL-RD-17","ANL-BR-18"}

def card_html(code, name, arabic, price, photos):
    sold = code in SOLD_OUT
    thumbs = ""
    if len(photos) > 1:
        thumbs = '<div class="thumbs">' + "".join(
            f'<button class="thumb{" active" if i==0 else ""}" data-full="{fn}" aria-label="Photo {i+1} of {name}"><img src="{fn}" alt="{name}, photo {i+1}" loading="lazy"></button>'
            for i, fn in enumerate(photos)
        ) + '</div>'
    price_html = ""
    if price:
        new, old = price
        price_html = f'<div class="price"><span class="now">{new} EGP</span> <span class="was">{old} EGP</span> <span class="sale-tag">Sale</span></div>'
    order_html = (
        f'<div class="card-order">'
        f'<a class="btn btn-card{" btn-card-sold" if sold else ""}" href="https://ig.me/m/anaelle.eg" target="_blank" rel="noopener">'
        f'{"Sold Out - Enquire" if sold else "Order on Instagram"}</a>'
        f'<p class="order-hint">Mention code <strong>{code}</strong> in your DM</p>'
        f'</div>'
    )
    return f'''
      <article class="card reveal{" sold" if sold else ""}" id="{code.lower()}">
        <div class="card-media">
          <img class="main-img" src="{photos[0]}" alt="{name}">
          {'<span class="soldout-tag">Sold out</span>' if sold else ''}
        </div>
        {thumbs}
        <div class="card-body">
          <h3>{name}</h3>
          <p class="code">{code}</p>
          <p class="ar" dir="rtl" lang="ar">{arabic}</p>
          {price_html}
          {order_html}
        </div>
      </article>'''

sections = []
for fam, fam_desc, items in families:
    cards = "\n".join(card_html(*it) for it in items)
    sections.append(f'''
    <div class="family reveal">
      <h3 class="family-name">{fam}</h3>
      <p class="family-desc">{fam_desc}</p>
    </div>
    <div class="grid">
{cards}
    </div>''')

collection = "\n".join(sections)

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Anaelle | Bags & Accessories</title>
<meta name="description" content="Anaelle: handcrafted-look bags and accessories. Shop the collection and order via Instagram.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Jost:wght@300;400;500&family=Cairo:wght@300;400&display=swap" rel="stylesheet">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>

<header class="nav">
  <div class="nav-inner">
    <a class="wordmark" href="#top"><img class="logo-nav" src="logo.png" alt="Anaelle"></a>
    <nav class="nav-links">
      <a href="#collection">Collection</a>
      <a href="#order">Order</a>
      <a href="#contact">Contact</a>
    </nav>
  </div>
</header>

<section class="hero" id="top">
  <div class="hero-text">
    <img class="logo-hero" src="logo.png" alt="Anaelle, Bags and Accessories">
    <p class="tagline">Pieces made to be carried everywhere.<br>From morning coffee to midnight plans.</p>
    <a class="btn" href="#collection">Shop the Collection</a>
  </div>
  <div class="hero-media">
    <img src="img7.jpg" alt="Anaelle Burgundy Shine tote">
  </div>
</section>

<section class="collection" id="collection">
  <div class="section-head reveal">
    <h2>The Collection</h2>
    <p class="section-sub">Every piece, by name and code. Send us the code when you order.</p>
  </div>
{collection}
</section>

<section class="order" id="order">
  <div class="order-inner reveal">
    <h2>How to Order</h2>
    <p>See something you love? Send us a message on Instagram with the name or code of the bag, and we'll take it from there.</p>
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

with open(os.path.join(SITE, "index.html"), "w") as f:
    f.write(html)
print("index.html rebuilt:", len(families), "families,", sum(len(f[2]) for f in families), "products")
