import {enquiryMailto,enquiryText,categoryLanguageHref} from './contact.mjs?v=36077217d797';
const header=document.querySelector('.site-header');
const menu=document.querySelector('.menu-toggle');
const floatingContact=document.querySelector('.mobile-contact');
const firstContact=document.querySelector('.hero .actions .btn.primary')||document.querySelector('.page-hero .actions .btn.primary')||document.querySelector('.page-hero')||document.querySelector('main h1');
const inlineContact=Array.from(document.querySelectorAll('.callout .actions .btn.primary'));
const footer=document.querySelector('.site-footer');
function updateFloatingContact(){
  if(!floatingContact)return;
  const top=header?.getBoundingClientRect().bottom||0;
  const passed=firstContact&&firstContact.getBoundingClientRect().bottom<=top;
  const anotherContactVisible=inlineContact.some(a=>{const r=a.getBoundingClientRect();return r.top<innerHeight&&r.bottom>top;});
  const footerVisible=footer&&footer.getBoundingClientRect().top<innerHeight;
  floatingContact.hidden=!(innerWidth<=800&&passed&&header.dataset.open!=='true'&&!anotherContactVisible&&!footerVisible);
}
function closeMenu(){header.dataset.open='false';menu?.setAttribute('aria-expanded','false');updateFloatingContact();}
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';header.dataset.open=String(open);menu.setAttribute('aria-expanded',String(open));updateFloatingContact();});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu?.getAttribute('aria-expanded')==='true'){closeMenu();menu.focus();}});
document.querySelectorAll('.primary-nav a').forEach(a=>a.addEventListener('click',closeMenu));
if(floatingContact){
  let queued=false;
  const scheduleContact=()=>{if(queued)return;queued=true;requestAnimationFrame(()=>{queued=false;updateFloatingContact();});};
  window.addEventListener('scroll',scheduleContact,{passive:true});
  window.addEventListener('resize',scheduleContact,{passive:true});
  window.addEventListener('pageshow',updateFloatingContact);
  updateFloatingContact();
}
const form=document.querySelector('#enquiry');
if(form){
  const lang=document.documentElement.lang;
  const pl=lang==='pl';
  const category=form.querySelector('[name=category]');
  const requested=new URLSearchParams(location.search).get('category');
  if(requested&&Array.from(category.options).some(o=>o.value===requested))category.value=requested;
  const languageLinks=Array.from(document.querySelectorAll('.lang a'));
  const allowedCategories=Array.from(category.options).map(o=>o.value);
  const syncLanguageLinks=()=>languageLinks.forEach(a=>a.setAttribute('href',categoryLanguageHref(a.getAttribute('href'),category.value,allowedCategories,location.href)));
  category.addEventListener('change',syncLanguageLinks);
  window.addEventListener('pageshow',syncLanguageLinks);
  syncLanguageLinks();
  const status=document.querySelector('#form-status');
  const copy=document.querySelector('#copy-message');
  const say=text=>{status.hidden=false;status.textContent=text;};
  const fields=()=>{const result=Object.fromEntries(new FormData(form));result.category=category.selectedOptions[0]?.textContent||'';return result;};
  const submit=form.querySelector('#prepare-enquiry');
  copy.addEventListener('click',async()=>{
    if(!form.reportValidity())return;
    try{await navigator.clipboard.writeText(enquiryText(fields(),lang));say(pl?'Treść została skopiowana. Wklej ją do wiadomości do kontakt@adexbeauty.com.':'Message copied. Paste it into an e-mail to kontakt@adexbeauty.com.');}
    catch{say(pl?'Skopiuj treść z pól formularza i napisz na kontakt@adexbeauty.com.':'Copy the text from the form and e-mail kontakt@adexbeauty.com.');}
  });
  const prepareEnquiry=async e=>{
    e.preventDefault();
    if(!form.reportValidity()||form.elements.website.value)return;
    const endpoint=form.dataset.endpoint;
    if(!endpoint){
      location.href=enquiryMailto(form.dataset.email,fields(),lang);
      say(pl?'Otwieramy szkic w Twoim programie pocztowym. Wyślij wiadomość w tym programie. Możesz też skopiować treść i użyć poczty w przeglądarce.':'Opening a draft in your e-mail app. Send the message there. You can also copy the text and use webmail.');
      return;
    }
    submit.disabled=true;
    say(pl?'Wysyłanie wiadomości…':'Sending your enquiry…');
    try{
      const response=await fetch(endpoint,{method:'POST',body:new FormData(form),headers:{Accept:'application/json'}});
      if(!response.ok)throw new Error('delivery');
      say(pl?'Zapytanie zostało wysłane. Dziękujemy za kontakt.':'Your enquiry has been sent. Thank you for getting in touch.');
      form.reset();
      syncLanguageLinks();
    }catch{say(pl?'Nie udało się wysłać zapytania. Napisz bezpośrednio na kontakt@adexbeauty.com lub skopiuj treść wiadomości.':'The enquiry could not be sent. E-mail kontakt@adexbeauty.com directly or copy your message.');}
    finally{submit.disabled=false;}
  };
  form.addEventListener('submit',prepareEnquiry);
  if(submit.type==='button')submit.addEventListener('click',prepareEnquiry);
  // Native submission stays disabled until the draft/submit handlers are installed.
  form.querySelector('.form-fields').disabled=false;
}
