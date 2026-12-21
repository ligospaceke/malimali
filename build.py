#!/usr/bin/env python3
"""Generates every HTML page, sitemap.xml and data/products.json.
Edit SITE and the copy below, edit data/prices.json for prices, then run:  python3 build.py
"""
import json, os, html
SITE = "https://YOUR-USERNAME.github.io/mali-mali-kimana"   # no trailing slash
NAME = "Mali Mali Kimana"
PHONE_DISPLAY = "[PHONE NUMBER]"
ADDRESS = "Kimana town, Kajiado County, Kenya"
HOURS = "[OPENING HOURS]"
E = html.escape

TIERS = [("piece","Piece","piece",1),("half_dozen","Half-dozen (6)","half-dozen",6),("dozen","Dozen (12)","dozen",12),("carton","Carton","carton",None)]
CATS = {
 "cookware":("Cookware &amp; sufurias","Aluminium sufurias, degchis, pans, kettles and pressure cookers. Every sufuria is checked for gauge, handles and lids before it is sold."),
 "tableware":("Tableware, flasks &amp; kitchen tools","Dinner sets, cutlery, thermos flasks, knives, chopping boards, jugs and serving trays for homes, hotels and events."),
 "plastics":("Plastics, cleaning &amp; hardware","Strong plastic basins, buckets, crates, chairs, dish racks, dustbins, mops, brooms and basic hardware."),
 "packaging":("Packaging &amp; carry supplies","Paper and polythene bags, food storage bags and takeaway containers for shops, food sellers and event caterers."),
 "kits":("Catering kits","Ready-packed bundles scaled by guest count for weddings, ruracio, funerals, church and school events."),
}
# id, name, category, size note, description, carton qty (None = no tiers beyond piece), tier keys
P=[]
def add(i,n,c,s,d,carton=12,tiers=("piece","half_dozen","dozen","carton")): P.append((i,n,c,s,d,carton,tiers))
for sz,l,who in [("24","8","a small family or bedsitter"),("28","12","a family of five to eight"),("32","18","Sunday lunch and visitors"),("36","28","bigger gatherings and visitors"),("40","40","caterers and canteens"),("50","70","caterers, canteens and events")]:
    add(f"sufuria-{sz}cm",f"Aluminium sufuria {sz}cm / {l}L","cookware",f"{sz}cm, {l} litres",f"Durable aluminium sufuria with a snug lid, a good size for {who}.",6)
