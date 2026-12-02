export function enquiryText(fields, lang = 'en') {
  const pl = lang === 'pl';
  const labels = pl ? ['Imię i nazwisko', 'Firma', 'E-mail', 'Kategoria', 'Projekt'] : ['Name', 'Company', 'E-mail', 'Category', 'Project'];
  return ['name','company','email','category','message'].map((key,i) => `${labels[i]}: ${String(fields[key] || '').trim()}`).join('\n\n');
}
export function enquiryMailto(email, fields, lang = 'en') {
  const subject = lang === 'pl' ? 'Zapytanie o produkcję kosmetyków - ADEX' : 'Cosmetics manufacturing enquiry - ADEX';
  return `mailto:${email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(enquiryText(fields,lang))}`;
}
