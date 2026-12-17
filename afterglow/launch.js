/* Network-only Afterglow launcher. No HTML5 Application Cache or offline mode. */
(function () {
  "use strict";
  var TARGET = { hen: "log=1&afterglow=run&payload=hen.bin", goldhen: "log=1&afterglow=run&mode=goldhen" };
  var form = document.getElementById("pick");
  var autoBox = document.getElementById("auto");
  var countEl = document.getElementById("count");
  var STORE_KEY = "afterglow.choice";
  var timer = null;
  var gone = false;
  function picked() { var r=form.querySelector('input[name="payload"]:checked'); return r && TARGET[r.value] ? r.value : "goldhen"; }
  function remember() { try { localStorage.setItem(STORE_KEY, JSON.stringify({payload:picked(),autostart:autoBox.checked})); } catch(e) {} }
  function restore() {
    var saved=null; try { saved=JSON.parse(localStorage.getItem(STORE_KEY)||"null"); } catch(e) {}
    if (!saved) return;
    if (saved.payload && TARGET[saved.payload]) { var r=form.querySelector('input[name="payload"][value="'+saved.payload+'"]'); if(r) r.checked=true; }
    if (typeof saved.autostart === "boolean") autoBox.checked=saved.autostart;
  }
  function go() { if(gone) return; gone=true; if(timer!==null) clearInterval(timer); location.href="jb.html?"+TARGET[picked()]; }
  form.addEventListener("change", remember);
  form.addEventListener("submit", function(e){e.preventDefault();remember();go();});
  restore();
  if (autoBox.checked) {
    var left=5; countEl.textContent="starting in "+left+"s";
    timer=setInterval(function(){left-=1;if(left<=0){go();return;}countEl.textContent="starting in "+left+"s";},1000);
  } else { countEl.textContent="Select payload, then press start."; }
}());