add("degchi-60cm","Commercial degchi 60cm / 90L","cookware","60cm, 90 litres","Extra-large degchi for schools, institutions and big events. Ordered to source.",None,("piece",))
add("sufuria-set-4pc","Sufuria set, 4-piece assorted","cookware","4L to 8L","A starter set of four nesting sufurias with lids, popular with newlyweds and first-time households.",6)
add("frying-pan","Non-stick frying pan","cookware","Assorted sizes","Non-stick frying pan for everyday cooking.",12)
add("chapati-pan","Non-stick chapati pan","cookware","Flat pan","Flat non-stick pan sized for chapati and pancakes.",12)
add("whistling-kettle","Whistling tea kettle","cookware","Non-electric","Stovetop kettle that whistles when the water boils.",12)
add("pressure-cooker","Pressure cooker","cookware","Non-electric","Cook beans, ndengu and meat faster and with less fuel.",4)
add("dinner-set-12pc","Dinner set, 12-piece","tableware","Porcelain or melamine","A 12-piece set for a small family, packed to reduce breakage.",4)
add("dinner-set-24pc","Dinner set, 24-piece","tableware","Porcelain or melamine","A 24-piece set for families who host often.",2)
add("dinner-set-72pc","Dinner set, 72-piece","tableware","Porcelain","Large set for weddings and big households. Ordered to source.",None,("piece",))
add("flask-1l","Thermos vacuum flask 1L","tableware","1 litre","Keeps tea hot for hours. We check the insulation seal before sale.",12)
add("flask-2l","Thermos vacuum flask 2L","tableware","2 litres","A family-size flask for tea at home, at church or at work.",12)
add("flask-32l","Thermos vacuum flask 3.2L","tableware","3.2 litres","Large flask for events and institutions.",6)
add("cutlery-spoons","Stainless steel spoons","tableware","Table or tea spoons","Rust-resistant stainless steel spoons, sold by the dozen or carton for homes and caterers.",12)
add("kitchen-knife","Kitchen knife and chopping board","tableware","Set","Everyday kitchen knife with a chopping board.",12)
add("serving-tray","Serving tray and water jug","tableware","Assorted","Plastic serving trays and water jugs for the table.",12)
add("basin","Plastic basin","plastics","Small, medium, large","Heavy-duty basin for washing and laundry. Nests by size to save space.",12)
add("bucket","Plastic bucket with handle","plastics","10L and 20L","Strong bucket for water and the compound.",12)
add("crate","Storage crate","plastics","18L to 60L","Stackable plastic crate for storage and transport.",6)
add("chair","Plastic chair","plastics","Stackable","Outdoor plastic chair, popular for events and compounds.",8)
add("dish-rack","Dish rack and drainer","plastics","Standard","Keeps washed plates and cups tidy and dry.",6)
add("dustbin","Dustbin","plastics","With lid","Refuse container with a lid.",6)
add("mop-broom","Mop, broom and dustpan","plastics","Cleaning","Floor mops, brooms and dustpans.",12)
add("padlock","Padlock","plastics","Basic hardware","Basic padlocks for doors, gates and stores.",12)
add("paper-bags","Paper carrier bags","packaging","Kraft, assorted sizes","Kraft paper bags for shops, boutiques and takeaway.",None,("piece","dozen","carton"))
add("polythene-bags","Polythene carrier bags","packaging","Assorted","Carrier bags and reusable bags, sold by the pack, bundle or carton.",None,("piece","dozen","carton"))
add("storage-bags","Food storage bags and wraps","packaging","Assorted","Food storage bags and packaging wraps.",None,("piece","dozen","carton"))
add("takeaway-boxes","Takeaway containers","packaging","Assorted","Takeaway food containers for restaurants and caterers.",None,("piece","dozen","carton"))
for g in (50,100,200):
    add(f"kit-{g}",f"Catering kit for {g} guests","kits",f"{g} guests",f"Bundle of sufurias, serving trays, cutlery and flasks sized for about {g} guests. Contents confirmed on WhatsApp.",None,("piece",))

prices = {}
if os.path.exists("data/prices.json"): prices=json.load(open("data/prices.json"))
products=[]
for i,n,c,s,d,carton,tiers in P:
    ts=[]
    for k,label,short,q in TIERS:
        if k not in tiers: continue
        if k=="carton": q=carton or 24
        pr=prices.get(i,{}).get(k)
        lab = "Kit" if c=="kits" else label
        sh = "kit" if c=="kits" else short
        ts.append({"tier":k,"label":lab,"short":sh,"unit_qty":q if c!="kits" else 1,"price_kes":pr})
    products.append({"id":i,"name":n,"category":c,"size":s,"description":d,"in_stock":True,"tiers":ts})
json.dump(products,open("data/products.json","w"),indent=1)
if not os.path.exists("data/prices.json"):
    json.dump({"sufuria-36cm":{"piece":None,"dozen":None}},open("data/prices.json","w"),indent=1)

