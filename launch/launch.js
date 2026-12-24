(function(){
'use strict';
var frame=document.getElementById('engine'),status=document.getElementById('status'),details=document.getElementById('details'),fill=document.getElementById('fill');
var last='',monitorTimer=null;
function collect(){
  try{
    var doc=frame.contentDocument||frame.contentWindow.document;
    if(!doc||!doc.body)return;
    var text='';
    var ids=['hdr-st','gostat','status','console','log','diag','output','msg'];
    for(var i=0;i<ids.length;i++){var el=doc.getElementById(ids[i]);if(el){var t=(el.innerText||el.textContent||'').trim();if(t)text+=(text?'\n':'')+t;}}
    if(!text)text=(doc.body.innerText||doc.body.textContent||'').trim();
    if(text&&text!==last){last=text;details.textContent=text.slice(-6000);}
    var bar=doc.getElementById('fill')||doc.getElementById('progress-fill');
    if(bar){var w=bar.style.width;if(w){fill.style.width=w;}}
    var state=doc.getElementById('hdr-st')||doc.getElementById('gostat')||doc.getElementById('status');
    if(state){var st=(state.innerText||state.textContent||'').trim();if(st)status.textContent=st.slice(0,140);}
  }catch(e){status.textContent='Firmware engine is running; status details are not exposed by this route.';}
}
frame.addEventListener('load',function(){status.textContent='Firmware-specific engine page loaded; execution status is being monitored.';collect();if(monitorTimer===null)monitorTimer=setInterval(collect,500);});
frame.addEventListener('error',function(){status.textContent='Could not load the firmware-specific engine page.';details.textContent='Check the route files and host paths.';});
})();