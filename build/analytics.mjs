const CONSENT_KEY='adex-analytics-consent-v1';
const MAX_AGE=180*24*60*60*1000;
const CATEGORIES=new Set(['sheet','eye','foot','hand','body','other','']);

export function safePageLocation(href){
  const url=new URL(href);
  const clean=new URL(url.origin+url.pathname);
  for(const key of ['utm_source','utm_medium','utm_campaign','utm_content','utm_term','utm_id']){
    const value=url.searchParams.get(key);
    if(value&&/^[a-zA-Z0-9][a-zA-Z0-9 _.-]{0,79}$/.test(value)&&!/[0-9]{7}/.test(value))clean.searchParams.set(key,value);
  }
  return clean.href;
}

export function createAnalytics({id,win,doc,storage,session,now=()=>Date.now()}){
  const enabled=/^G-[A-Z0-9]+$/.test(id||'')&&['www.adexbeauty.com','adexbeauty.com'].includes(win.location.hostname);
  let choice=null;
  let started=false;
  const seen=new Set();
  try{
    const saved=JSON.parse(storage.getItem(CONSENT_KEY));
    if(saved&&['granted','denied'].includes(saved.value)&&Number.isFinite(saved.at)&&saved.at<=now()&&now()-saved.at<MAX_AGE)choice=saved.value;
  }catch{}
  function start(){
    if(!enabled||choice!=='granted'||started)return;
    started=true;
    win['ga-disable-'+id]=false;
    win.dataLayer=win.dataLayer||[];
    win.gtag=function(){win.dataLayer.push(arguments);};
    win.gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    win.gtag('consent','update',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    win.gtag('js',new Date(now()));
    let referrer='';
    try{referrer=new URL(doc.referrer).origin+'/';}catch{}
    // Let the Google tag send the initial view; a second manual event duplicates it.
    win.gtag('config',id,{send_page_view:true,cookie_expires:15552000,allow_google_signals:false,allow_ad_personalization_signals:false,page_location:safePageLocation(win.location.href),page_referrer:referrer,page_title:doc.title});
    const script=doc.createElement('script');
    script.async=true;
    script.src='https://www.googletagmanager.com/gtag/js?id='+id;
    doc.head.append(script);
  }
  function setConsent(value){
    if(!['granted','denied'].includes(value))return;
    choice=value;
    try{storage.setItem(CONSENT_KEY,JSON.stringify({value,at:now()}));}catch{}
    if(value==='granted')start();
    else{
      win['ga-disable-'+id]=true;
      for(const pair of doc.cookie.split(';')){
        const name=pair.split('=')[0].trim();
        if(!/^_ga(?:_|$)/.test(name))continue;
        for(const domain of ['', '; Domain='+win.location.hostname,'; Domain=adexbeauty.com','; Domain=.adexbeauty.com'])doc.cookie=name+'=; Max-Age=0; Path=/'+domain+'; SameSite=Lax; Secure';
      }
      // Reload removes the previously loaded Google library and its listeners.
      if(started)win.location.reload();
    }
  }
  function trackEnquiry(result,{lang,category}={}){
    if(!enabled||choice!=='granted'||!started||result?.ok!==true||!/^ADEX-[0-9]{8}-[0-9]{6}-[A-F0-9]{6}$/.test(result.reference||''))return false;
    const key='adex-measured-'+result.reference;
    if(seen.has(key))return false;
    try{if(session.getItem(key))return false;}catch{}
    seen.add(key);
    try{session.setItem(key,'1');}catch{}
    // Only controlled labels enter Analytics. No form text or enquiry reference.
    win.gtag('event','generate_lead',{form_id:'enquiry',site_language:lang==='pl'?'pl':'en',product_category:CATEGORIES.has(category)?category:'other'});
    return true;
  }
  return {enabled,get choice(){return choice;},start,setConsent,trackEnquiry};
}

export function initAnalytics(){
  const meta=document.querySelector('meta[name="adex-ga4"]');
  let storage,session;
  try{storage=window.localStorage;}catch{storage={getItem:()=>null,setItem:()=>{}};}
  try{session=window.sessionStorage;}catch{session={getItem:()=>null,setItem:()=>{}};}
  const analytics=createAnalytics({id:meta?.content,win:window,doc:document,storage,session});
  if(!analytics.enabled)return analytics;
  const pl=document.documentElement.lang==='pl';
  const panel=document.createElement('section');
  panel.className='consent-panel';
  panel.setAttribute('aria-label',pl?'Ustawienia plików cookie':'Cookie settings');
  panel.innerHTML=pl?'<p><strong>Pliki cookie.</strong> Używamy cookies do działania strony oraz, za Twoją zgodą, do statystyk odwiedzin i zapytań. <a href="/pl/prywatnosc.html">Polityka prywatności</a></p><div class="consent-actions"><button type="button" data-consent="granted">Akceptuję</button><button type="button" data-consent="denied">Odrzucam</button><button type="button" data-consent-settings>Ustawienia</button></div>':'<p><strong>Cookies.</strong> We use cookies to keep this website working and, with your consent, to measure visits and enquiries. <a href="/privacy.html">Privacy policy</a></p><div class="consent-actions"><button type="button" data-consent="granted">Accept</button><button type="button" data-consent="denied">Reject</button><button type="button" data-consent-settings>Settings</button></div>';
  panel.hidden=analytics.choice!==null;
  const preferences=document.createElement('dialog');
  preferences.className='consent-dialog';
  preferences.setAttribute('aria-labelledby','cookie-settings-title');
  preferences.innerHTML=pl?'<div class="consent-dialog-header"><h2 id="cookie-settings-title">Ustawienia plików cookie</h2><button type="button" class="consent-close" aria-label="Zamknij ustawienia">×</button></div><p>Wybierz, na które pliki cookie się zgadzasz. Decyzję możesz zmienić w dowolnej chwili w stopce strony.</p><div class="consent-option"><label><span>Niezbędne — zawsze aktywne</span><input type="checkbox" checked disabled></label><p>Zapewniają działanie i bezpieczeństwo formularza oraz zapamiętanie Twojego wyboru cookies.</p></div><div class="consent-option"><label><span>Statystyczne</span><input type="checkbox" name="analytics-consent"></label><p>Google Analytics 4 (Google Ireland Limited) pomaga mierzyć odwiedziny, źródła ruchu i wysłane zapytania. Nie przesyłamy danych kontaktowych ani treści formularza. Te pliki są opcjonalne i pozostają wyłączone bez Twojej zgody.</p></div><p class="consent-policy"><a href="/pl/prywatnosc.html">Szczegóły w polityce prywatności</a></p><div class="consent-actions"><button type="button" data-save-consent>Zapisz wybór</button><button type="button" data-consent="denied">Odrzuć opcjonalne</button></div>':'<div class="consent-dialog-header"><h2 id="cookie-settings-title">Cookie settings</h2><button type="button" class="consent-close" aria-label="Close cookie settings">×</button></div><p>Choose which cookies you allow. You can change your choice at any time using the settings in the footer.</p><div class="consent-option"><label><span>Necessary — always active</span><input type="checkbox" checked disabled></label><p>These keep the enquiry form working securely and remember your cookie choice.</p></div><div class="consent-option"><label><span>Statistics</span><input type="checkbox" name="analytics-consent"></label><p>Google Analytics 4 (Google Ireland Limited) helps measure visits, traffic sources and sent enquiries. We do not send contact details or form messages. These cookies are optional and stay off without your consent.</p></div><p class="consent-policy"><a href="/privacy.html">Details in our privacy policy</a></p><div class="consent-actions"><button type="button" data-save-consent>Save preferences</button><button type="button" data-consent="denied">Reject optional</button></div>';
  const settings=document.createElement('button');
  settings.type='button';settings.className='cookie-settings';
  settings.textContent=pl?'Ustawienia plików cookie':'Cookie settings';
  const optional=preferences.querySelector('[name="analytics-consent"]');
  const openPreferences=()=>{
    optional.checked=analytics.choice==='granted';
    panel.hidden=true;
    preferences.showModal();
  };
  const choose=value=>{
    analytics.setConsent(value);
    panel.hidden=true;
    if(preferences.open)preferences.close();
    settings.focus({preventScroll:true});
  };
  panel.querySelectorAll('[data-consent]').forEach(button=>button.addEventListener('click',()=>choose(button.dataset.consent)));
  panel.querySelector('[data-consent-settings]').addEventListener('click',openPreferences);
  preferences.querySelector('[data-save-consent]').addEventListener('click',()=>choose(optional.checked?'granted':'denied'));
  preferences.querySelector('[data-consent="denied"]').addEventListener('click',()=>choose('denied'));
  preferences.querySelector('.consent-close').addEventListener('click',()=>preferences.close());
  preferences.addEventListener('close',()=>{panel.hidden=analytics.choice!==null;});
  settings.addEventListener('click',openPreferences);
  document.querySelector('.site-footer .wrap')?.append(settings);
  document.body.append(panel,preferences);
  analytics.start();
  return analytics;
}