NAV=[("index.html","Home"),("shop.html","Shop"),("gallery.html","Gallery"),("about.html","About"),("contact.html","Contact")]
def head(title,desc,path,extra=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/{path}">
<meta name="theme-color" content="#C9AD82">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;700&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''
def header(cur):
    links="".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'''<header class="site"><div class="wrap">
<a class="brand" href="index.html"><span class="mark" aria-hidden="true">MM</span>{NAME}</a>
<button class="menubtn" aria-expanded="false" aria-controls="mainnav">Menu</button>
<nav class="main" id="mainnav" aria-label="Main">{links}<a class="cartlink" href="cart.html"{" aria-current=\"page\"" if cur=="cart.html" else ""}>Cart (<span data-cart-count>0</span>)</a></nav>
</div></header>
<main id="main">
'''
FOOT=f'''</main>
<footer class="site"><div class="wrap"><div class="grid">
<div><h3>{NAME}</h3><p>Household goods, cookware, plastics, packaging and catering equipment in Kimana, Kajiado County. Retail by the piece, wholesale by the dozen and carton.</p></div>
<div><h3>Pages</h3><p><a href="index.html">Home</a><br><a href="shop.html">Shop</a><br><a href="gallery.html">Gallery</a><br><a href="about.html">About us</a><br><a href="contact.html">Contact</a></p></div>
<div><h3>Visit or message us</h3><p>{ADDRESS}<br>WhatsApp: {PHONE_DISPLAY}<br>Open: {HOURS}<br><a href="#" data-wa="Hello, I would like to ask about your products.">Chat on WhatsApp</a></p></div>
</div><small>© 2026 {NAME}. All rights reserved.</small></div></footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="js/config.js"></script>
<script src="js/app.js"></script>
</body></html>
'''
LD=f'''<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"HomeGoodsStore","name":NAME,"url":SITE+"/","description":"Household goods, cookware, sufurias, plastics, packaging and catering equipment in Kimana, Kajiado County, Kenya.","address":{"@type":"PostalAddress","addressLocality":"Kimana","addressRegion":"Kajiado County","addressCountry":"KE"},"telephone":"[PHONE NUMBER]","priceRange":"KSh"})}</script>
'''
def write(path,title,desc,body,cur,extra=""):
    open(path,"w").write(head(title,desc,path,extra)+header(cur)+body+FOOT)
def pagehead(h,p): return f'<section class="pagehead"><div class="wrap"><h1>{h}</h1><p>{p}</p></div></section>\n'
def ph(label,img): return f'<div class="ph"><img src="{img}" alt="" onerror="this.remove()" loading="lazy"><span>{label}</span></div>'

# ---------- HOME ----------
ladder="".join(f'<circle cx="110" cy="{270-r}" r="{r}" fill="{f}" stroke="#7A5B38" stroke-width="1.5"/>' for r,f in [(76,"#FFFBEA"),(62,"#F2E3A0"),(52,"#FFFBEA"),(44,"#F2E3A0"),(36,"#FFFBEA"),(28,"#F2E3A0")])
labs="".join(f'<line x1="110" y1="{270-2*r}" x2="198" y2="{270-2*r}" stroke="#7A5B38" stroke-width="1"/><text x="204" y="{274-2*r}" font-size="12" fill="#35291C">{t}</text>' for r,t in [(76,"50cm / 70L"),(62,"40cm / 40L"),(52,"36cm / 28L"),(44,"32cm / 18L"),(36,"28cm / 12L"),(28,"24cm / 8L")])
svg=f'<svg viewBox="0 0 320 290" role="img" aria-label="Nested aluminium sufurias from 24cm to 50cm" style="width:100%;max-width:380px;margin:auto;display:block">{ladder}{labs}</svg>'
home=f'''<section class="hero"><div class="wrap"><div>
<h1>Household goods, sufurias and catering equipment in Kimana, Kajiado County</h1>
<p class="lead">{NAME} sells the everyday things a Kenyan home and kitchen needs: aluminium sufurias, dinner sets, thermos flasks, cutlery, plastic basins and buckets, storage crates, paper and polythene bags, and ready catering kits. Buy one piece for your home, or a dozen or carton at a lower price for your chama, duka, school or event.</p>
<div class="cta"><a class="btn" href="shop.html">Shop now</a><a class="btn alt" href="#" data-wa="Hello, I would like today's prices.">Get today's price on WhatsApp</a></div>
</div><div>{svg}<p style="text-align:center;font-size:.9rem;margin-top:8px">Our sufuria range, from a small family pot to a caterer's 70-litre.</p></div></div></section>
<section class="sec paper"><div class="wrap narrow"><h2>Welcome to {NAME}</h2>
<p>"Mali Mali" means "goods" in Swahili, and that is exactly what we stock: practical, durable goods for the home, the kitchen and the event tent. Our shop in Kimana serves families in Kimana and the villages around it, shoppers travelling the Loitokitok and Namanga roads, hotels and lodges near Amboseli, schools, churches, caterers and small traders who buy from us to resell.</p>
<p>We keep prices fair and clear. Because import and factory costs move, we confirm today's price and stock with you on WhatsApp before you pay, so you never get a surprise at the counter.</p></div></section>
<section class="sec"><div class="wrap"><h2>What we sell</h2><div class="grid">
<div class="card"><h3>Cookware and sufurias</h3><p>Aluminium sufurias from 24cm to 50cm, large 90-litre degchis, non-stick frying and chapati pans, pressure cookers and whistling kettles. <a href="shop.html#cookware">See cookware</a></p></div>
<div class="card"><h3>Tableware and flasks</h3><p>Porcelain and melamine dinner sets from 12 to 72 pieces, stainless steel cutlery, thermos flasks from 1L to 3.2L, knives, jugs and trays. <a href="shop.html#tableware">See tableware</a></p></div>
<div class="card"><h3>Plastics and cleaning</h3><p>Basins, buckets, storage crates, plastic chairs, dish racks, dustbins, mops, brooms and padlocks. <a href="shop.html#plastics">See plastics</a></p></div>
<div class="card"><h3>Packaging</h3><p>Kraft paper bags, polythene carrier bags, food storage bags and takeaway containers by the pack or carton. <a href="shop.html#packaging">See packaging</a></p></div>
<div class="card"><h3>Catering kits</h3><p>Bundles for 50, 100 or 200 guests: sufurias, trays, cutlery and flasks in one order. <a href="shop.html#kits">See kits</a></p></div></div></div></section>
<section class="sec band"><div class="wrap split"><div><h2>Our story</h2>
<p>{NAME} started from a simple problem: people in Kimana should not need a trip to Nairobi to find a good sufuria, a strong basin or a full dinner set. [ADD THE REAL FOUNDING STORY HERE: who started the shop, when, and why.]</p>
<p>We buy from trusted Kenyan makers of aluminium cookware and plastics, and from Nairobi wholesale markets for imported stainless steel, porcelain and flasks. Before we pay a supplier we inspect the aluminium gauge, the flask seals, the plastic thickness and the porcelain for breakage.</p>
<p><a href="about.html">Read more about us</a></p></div>{ph("Photo: the shop or the owner","img/hero/story.jpg")}</div></section>
<section class="sec"><div class="wrap"><h2>Which sufuria size should I buy?</h2>
<div class="grid"><div class="card"><h3>Small family or bedsitter</h3><p>24cm / 8L sufuria, or a 4-piece assorted set.</p></div><div class="card"><h3>Family of five to eight</h3><p>28cm / 12L sufuria.</p></div><div class="card"><h3>Sunday lunch and visitors</h3><p>32cm / 18L or 36cm / 28L sufuria.</p></div><div class="card"><h3>Caterers and canteens</h3><p>40cm / 40L and 50cm / 70L sufurias.</p></div><div class="card"><h3>Schools and institutions</h3><p>60cm / 90L commercial degchi.</p></div></div></div></section>
<section class="sec paper"><div class="wrap"><h2>Buy by the piece, dozen or carton</h2>
<p class="narrow">Walk-in households pay the single-piece price. Chamas, small dukas and resellers get a lower price per item on half-dozens and dozens. Caterers, schools and sub-dealers get the lowest price on cartons and event bundles. You can mix piece and wholesale lines in one order.</p>
<h2 style="margin-top:28px">How to order</h2>
<ol class="steps narrow"><li>Browse the <a href="shop.html">shop</a> and add items by piece, half-dozen, dozen or carton.</li><li>Open your cart and send the order to us on WhatsApp with your name and town.</li><li>We confirm stock, today's price and the delivery fee.</li><li>Pay by M-Pesa, or on delivery within town. Upcountry orders are paid before dispatch.</li><li>Collect in Kimana, or we send your goods by boda or SACCO bus with a photo of the packed parcel.</li></ol></div></section>
<section class="sec"><div class="wrap narrow"><h2>Find us in Kimana</h2>
<p>We are in Kimana town, Kajiado County, close to the Amboseli area and the road to Loitokitok and Namanga. [ADD EXACT ADDRESS AND A LANDMARK.] We serve walk-in customers, and we deliver within town and send parcels to other parts of Kenya.</p>
<p><a class="btn" href="contact.html">Contact and directions</a></p></div></section>
'''
write("index.html",f"{NAME} | Household Goods, Sufurias & Catering Equipment in Kimana","Buy sufurias, dinner sets, flasks, plastic basins, packaging and catering kits in Kimana, Kajiado County. Retail and wholesale prices, delivery across Kenya.",home,"index.html",LD)

# ---------- SHOP ----------
chips='<button class="chip" data-f="all" aria-pressed="true">All</button>'+"".join(f'<button class="chip" data-f="{k}" aria-pressed="false">{v[0]}</button>' for k,v in CATS.items())
shop=pagehead("Shop","Choose how you buy: by the piece for your home, or by the half-dozen, dozen or carton for less per item. Prices are confirmed on WhatsApp before you pay.")+'<section class="sec"><div class="wrap"><div class="note">Prices are listed per item at each pack size. Where a price shows "Price on WhatsApp", send your cart and we reply with today\'s price.</div><div class="tabs" style="margin-top:14px"><div class="chips" data-filter-group="section.cat" style="margin:0">'+chips+'</div></div>'
for k,(t,d) in CATS.items():
    shop+=f'<section class="cat" data-cat="{k}" id="{k}" style="padding-top:24px"><h2>{t}</h2><p class="narrow">{d}</p><div class="grid">'
    for p in [x for x in products if x["category"]==k]:
        opts="".join(f'<option value="{t_["tier"]}" data-price="{t_["price_kes"] or ""}" data-unitqty="{t_["unit_qty"]}" data-short="{E(t_["short"]+(" of "+str(t_["unit_qty"]) if t_["tier"]=="carton" and p["category"]!="kits" else ""))}">{t_["label"]}</option>' for t_ in p["tiers"])
        shop+=f'''<article class="card prod"><h3>{E(p["name"])}</h3><p class="meta">{E(p["size"])}</p><p style="margin:0">{E(p["description"])}</p>
<form data-id="{p["id"]}" data-name="{E(p["name"])}"><div class="buy"><div><label for="t-{p["id"]}">Pack size</label><select id="t-{p["id"]}">{opts}</select></div><div><label for="q-{p["id"]}">Qty</label><input id="q-{p["id"]}" type="number" min="1" value="1"></div><button class="btn" type="submit">Add to cart</button></div><p class="price" style="margin:8px 0 0" aria-live="polite"></p></form></article>'''
    shop+='</div></section>'
shop+='</div></section>'
write("shop.html",f"Shop Sufurias, Dinner Sets, Plastics & Catering Kits | {NAME}","Browse aluminium sufurias, dinner sets, thermos flasks, cutlery, plastic basins, crates, paper bags and catering kits. Buy by piece, dozen or carton in Kimana.",shop,"shop.html")

# ---------- GALLERY ----------
G=[("cookware","Nested aluminium sufurias, 24cm to 50cm","Our full sufuria range, nested by size."),("tableware","Porcelain dinner sets","12-piece to 72-piece sets for homes and weddings."),("tableware","Thermos vacuum flasks","1L to 3.2L flasks for tea at home and at events."),("plastics","Plastic basins and buckets","Strong, stackable and sold by the dozen."),("kits","Catering kit for 100 guests","Sufurias, trays and cutlery in one bundle."),("parcels","Parcel packed for upcountry","Each parcel is photographed before dispatch."),("shop","Inside our shop in Kimana","Come and compare sizes in person."),("packaging","Paper and polythene bags","Bundles and cartons for shops and takeaway.")]
gc=[("all","All"),("cookware","Cookware"),("tableware","Tableware"),("plastics","Plastics"),("packaging","Packaging"),("kits","Catering kits"),("parcels","Packed parcels"),("shop","Our shop")]
gal=pagehead("Gallery","See our stock, our shop and how we pack your order. Replace the placeholders with your own photos in img/gallery/.")+'<section class="sec"><div class="wrap"><div class="chips" data-filter-group=".fig">'+"".join(f'<button class="chip" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{v}</button>' for k,v in gc)+'</div><div class="grid">'
for n,(c,t,cap) in enumerate(G,1):
    gal+=f'<figure class="fig" data-cat="{c}" style="margin:0">{ph(t,f"img/gallery/{n}.jpg").replace(chr(34)+chr(34),chr(34)+t+chr(34),1)}<figcaption><strong>{t}.</strong> {cap} <a href="shop.html">Shop this</a></figcaption></figure>'
gal+='</div></div></section>'
write("gallery.html",f"Photo Gallery | {NAME}","Photos of our sufurias, dinner sets, flasks, plastics, catering kits and packed parcels from our shop in Kimana, Kajiado County.",gal,"gallery.html")

# ---------- ABOUT ----------
about=pagehead("About us",f"The story, sourcing and service behind {NAME}.")+f'''<section class="sec"><div class="wrap split"><div><h2>Who we are</h2><p>{NAME} is a household goods and catering equipment store in Kimana, Kajiado County. We sell at retail to families and at wholesale to chamas, caterers, schools and small shops. [ADD OWNER NAME, YEAR STARTED AND THE REASON YOU OPENED.]</p><p>We focus on durable, non-electric goods that people use every day: sufurias, cutlery, plastics, dinner sets, flasks and packaging.</p></div>{ph("Photo: owner or team","img/hero/about.jpg")}</div></section>
<section class="sec band"><div class="wrap narrow"><h2>Where our goods come from</h2><p>We source in three ways. First, direct from Kenyan factories that make aluminium cookware and plastics, which gives steady supply and consistent quality. Second, from the wholesale markets in Nairobi for imported stainless steel, porcelain, flasks and packaging. Third, in bulk ahead of busy seasons such as December, wedding and ruracio seasons and back-to-school.</p><p>Before we pay, we inspect aluminium gauge, flask insulation seals, plastic thickness and breakage on porcelain. That is how we keep quality steady and returns low.</p></div></section>
<section class="sec"><div class="wrap narrow"><h2>Who we serve</h2><p>Households and newlyweds setting up a home. Chamas and groups that buy together. Small dukas and resellers in Kimana and nearby towns. Caterers, canteens, schools, churches and lodges that need large pots, trays and cutlery for many people.</p>
<h2>Delivery, payment and breakage</h2><p>We deliver by boda boda within Kimana. For other towns we dispatch the next day by courier or SACCO bus, with a photo of your packed parcel. Pay by M-Pesa Till or Paybill, or cash on delivery within town. Upcountry orders need a deposit or full payment before dispatch. [CONFIRM DELIVERY ZONES, FEES AND BREAKAGE POLICY.]</p>
<p>Tell us within 24 hours if something arrives broken or a lid is missing and we will make it right. [CONFIRM POLICY.]</p><p><a class="btn" href="shop.html">Start shopping</a></p></div></section>'''
write("about.html",f"About {NAME} | Household Goods Supplier in Kimana","Learn how Mali Mali Kimana sources sufurias, plastics, dinner sets and packaging, who we serve, and how delivery and payment work.",about,"about.html")

# ---------- CONTACT ----------
contact=pagehead("Contact us","Ask about a product, a bulk price or delivery. We reply the same day.")+f'''<section class="sec"><div class="wrap split" style="align-items:start"><form class="form card" id="contact-form"><h2>Send us a message</h2>
<label for="cn">Your name</label><input id="cn" name="name" required autocomplete="name">
<label for="cp">Phone or WhatsApp number</label><input id="cp" name="phone" type="tel" required autocomplete="tel">
<label for="ct">Your town</label><input id="ct" name="town" autocomplete="address-level2">
<label for="cm">What do you need?</label><textarea id="cm" name="message" rows="5" required></textarea>
<p style="margin:14px 0 0"><button class="btn" type="submit">Send on WhatsApp</button></p></form>
<div><h2>Visit or call</h2><p><strong>{NAME}</strong><br>{ADDRESS}<br>[EXACT ADDRESS AND LANDMARK]</p><p>WhatsApp: {PHONE_DISPLAY}<br>Phone: {PHONE_DISPLAY}<br>Open: {HOURS}</p><p><a class="btn" href="#" data-wa="Hello, I would like to ask about your products.">Chat on WhatsApp</a></p>
<h2 style="margin-top:24px">Delivery</h2><p>Same-day delivery in Kimana by boda boda. Next-day dispatch to other towns by courier or SACCO bus. [CONFIRM FEES.]</p>{ph("Map or shop location photo","img/hero/map.jpg")}</div></div></section>'''
write("contact.html",f"Contact & Directions | {NAME}, Kimana, Kajiado County","Contact Mali Mali Kimana on WhatsApp or visit our shop in Kimana, Kajiado County. Ask about sufurias, dinner sets, plastics, packaging and bulk prices.",contact,"contact.html",LD)

# ---------- CART ----------
cart=pagehead("Your cart","Review your items, then send the order to us on WhatsApp. We confirm today's price, stock and delivery before you pay.")+'''<section class="sec"><div class="wrap narrow"><div id="cart-items" aria-live="polite"></div>
<div id="order-panel" hidden><p style="font-size:1.15rem;margin-top:14px"><strong>Total:</strong> <span id="cart-total" class="price"></span></p>
<form class="form card" id="order-form"><h2>Your details</h2>
<label for="on">Your name</label><input id="on" name="name" required autocomplete="name">
<label for="ot">Town or area</label><input id="ot" name="town" required>
<label for="od">Delivery</label><select id="od" name="delivery"><option>Collect in Kimana</option><option>Delivery within Kimana</option><option>Send upcountry by SACCO or courier</option></select>
<label for="op">Payment</label><select id="op" name="payment"><option>M-Pesa Till or Paybill</option><option>Cash on delivery (within town)</option></select>
<label for="oo">Notes (optional)</label><textarea id="oo" name="notes" rows="3"></textarea>
<p style="margin:14px 0 0"><button class="btn" type="submit">Send order on WhatsApp</button></p></form></div></div></section>'''
write("cart.html",f"Your Cart | {NAME}","Review your cart and send your order to Mali Mali Kimana on WhatsApp.",cart,"cart.html",'<meta name="robots" content="noindex">\n')

# ---------- 404, sitemap, robots, favicon ----------
open("404.html","w").write(head("Page not found | "+NAME,"Page not found.","404.html",'<meta name="robots" content="noindex">\n')+header("")+'<section class="sec"><div class="wrap narrow"><h1>Page not found</h1><p>The page you wanted does not exist. Try the <a href="shop.html">shop</a> or go back <a href="index.html">home</a>.</p></div></section>'+FOOT)
pages=["index.html","shop.html","gallery.html","about.html","contact.html"]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{SITE}/{p}</loc></url>\n" for p in pages)+"</urlset>\n")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
open("favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#C9AD82" stroke="#7A5B38" stroke-width="3"/><text x="32" y="41" text-anchor="middle" font-family="Georgia,serif" font-size="26" font-weight="700" fill="#4A3824">MM</text></svg>')
print("built",len(products),"products")
