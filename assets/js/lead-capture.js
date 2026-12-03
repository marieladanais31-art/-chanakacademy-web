/* Chanak lead capture — separate from all SIS enrollment routes. */
(function(){
'use strict';
if(window.ChanakLeadCapture)return;
window.ChanakLeadCapture=true;
window.addEventListener('chanak:lead-success',function(){dismissedSave();});
var path=location.pathname;
if(/^\/(?:en\/)?(matricula|enrollment)(\/|$)/i.test(path)||location.hostname.indexOf('sis.')===0)return;
var commercialPath=path.replace(/^\/en(?=\/|$)/,'')||'/';
var en=(document.documentElement.lang||'es').indexOf('en')===0;
var program=commercialPath.indexOf('/microschools')===0?'microschool':commercialPath.indexOf('/dual-diploma')===0?'dual':'offcampus';
var label={microschool:'Microschools',dual:'Dual Diploma',offcampus:'Off-Campus K–12'};
var dossier={microschool:'/dossier-iglesias.html',dual:'/assets/dossiers/dossier-dual-diploma.pdf',offcampus:'/assets/dossiers/dossier-off-campus.pdf'};
var clickedDossier=null;
var dismissed=false;
try{dismissed=localStorage.getItem('chanak_lead_popup_closed')==='1'}catch(_){}
var css=document.createElement('style');css.textContent='.clc-overlay{position:fixed;inset:0;z-index:9998;background:#071e32a6;display:flex;align-items:center;justify-content:center;padding:16px}.clc-dialog{position:relative;background:#fff;color:#103548;border-radius:16px;box-shadow:0 20px 70px #0005;padding:28px;width:100%;max-width:500px;max-height:90vh;overflow:auto;font:15px/1.5 system-ui,sans-serif}.clc-dialog h2{color:#103548;font-size:23px;margin:0 30px 12px 0}.clc-dialog p{margin:0 0 16px}.clc-dialog label{display:block;font-weight:600;margin:9px 0}.clc-dialog input:not([type=checkbox]),.clc-dialog select{display:block;box-sizing:border-box;width:100%;padding:11px;border:1px solid #b5cbd6;border-radius:8px;font:inherit}.clc-dialog input[type=checkbox]{margin-right:8px}.clc-dialog .clc-check{font-size:12px;font-weight:400}.clc-dialog button[type=submit]{padding:12px 18px;border:0;border-radius:8px;background:#0e5362;color:white;font:700 15px system-ui;cursor:pointer;width:100%;margin-top:8px}.clc-close{position:absolute;right:13px;top:10px;border:0;background:transparent;color:#103548;font-size:29px;cursor:pointer}.clc-result{margin-top:12px}.clc-result a{display:inline-block;margin:8px 14px 0 0;color:#095b6a;font-weight:700}@media(max-width:600px){.clc-dialog{padding:20px}.clc-dialog h2{font-size:20px}}';document.head.appendChild(css);
function dismissedSave(){try{localStorage.setItem('chanak_lead_popup_closed','1')}catch(_){}dismissed=true;}
function event(name){if(window.ChanakTracking&&window.ChanakTracking.event)window.ChanakTracking.event(name,program);}
function show(reason){
if(document.querySelector('.clc-overlay')||dismissed||document.querySelector('#chanak-tracking-consent'))return false;
var overlay=document.createElement('div');overlay.className='clc-overlay';
var dialog=document.createElement('div');dialog.className='clc-dialog';dialog.setAttribute('role','dialog');dialog.setAttribute('aria-modal','true');dialog.setAttribute('aria-label',en?'Information request':'Solicitud de información');
var close=document.createElement('button');close.type='button';close.className='clc-close';close.setAttribute('aria-label',en?'Close':'Cerrar');close.textContent='×';dialog.appendChild(close);
var heading=document.createElement('h2');heading.textContent=en?'Looking for accredited Christian K–12 education or a Microschool?':'¿Buscas educación cristiana acreditada K–12 o abrir una Microschool?';dialog.appendChild(heading);
var intro=document.createElement('p');intro.textContent=en?'Receive the free information guide. No enrollment commitment.':'Recibe la guía informativa gratuita. Sin compromiso de matrícula.';dialog.appendChild(intro);
var form=document.createElement('form');form.innerHTML='<label>'+(en?'Name':'Nombre')+' *<input name="nombre" autocomplete="name" required maxlength="120"></label><label>Email *<input name="email" type="email" autocomplete="email" required maxlength="200"></label><label>'+(en?'Country / State':'País / Estado')+'<input name="pais" autocomplete="country-name" maxlength="120"></label><label>'+(en?'WhatsApp (optional)':'WhatsApp (opcional)')+'<input name="telefono" type="tel" autocomplete="tel" maxlength="30"></label><label>'+(en?'Interest':'Interés')+'<select name="necesidad"><option value="offcampus">Off-Campus K–12</option><option value="dual">Dual Diploma</option><option value="microschool">Microschools</option></select></label><label class="clc-check"><input type="checkbox" name="privacidad" required> '+(en?'I have read the ':'He leído la ')+'<a href="/privacidad/" target="_blank" rel="noopener">'+(en?'privacy policy':'política de privacidad')+'</a>'+(en?' and request contact about my inquiry.':' y solicito que me contacten sobre mi consulta.')+'</label><label class="clc-check"><input type="checkbox" name="newsletter" value="si"> '+(en?'I also wish to receive educational news and promotions by email (optional).':'Deseo recibir también novedades educativas y promociones por email (opcional).')+'</label><input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-10000px" aria-hidden="true"><button type="submit">'+(en?'Send and receive guide':'Enviar y recibir guía')+'</button><div class="clc-result" aria-live="polite"></div>';
form.elements.necesidad.value=program;dialog.appendChild(form);overlay.appendChild(dialog);document.body.appendChild(overlay);
var old=document.activeElement;function hide(){overlay.remove();dismissedSave();if(old&&old.focus)old.focus()}
close.onclick=hide;overlay.addEventListener('click',function(e){if(e.target===overlay)hide()});overlay.addEventListener('keydown',function(e){if(e.key==='Escape')hide()});
close.focus();
form.addEventListener('submit',async function(e){
e.preventDefault();if(!form.reportValidity()||form.querySelector('button[type=submit]').disabled)return;
var button=form.querySelector('button[type=submit]'),result=form.querySelector('.clc-result'),fd=new FormData(form),need=fd.get('necesidad');
fd.set('producto',need);fd.set('origen','lead_capture:'+location.pathname+':'+reason);fd.set('language',en?'en':'es');fd.set('consentimiento_consulta','si');
button.disabled=true;result.textContent=en?'Sending…':'Enviando…';
try{var r=await fetch('/enviar-formulario.php',{method:'POST',body:fd,headers:{'Accept':'application/json'}});var data=await r.json();if(!r.ok||data.success!==true)throw new Error(data.message||'Error');
var target=data.dossier||dossier[need]||'/dossiers/';if(!/^https?:\/\/|^\//.test(target))target='/dossiers/';
result.replaceChildren();
var ok=document.createElement('p');ok.textContent=en?'Request received. Thank you!':'Solicitud recibida. ¡Gracias!';result.appendChild(ok);
var a=document.createElement('a');a.href=target;a.target='_blank';a.rel='noopener';a.textContent=en?'Download dossier':'Descargar dossier';result.appendChild(a);
if(clickedDossier&&clickedDossier!==target){var a2=document.createElement('a');a2.href=clickedDossier;a2.target='_blank';a2.rel='noopener';a2.textContent=en?'View requested guide':'Ver guía solicitada';result.appendChild(a2)}
form.querySelectorAll('input,select,button').forEach(function(input){input.disabled=true});
window.dispatchEvent(new CustomEvent('chanak:lead-success',{detail:{program:need}}));
}catch(err){button.disabled=false;result.textContent=en?'Could not send. Please retry.':'No se pudo enviar. Inténtalo nuevamente.';}
});
return true;
}
document.addEventListener('DOMContentLoaded',function(){
var anchor=document.querySelector('[href*="dossier"]');
document.querySelectorAll('a').forEach(function(a){var href=a.getAttribute('href')||'',words=(a.textContent||'').trim();
if(/matricula|enroll|sis\.chanakacademy\.org/i.test(href))return;
if(/descargar dossier|download dossier|descargar guía|download guide/i.test(words)&&href&&!href.startsWith('#')){a.addEventListener('click',function(e){if(show('dossier')){e.preventDefault();clickedDossier=a.href;event('dossier_request');}})}
});
if(dismissed||sessionStorage.getItem('chanak_lead_popup_seen')==='1')return;
var timer=setTimeout(function(){if(!dismissed){sessionStorage.setItem('chanak_lead_popup_seen','1');show('timer')}},18000);
document.addEventListener('mouseout',function(e){if(e.clientY<=0&&!e.relatedTarget&&!dismissed){clearTimeout(timer);sessionStorage.setItem('chanak_lead_popup_seen','1');show('exit')}});
});
})();