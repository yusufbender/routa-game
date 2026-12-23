"""Sayfayı üretir: python build.py  (template.html + aşağıdaki metinler -> index.html (TR), en/index.html (EN))"""
from pathlib import Path

HERE = Path(__file__).parent
PLAY = ("https://play.google.com/store/apps/details?id=com.benderedge.routa"
        "&amp;utm_source=instagram&amp;utm_medium=social&amp;utm_campaign=routa_bio")
BASE = "https://yusufbender.github.io/routa-game/"
LEGAL = "https://yusufbender.github.io/routa-legal/"
# dosya, ad, genişlik, yükseklik, yük (TR, EN)
TRUCKS = [("minik", "Pip", 440, 324, "Gıda", "Food"), ("kasa", "Toto", 440, 372, "Gıda", "Food"),
          ("damper", "Rocky", 440, 346, "Maden", "Mining"), ("benny", "Benny", 440, 383, "Gıda", "Food"),
          ("dolly", "Dolly", 440, 361, "Sıvı", "Liquid"), ("packy", "Packy", 440, 399, "Eşya", "Goods"),
          ("breezy", "Breezy", 440, 330, "Yolcu", "Passengers"), ("barley", "Barley", 440, 347, "Çiftlik", "Farm"),
          ("atlas", "Atlas", 440, 363, "Gıda", "Food"), ("kaptan", ("Kaptan", "Captain"), 440, 363, "Gıda", "Food"),
          ("boulder", "Boulder", 440, 331, "Maden", "Mining"), ("colossus", ("Kolos", "Colossus"), 440, 290, "Maden", "Mining")]
SHOTS = [("map", "Adan", "Your island"), ("send", "Rota kur", "Set a route"),
         ("garage", "Garaj", "Garage"), ("contracts", "Kontratlar", "Contracts")]

TEXT = {
    "tr": dict(
        title="Routa: Kamyon Filonu Kur, Adanı Büyüt", locale="tr_TR",
        desc="Minik bir kamyonla başla, siparişleri taşı, köyleri şehre dönüştür. Google Play'de ücretsiz.",
        h1="Minik bir kamyonla başla, dev bir filo kur.",
        sub="Siparişleri taşı, fabrikalar kur, köyleri şehre dönüştür.",
        cta="Google Play'den ücretsiz indir", cta_short="Ücretsiz indir",
        note="Android için. Reklam ve uygulama içi satın alma içerir.",
        hero_alt="Oyundan görüntü: küçük kamyon yerini gittikçe büyüyen kamyonlara bırakıyor, arkadaki köy şehre dönüşüyor",
        motion_on="Videoları durdur", motion_off="Videoları oynat",
        flow_h="Oyun böyle akıyor", s1="Siparişi seç, kamyonu gönder", s2="Tesis kur, yolunu bağla",
        s3="Kamyonunu yolda izle", s4="Teslim et, seviye atla",
        fleet_h="Filonla tanış", fleet_p="Kamyonetten dev tıra, 40'tan fazla araç.",
        island_h="Ada seninle büyür", t1="Köyler kocaman şehirlere dönüşür", t2="Fabrikalar yeni ürünler üretir",
        t3="Limandan gemiler yola çıkar", night_h="Gece olur, teslimat sürer.",
        shots_h="Oyunun içinden", end_h="İlk kamyonun hazır.",
        f_priv="Gizlilik", f_del="Veri silme", f_sup="Destek",
        privacy=LEGAL + "privacy-tr.html", url=BASE, other="en", other_name="English", other_url="en/", root=""),
    "en": dict(
        title="Routa: Build a Truck Fleet, Grow Your Island", locale="en_US",
        desc="Start with one tiny truck, deliver orders and turn villages into cities. Free on Google Play.",
        h1="Start with one tiny truck, build a giant fleet.",
        sub="Deliver orders, build factories, turn villages into cities.",
        cta="Get it free on Google Play", cta_short="Get it free",
        note="For Android. Contains ads and in-app purchases.",
        hero_alt="In-game footage: a small truck gives way to bigger and bigger trucks while the village behind grows into a city",
        motion_on="Pause videos", motion_off="Play videos",
        flow_h="How it plays", s1="Pick an order, send a truck", s2="Build a facility, connect the road",
        s3="Watch your truck drive", s4="Deliver and level up",
        fleet_h="Meet your fleet", fleet_p="Over 40 vehicles, from pickups to giant rigs.",
        island_h="The island grows with you", t1="Villages turn into big cities", t2="Factories make new products",
        t3="Ships set sail from the port", night_h="Night falls. Deliveries go on.",
        shots_h="Inside the game", end_h="Your first truck is ready.",
        f_priv="Privacy", f_del="Data deletion", f_sup="Support",
        privacy=LEGAL + "privacy-en.html", url=BASE + "en/", other="tr", other_name="Türkçe", other_url="../", root="../"),
}

template = (HERE / "template.html").read_text(encoding="utf-8")
for i, (lang, text) in enumerate(TEXT.items()):
    root = text["root"]
    values = dict(text, lang=lang, play=PLAY)
    values["trucks"] = "\n".join(
        f'    <li><img src="{root}media/trucks/{f}.webp" alt="" width="{w}" height="{h}" loading="lazy">'
        f'<b>{n if isinstance(n, str) else n[i]}</b><span>{(tr, en)[i]}</span></li>' for f, n, w, h, tr, en in TRUCKS)
    values["shots"] = "\n".join(
        f'    <figure><img src="{root}media/shots/{f}-{lang}.webp" alt="{(tr, en)[i]}" width="1280" height="720" loading="lazy">'
        f'<figcaption>{(tr, en)[i]}</figcaption></figure>' for f, tr, en in SHOTS)
    page = template
    for key, value in values.items():
        page = page.replace("{{" + key + "}}", value)
    assert "{{" not in page, page[page.index("{{"):][:40]
    out = HERE / ("index.html" if lang == "tr" else "en/index.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8", newline="\n")
    print(out)
