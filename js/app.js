(function(){
  var CFG = window.MM, KEY = "mm_cart_v1";
  function load(){ try{ return JSON.parse(localStorage.getItem(KEY))||[]; }catch(e){ return []; } }
  function save(c){ try{ localStorage.setItem(KEY, JSON.stringify(c)); }catch(e){} badge(); }
  function badge(){ var n=load().reduce(function(a,i){return a+i.qty;},0); document.querySelectorAll("[data-cart-count]").forEach(function(el){el.textContent=n;}); }
  function money(n){ return CFG.currency+" "+Math.round(n).toLocaleString("en-KE"); }
  function toast(msg){ var t=document.getElementById("toast"); if(!t) return; t.textContent=msg; t.classList.add("show"); clearTimeout(t._h); t._h=setTimeout(function(){t.classList.remove("show");},2200); }
  function lineTotal(i){ return i.price==null ? null : i.price*i.unitQty*i.qty; }
  function waLink(text){ return "https://wa.me/"+CFG.whatsapp+"?text="+encodeURIComponent(text); }

  // mobile menu
  var mb=document.querySelector(".menubtn"), nav=document.getElementById("mainnav");
  if(mb&&nav) mb.addEventListener("click",function(){ var o=nav.classList.toggle("open"); mb.setAttribute("aria-expanded",o); });

  // generic WhatsApp links
  document.querySelectorAll("[data-wa]").forEach(function(a){ a.href=waLink(a.getAttribute("data-wa")||"Hello Mali Mali Kimana, I would like to ask about your products."); });

  // shop: add to cart
  document.querySelectorAll(".prod form").forEach(function(f){
    var sel=f.querySelector("select"), out=f.querySelector(".price");
    function show(){ var o=sel.selectedOptions[0]; var p=o.dataset.price; out.textContent = p ? money(p*o.dataset.unitqty)+" per "+o.dataset.short : "Price on WhatsApp"; }
    sel.addEventListener("change",show); show();
    f.addEventListener("submit",function(e){
      e.preventDefault();
      var o=sel.selectedOptions[0], qty=Math.max(1,parseInt(f.querySelector("input").value,10)||1);
      var id=f.dataset.id, key=id+":"+o.value, c=load(), hit=c.filter(function(i){return i.key===key;})[0];
      if(hit) hit.qty+=qty; else c.push({key:key,name:f.dataset.name,tier:o.dataset.short,unitQty:+o.dataset.unitqty,price:o.dataset.price?+o.dataset.price:null,qty:qty});
      save(c); toast("Added to cart: "+f.dataset.name);
    });
  });

  // gallery + shop filters
  document.querySelectorAll("[data-filter-group]").forEach(function(g){
    var items=document.querySelectorAll(g.dataset.filterGroup);
    g.querySelectorAll(".chip").forEach(function(ch){ ch.addEventListener("click",function(){
      g.querySelectorAll(".chip").forEach(function(x){x.setAttribute("aria-pressed",x===ch);});
      items.forEach(function(it){ it.hidden = !(ch.dataset.f==="all"||it.dataset.cat===ch.dataset.f); });
    });});
  });

  // cart page
  var box=document.getElementById("cart-items");
  if(box){
    var form=document.getElementById("order-form");
    function render(){
      var c=load(); box.innerHTML="";
      if(!c.length){ box.innerHTML='<p>Your cart is empty. <a href="shop.html">Browse the shop</a> to add items.</p>'; document.getElementById("order-panel").hidden=true; return; }
      document.getElementById("order-panel").hidden=false;
      var total=0, unpriced=0;
      c.forEach(function(i,idx){
        var lt=lineTotal(i); if(lt==null) unpriced++; else total+=lt;
        var row=document.createElement("div"); row.className="cartrow";
        row.innerHTML='<div><strong></strong><br><span class="meta"></span></div><div class="qty"><button type="button" aria-label="Decrease quantity">-</button><span></span><button type="button" aria-label="Increase quantity">+</button></div><div><span class="price"></span> <button type="button" class="chip" aria-label="Remove item">Remove</button></div>';
        row.querySelector("strong").textContent=i.name;
        row.querySelector(".meta").textContent=i.tier+(i.price==null?" · price confirmed on WhatsApp":" · "+money(i.price*i.unitQty)+" each");
        row.querySelector(".qty span").textContent=i.qty;
        row.querySelector(".price").textContent=lt==null?"Price TBC":money(lt);
        var b=row.querySelectorAll("button");
        b[0].onclick=function(){ i.qty=Math.max(1,i.qty-1); save(c); render(); };
        b[1].onclick=function(){ i.qty++; save(c); render(); };
        b[2].onclick=function(){ c.splice(idx,1); save(c); render(); };
        box.appendChild(row);
      });
      document.getElementById("cart-total").textContent = (total?money(total):"-")+(unpriced?" + "+unpriced+" item(s) to be priced":"");
    }
    render();
    form.addEventListener("submit",function(e){
      e.preventDefault();
      var c=load(); if(!c.length) return;
      var d=new Date(), ref="MM-"+d.getFullYear()+("0"+(d.getMonth()+1)).slice(-2)+("0"+d.getDate()).slice(-2)+"-"+Math.floor(100+Math.random()*900);
      var lines=c.map(function(i){ var lt=lineTotal(i); return "- "+i.qty+" x "+i.name+" ("+i.tier+") "+(lt==null?"[price to confirm]":money(lt)); });
      var total=c.reduce(function(a,i){var l=lineTotal(i);return a+(l||0);},0);
      var fd=new FormData(form);
      var msg="Hello "+CFG.shopName+", I would like to order.\nOrder ref: "+ref+"\n\n"+lines.join("\n")+"\n\nTotal (priced items): "+(total?money(total):"to be confirmed")+"\nName: "+fd.get("name")+"\nTown / location: "+fd.get("town")+"\nDelivery: "+fd.get("delivery")+"\nPayment: "+fd.get("payment")+(fd.get("notes")?"\nNotes: "+fd.get("notes"):"");
      window.open(waLink(msg),"_blank","noopener");
    });
  }

  // contact form -> WhatsApp
  var cf=document.getElementById("contact-form");
  if(cf) cf.addEventListener("submit",function(e){
    e.preventDefault(); var fd=new FormData(cf);
    var msg="Hello "+CFG.shopName+",\nName: "+fd.get("name")+"\nPhone: "+fd.get("phone")+"\nTown: "+fd.get("town")+"\n\n"+fd.get("message");
    window.open(waLink(msg),"_blank","noopener");
  });
  badge();
})();
