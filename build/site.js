import {enquiryMailto,enquiryText,categoryLanguageHref} from './contact.mjs';
import {initAnalytics} from './analytics.mjs';
let analytics;
try{analytics=initAnalytics();}catch{/* Analytics must never interrupt the enquiry form. */}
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
  let tokenRequest;
  const loadToken=()=>{
    if(form.dataset.security!=='session')return Promise.resolve('');
    if(!tokenRequest)tokenRequest=fetch(form.dataset.endpoint,{headers:{Accept:'application/json'},credentials:'same-origin',cache:'no-store'})
      .then(async response=>{const data=await response.json();if(!response.ok||!data.ok||!data.token)throw new Error('token');return data.token;})
      .catch(error=>{tokenRequest=undefined;throw error;});
    return tokenRequest;
  };
  form.addEventListener('focusin',()=>{if(form.dataset.endpoint)loadToken().catch(()=>{});},{once:true});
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
      const payload=new FormData(form);
      if(form.dataset.security==='session')payload.set('csrf',await loadToken());
      const response=await fetch(endpoint,{method:'POST',body:payload,headers:{Accept:'application/json'},credentials:'same-origin'});
      const result=await response.json();
      if(!response.ok||result.ok!==true){
        if(result.error==='token')tokenRequest=undefined;
        const error=new Error('delivery');error.status=response.status;throw error;
      }
      try{analytics?.trackEnquiry(result,{lang,category:category.value});}catch{}
      say((pl?'Zapytanie zostało wysłane. Dziękujemy za kontakt.':'Your enquiry has been sent. Thank you for getting in touch.')+(result.reference?` ${pl?'Numer zapytania':'Reference'}: ${result.reference}.`:''));
      form.reset();
      syncLanguageLinks();
    }catch(error){say(error.status===429?(pl?'Wysłano zbyt wiele zapytań. Spróbuj później lub napisz na kontakt@adexbeauty.com.':'Too many enquiries. Please try later or e-mail kontakt@adexbeauty.com.'):(pl?'Nie udało się wysłać zapytania. Spróbuj ponownie albo napisz na kontakt@adexbeauty.com. Treść możesz skopiować.':'The enquiry could not be sent. Try again or e-mail kontakt@adexbeauty.com directly. You can copy your message.'));}
    finally{submit.disabled=false;}
  };
  form.addEventListener('submit',prepareEnquiry);
  if(submit.type==='button')submit.addEventListener('click',prepareEnquiry);
  // Native submission stays disabled until the draft/submit handlers are installed.
  form.querySelector('.form-fields').disabled=false;
}
