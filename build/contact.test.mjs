import {test} from 'node:test';
import assert from 'node:assert/strict';
import {enquiryMailto,enquiryText} from './contact.mjs';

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
