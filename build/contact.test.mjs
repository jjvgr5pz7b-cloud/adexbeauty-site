import {test} from 'node:test';
import assert from 'node:assert/strict';
import {enquiryMailto,enquiryText,categoryLanguageHref} from './contact.mjs';

test('Polish project text and newlines survive the e-mail handoff without creating extra mail headers',()=>{
  const fields={name:'Anna Żółć',company:'Marka A&B',email:'anna@example.com',category:'Maski w płachcie',message:'Pomysł: pielęgnacja\nDruga linia & ?subject=inny'};
  const url=enquiryMailto('kontakt@adexbeauty.com',fields,'pl');
  const query=new URLSearchParams(url.split('?')[1]);
  assert.equal(query.size,2);
  assert.equal(query.get('body'),enquiryText(fields,'pl'));
  assert.match(query.get('body'),/Anna Żółć/);
  assert.match(query.get('subject'),/Zapytanie/);
  assert.equal(url.split('?')[0],'mailto:kontakt@adexbeauty.com');
});

test('e-mail draft includes the selected product and sender contact details',()=>{
  const fields={name:'Buyer',company:'Brand',email:'buyer@example.com',category:'Sheet masks',message:'A new range'};
  const body=new URLSearchParams(enquiryMailto('kontakt@adexbeauty.com',fields).split('?')[1]).get('body');
  assert.match(body,/Category: Sheet masks/);
  assert.match(body,/E-mail: buyer@example.com/);
  assert.match(body,/Project: A new range/);
});

test('switching EN/PL preserves the selected product category in both directions',()=>{
  const allowed=['','sheet','eye','foot','hand','body','other'];
  const polish=categoryLanguageHref('/pl/kontakt/','foot',allowed,'https://adexabc.com/contact/?category=foot');
  assert.equal(polish,'/pl/kontakt/?category=foot');
  assert.equal(categoryLanguageHref('/contact/','foot',allowed,'https://adexabc.com'+polish),'/contact/?category=foot');
  assert.equal(categoryLanguageHref('/pl/kontakt/','eye',allowed,'https://adexabc.com/contact/'),'/pl/kontakt/?category=eye');
});

test('language links omit invalid categories and personal enquiry parameters',()=>{
  const allowed=['','sheet','eye','foot','hand','body','other'];
  const source='https://adexabc.com/contact/?email=private%40example.com&message=confidential';
  assert.equal(categoryLanguageHref('/pl/kontakt/?email=private%40example.com','foot',allowed,source),'/pl/kontakt/?category=foot');
  assert.equal(categoryLanguageHref('/pl/kontakt/?category=foot','unknown',allowed,source),'/pl/kontakt/');
  assert.equal(categoryLanguageHref('/pl/kontakt/?category=foot','',allowed,source),'/pl/kontakt/');
});
