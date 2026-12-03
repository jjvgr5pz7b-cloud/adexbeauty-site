import {test} from 'node:test';
import assert from 'node:assert/strict';
import {createAnalytics,safePageLocation} from './analytics.mjs';

const timestamp=1796309000000;
const consentKey='adex-analytics-consent-v1';
function fixture({saved,host='www.adexbeauty.com'}={}){
  const values=new Map();if(saved)values.set(consentKey,JSON.stringify(saved));
  const storage={getItem:key=>values.get(key),setItem:(key,value)=>values.set(key,value)};
  const scripts=[];const cookies=[];
  const doc={title:'Contact | Adex',referrer:'https://www.google.com/search?q=private%40example.com',head:{append:script=>scripts.push(script)},createElement:()=>({})};
  Object.defineProperty(doc,'cookie',{get:()=> '_ga=abc; _ga_7RZF3MT6RP=abc; PHPSESSID=essential',set:value=>cookies.push(value)});
  const win={location:{hostname:host,href:'https://'+host+'/contact/?email=private%40example.com&category=sheet&utm_source=linkedin&utm_campaign=launch#private',reload:()=>{win.reloaded=true;}}};
  const analytics=createAnalytics({id:'G-7RZF3MT6RP',win,doc,storage,session:storage,now:()=>timestamp});
  const events=()=>Array.from(win.dataLayer||[],args=>Array.from(args));
  return {analytics,win,scripts,cookies,events,values};
}
test('no Google library or events before consent and after rejection',()=>{
  const f=fixture();f.analytics.start();assert.equal(f.scripts.length,0);assert.equal(f.win.dataLayer,undefined);
  f.analytics.setConsent('denied');f.analytics.start();assert.equal(f.scripts.length,0);
  assert.equal(f.analytics.trackEnquiry({ok:true,reference:'ADEX-20261203-160000-ABC123'}),false);
});
test('consent loads one Google library and delegates one initial view with sanitized attribution',()=>{
  const f=fixture();f.analytics.setConsent('granted');f.analytics.start();
  assert.equal(f.scripts.length,1);assert.equal(f.scripts[0].src,'https://www.googletagmanager.com/gtag/js?id=G-7RZF3MT6RP');
  assert.equal(f.events().filter(x=>x[0]==='event'&&x[1]==='page_view').length,0);
  const configs=f.events().filter(x=>x[0]==='config');assert.equal(configs.length,1);
  assert.equal(configs[0][2].page_location,'https://www.adexbeauty.com/contact/?utm_source=linkedin&utm_campaign=launch');
  assert.equal(configs[0][2].page_referrer,'https://www.google.com/');
  assert.equal(JSON.stringify(f.events()).includes('private'),false);
  assert.equal(configs[0][2].send_page_view,true);
});
test('a confirmed enquiry counts once without sending any contact information or reference',()=>{
  const f=fixture();f.analytics.setConsent('granted');const result={ok:true,reference:'ADEX-20261203-160000-ABC123',email:'private@example.com',message:'confidential'};
  assert.equal(f.analytics.trackEnquiry(result,{lang:'pl',category:'sheet',email:'private@example.com'}),true);
  assert.equal(f.analytics.trackEnquiry(result,{lang:'pl',category:'sheet'}),false);
  const leads=f.events().filter(x=>x[1]==='generate_lead');assert.equal(leads.length,1);
  assert.deepEqual(leads[0][2],{form_id:'enquiry',site_language:'pl',product_category:'sheet'});
  assert.equal(JSON.stringify(leads).includes(result.reference),false);
});
test('failed or unconfirmed submissions do not count as leads',()=>{
  const f=fixture();f.analytics.setConsent('granted');
  for(const result of [{ok:false,reference:'ADEX-20261203-160000-ABC123'},{ok:true},{ok:true,reference:'untrusted'}])assert.equal(f.analytics.trackEnquiry(result),false);
  assert.equal(f.events().some(x=>x[1]==='generate_lead'),false);
});
test('duplicate responses stay deduplicated across page loads in the same session',()=>{
  const f=fixture();f.analytics.setConsent('granted');const result={ok:true,reference:'ADEX-20261203-160000-ABC123'};f.analytics.trackEnquiry(result);
  const storage={getItem:key=>f.values.get(key),setItem:(key,value)=>f.values.set(key,value)};
  const other=createAnalytics({id:'G-7RZF3MT6RP',win:f.win,doc:{...{referrer:'',title:'Contact',cookie:'',head:{append:()=>{}},createElement:()=>({})}},storage,session:storage,now:()=>timestamp});
  other.start();assert.equal(other.trackEnquiry(result),false);
});
test('withdrawal removes analytics cookies, leaves the form session alone, and stops the library',()=>{
  const f=fixture();f.analytics.setConsent('granted');f.analytics.setConsent('denied');
  assert.equal(f.win['ga-disable-G-7RZF3MT6RP'],true);assert.equal(f.win.reloaded,true);
  assert.ok(f.cookies.some(x=>x.startsWith('_ga=')));assert.ok(f.cookies.some(x=>x.startsWith('_ga_7RZF3MT6RP=')));
  assert.equal(f.cookies.some(x=>x.startsWith('PHPSESSID=')),false);
});
test('expired or future consent does not start measurement and staging never collects data',()=>{
  for(const at of [timestamp-181*86400000,timestamp+86400000]){const f=fixture({saved:{value:'granted',at}});f.analytics.start();assert.equal(f.scripts.length,0);assert.equal(f.analytics.choice,null);}
  const f=fixture({host:'adexabc.com',saved:{value:'granted',at:timestamp}});f.analytics.start();assert.equal(f.analytics.enabled,false);assert.equal(f.scripts.length,0);
});
test('URL fields reject arbitrary form data, campaign e-mails, phone numbers and fragments',()=>{
  assert.equal(safePageLocation('https://www.adexbeauty.com/?email=x%40example.com&utm_campaign=x%40example.com&utm_term=123456789#secret'),'https://www.adexbeauty.com/');
});
