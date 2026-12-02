import {enquiryMailto,enquiryText} from './contact.mjs';
document.documentElement.classList.add('js');
const header=document.querySelector('.site-header');
const menu=document.querySelector('.menu-toggle');
function closeMenu(){header.dataset.open='false';menu?.setAttribute('aria-expanded','false');}
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';header.dataset.open=String(open);menu.setAttribute('aria-expanded',String(open));});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu?.getAttribute('aria-expanded')==='true'){closeMenu();menu.focus();}});
document.querySelectorAll('.primary-nav a').forEach(a=>a.addEventListener('click',closeMenu));
const form=document.querySelector('#enquiry');
if(form){
  const lang=document.documentElement.lang;
  const pl=lang==='pl';
  const category=form.querySelector('[name=category]');
  const requested=new URLSearchParams(location.search).get('category');
  if(requested&&Array.from(category.options).some(o=>o.value===requested))category.value=requested;
  const status=document.querySelector('#form-status');
  const copy=document.querySelector('#copy-message');
  const say=text=>{status.hidden=false;status.textContent=text;};
  const fields=()=>{const result=Object.fromEntries(new FormData(form));result.category=category.selectedOptions[0]?.textContent||'';return result;};
  const submit=form.querySelector('[type=submit]');
  copy.addEventListener('click',async()=>{
    if(!form.reportValidity())return;
    try{await navigator.clipboard.writeText(enquiryText(fields(),lang));say(pl?'Treść została skopiowana. Wklej ją do wiadomości do kontakt@adexbeauty.com.':'Message copied. Paste it into an e-mail to kontakt@adexbeauty.com.');}
    catch{say(pl?'Skopiuj treść z pól formularza i napisz na kontakt@adexbeauty.com.':'Copy the text from the form and e-mail kontakt@adexbeauty.com.');}
  });
  form.addEventListener('submit',async e=>{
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
    }catch{say(pl?'Nie udało się wysłać zapytania. Napisz bezpośrednio na kontakt@adexbeauty.com lub skopiuj treść wiadomości.':'The enquiry could not be sent. E-mail kontakt@adexbeauty.com directly or copy your message.');}
    finally{submit.disabled=false;}
  });
}
