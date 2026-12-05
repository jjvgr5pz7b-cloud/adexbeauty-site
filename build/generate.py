"""Build the existing bilingual GitHub Pages site using Python's standard library."""
import json
import hashlib
import shutil
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xml_escape
from blog_content import ARTICLES
from offer_content import PRODUCT_DETAILS, SERVICE_DETAILS, CATALOGUE
from settings import load_settings

ROOT = Path(__file__).resolve().parents[1]
CONFIG, SITE, PROFILE = load_settings()
SITE.mkdir(parents=True, exist_ok=True)
if PROFILE == 'production':
    shutil.copytree(ROOT/'site/assets', SITE/'assets', dirs_exist_ok=True, ignore=shutil.ignore_patterns('hero.mp4'))
    shutil.copy2(ROOT/'site/favicon.svg', SITE/'favicon.svg')
    shutil.copy2(ROOT/'build/production.htaccess', SITE/'.htaccess')
    if CONFIG.get('form_security') == 'session':
        (SITE/'api').mkdir(exist_ok=True)
        shutil.copy2(ROOT/'build/enquiry.php', SITE/'api/enquiry.php')
# Production artwork is exported from the supplied vector logo, not redrawn.
(SITE/'assets').mkdir(parents=True, exist_ok=True)
shutil.copy2(ROOT/'build/brand/adex-logo-white.svg', SITE/'assets/adex-logo-white.svg')
shutil.copy2(ROOT/'build/brand/apple-touch-icon.png', SITE/'assets/apple-touch-icon.png')
shutil.copy2(ROOT/'build/brand/favicon.svg', SITE/'favicon.svg')
BASE = CONFIG['base_url'].rstrip('/')
asset_inputs = ['site.css', 'site.js', 'contact.mjs', 'analytics.mjs', 'brand/adex-logo-white.svg', 'brand/favicon.svg', 'brand/apple-touch-icon.png']
if PROFILE == 'production':
    # Refresh cached module responses when production hosting headers change.
    asset_inputs.append('production.htaccess')
ASSET_VERSION = hashlib.sha256(b''.join((ROOT/'build'/name).read_bytes() for name in asset_inputs)).hexdigest()[:12]
ENDPOINT = CONFIG.get('form_endpoint') or ''
if ENDPOINT and (urlparse(ENDPOINT).scheme != 'https' or not urlparse(ENDPOINT).netloc):
    raise ValueError('The form endpoint must be an HTTPS URL.')
ROUTES = {
    'home': ('/', '/pl/'),
    'products': ('/products/', '/pl/produkty/'),
    'sheet': ('/products/sheet-masks/', '/pl/produkty/maski-w-plachcie/'),
    'eye': ('/products/hydrogel-eye-patches/', '/pl/produkty/hydrozelowe-platki-pod-oczy/'),
    'foot': ('/products/foot-masks/', '/pl/produkty/maski-do-stop/'),
    'hand': ('/products/hand-masks/', '/pl/produkty/maski-do-dloni/'),
    'body': ('/products/body-care/', '/pl/produkty/pielegnacja-ciala/'),
    'manufacturing': ('/manufacturing/', '/pl/produkcja/'),
    'research': ('/research-development/', '/pl/badania-i-rozwoj/'),
    'quality': ('/quality-compliance/', '/pl/jakosc-i-dokumentacja/'),
    'contact': ('/contact/', '/pl/kontakt/'),
    'privacy': ('/privacy.html', '/pl/prywatnosc.html'),
    'blog': ('/blog/', '/pl/blog/'),
}
ROUTES.update({key: article['routes'] for key, article in ARTICLES.items()})
LABELS = {
 'en': dict(home='Home', products='Products', manufacturing='Manufacturing', research='R&D', quality='Quality', contact='Contact', privacy='Privacy policy', skip='Skip to content', menu='Menu', language='Language', discuss='Discuss your project', explore='Explore our products', more='Explore this category', related='Explore other categories', product_label='Private label products', inspiration='Product inspiration', enquire='Discuss this product', learn='Learn more', company='Company', product_nav='Product categories', footer='Private label and OEM cosmetics manufacturing. From your idea to the finished product. Poland, European Union.', nda='Ask us about an NDA before sharing formulas or other confidential materials.', individual='MOQ, timelines and production details are agreed individually after discussing your product.'),
 'pl': dict(home='Strona główna', products='Produkty', manufacturing='Produkcja', research='R&D', quality='Jakość', contact='Kontakt', privacy='Polityka prywatności', skip='Przejdź do treści', menu='Menu', language='Język', discuss='Porozmawiajmy o projekcie', explore='Zobacz nasze produkty', more='Poznaj tę kategorię', related='Poznaj inne kategorie', product_label='Produkty pod Twoją marką', inspiration='Inspiracja produktowa', enquire='Zapytaj o ten produkt', learn='Dowiedz się więcej', company='Firma', product_nav='Kategorie produktów', footer='Produkcja kosmetyków private label i OEM. Od Twojego pomysłu do gotowego produktu. Polska, Unia Europejska.', nda='Zapytaj o NDA przed przesłaniem receptur lub innych materiałów poufnych.', individual='MOQ, terminy i szczegóły produkcji ustalamy indywidualnie po omówieniu produktu.'),
}
PRODUCTS = {
 'sheet': {
  'image':'h2.webp',
  'en': dict(name='Sheet masks', title='Private label sheet mask manufacturer in Europe', description='Develop a sheet mask under your brand with a cosmetics manufacturer in Poland. Formulation, packaging and production support for your project.', short='Serum, a sheet format and your brand, brought together in one product.', intro='A sheet mask brings the formula and its application together. We work with you on a product concept that fits your brand, from the direction of the serum to the way the finished mask is presented.', heading='A face-care product built around your idea.', paragraphs=['Your starting point can be a new skincare concept, a formula you already have or an existing product you would like to develop further. We discuss the intended experience and positioning before defining the next steps.', 'The formula, sheet format and packaging are considered together. Our role spans development, preparation for production and the agreed documentation, with the scope defined for your product.'], focus=[('Product direction','Tell us who the mask is for and how it should fit into your range.'),('Formula and format','We discuss the relationship between the serum and the way the mask is used.'),('Presentation','Bring your packaging idea or discuss its development with us.')]),
  'pl': dict(name='Maski w płachcie', title='Producent masek w płachcie private label w Europie', description='Maski w płachcie pod Twoją marką, produkowane w Polsce. Wsparcie w rozwoju receptury, opakowaniu i produkcji kosmetyku.', short='Serum, forma płachty i Twoja marka połączone w jednym produkcie.', intro='Maska w płachcie łączy recepturę ze sposobem aplikacji. Wspólnie rozwijamy koncepcję dopasowaną do Twojej marki: od kierunku serum po sposób prezentacji gotowej maski.', heading='Produkt do pielęgnacji twarzy oparty na Twoim pomyśle.', paragraphs=['Punktem wyjścia może być nowa koncepcja pielęgnacji, własna receptura lub produkt, który chcesz dalej rozwijać. Najpierw rozmawiamy o oczekiwanym doświadczeniu i miejscu produktu w ofercie.', 'Formulację, format płachty i opakowanie rozpatrujemy razem. Wspieramy rozwój, przygotowanie produkcji i ustalony zakres dokumentacji. Szczegóły współpracy dobieramy do produktu.'], focus=[('Kierunek produktu','Opowiedz, dla kogo powstaje maska i jak ma uzupełniać Twoją ofertę.'),('Receptura i forma','Omawiamy powiązanie serum ze sposobem stosowania maski.'),('Prezentacja','Przynieś pomysł na opakowanie lub porozmawiaj z nami o jego opracowaniu.')]),
 },
 'eye': {
  'image':'h1.webp',
  'en': dict(name='Hydrogel eye patches', title='Private label hydrogel eye patches manufacturer in Europe', description='Hydrogel under-eye patches under your brand. Discuss formulation, product development and manufacturing in Poland with Adex Beauty & Care.', short='Hydrogel formats for a focused eye-care step in your skincare range.', intro='Develop hydrogel under-eye patches as part of your skincare range. We discuss the product concept, the formulation direction and its presentation under your brand.', heading='A focused format for your eye-care range.', paragraphs=['An eye-care product needs a coherent brief: the intended user, the experience you want to create and its role in the wider collection. These questions give development a clear direction.', 'We consider the formula and application together, then agree the development and manufacturing scope with you. Packaging and the intended market are part of that conversation.'], focus=[('Your skincare range','Position the product within an existing collection or a new brand concept.'),('Application experience','Discuss your priorities for the way the product is used and feels.'),('Development together','Bring a brief, a formula or a product direction to explore.')]),
  'pl': dict(name='Hydrożelowe płatki pod oczy', title='Producent hydrożelowych płatków pod oczy private label', description='Hydrożelowe płatki pod oczy pod Twoją marką. Porozmawiaj o recepturze, rozwoju produktu i produkcji w Polsce z Adex Beauty & Care.', short='Format hydrożelowy do pielęgnacji okolic oczu w Twojej ofercie.', intro='Rozwijaj hydrożelowe płatki pod oczy jako część swojej linii pielęgnacyjnej. Omawiamy koncepcję produktu, kierunek formulacji i prezentację pod Twoją marką.', heading='Wyraźne miejsce w linii do pielęgnacji okolic oczu.', paragraphs=['Pracę nad produktem rozpoczynamy od spójnego briefu: dla kogo powstaje, jakie doświadczenie ma zapewniać i jaką rolę pełnić w kolekcji. Te odpowiedzi nadają kierunek rozwojowi.', 'Recepturę i sposób aplikacji rozpatrujemy razem. Następnie uzgadniamy zakres prac rozwojowych i produkcji. Częścią rozmowy są również opakowanie oraz rynek docelowy.'], focus=[('Twoja linia pielęgnacyjna','Umieść produkt w istniejącej kolekcji albo w koncepcji nowej marki.'),('Sposób stosowania','Omów priorytety dotyczące aplikacji i odczuć podczas użycia.'),('Wspólny rozwój','Przyjdź z briefem, recepturą lub kierunkiem produktu do omówienia.')]),
 },
 'foot': {
  'image':'t5.webp',
  'en': dict(name='Foot masks & cosmetic socks', title='Private label foot mask and cosmetic sock manufacturer', description='Foot masks and cosmetic socks under your brand, made in Poland. Discuss your foot-care concept with a European cosmetics manufacturer.', short='Cosmetic sock and mask formats for your foot-care collection.', intro='Foot masks and cosmetic socks offer a dedicated format for foot care. We help develop your concept under your brand, considering the formula, application and packaging together.', heading='Foot care with a clear product purpose.', paragraphs=['Your brief may focus on a standalone treatment or on extending an existing foot-care range. We start by understanding the intended use and your brand positioning.', 'The direction of the formulation and the product presentation are agreed as part of development. We then define the manufacturing and documentation scope for the project.'], focus=[('Range development','Create a dedicated product or extend your foot-care collection.'),('Formula direction','Discuss the care experience and intended use with our team.'),('From brief to production','Agree a route from the initial concept to a finished product.')]),
  'pl': dict(name='Maski i skarpetki kosmetyczne do stóp', title='Producent masek i skarpetek kosmetycznych do stóp private label', description='Maski i skarpetki kosmetyczne do stóp pod Twoją marką, produkowane w Polsce. Rozwijaj ofertę z europejskim producentem kosmetyków.', short='Formaty masek i skarpetek kosmetycznych do Twojej linii pielęgnacji stóp.', intro='Maski i skarpetki kosmetyczne to dedykowany format do pielęgnacji stóp. Pomagamy rozwijać produkt pod Twoją marką, łącząc prace nad recepturą, aplikacją i opakowaniem.', heading='Pielęgnacja stóp z określonym celem produktu.', paragraphs=['Brief może dotyczyć pojedynczego zabiegu albo rozszerzenia istniejącej linii do stóp. Zaczynamy od zrozumienia sposobu użycia i pozycjonowania produktu.', 'Kierunek formulacji i prezentację produktu uzgadniamy podczas rozwoju. Następnie określamy zakres produkcji i dokumentacji dla danego projektu.'], focus=[('Rozwój oferty','Stwórz samodzielny produkt lub uzupełnij kolekcję do pielęgnacji stóp.'),('Kierunek receptury','Omów z naszym zespołem oczekiwane doświadczenie i sposób stosowania.'),('Od briefu do produkcji','Ustal drogę od początkowej koncepcji do gotowego produktu.')]),
 },
 'hand': {
  'image':'t6.webp',
  'en': dict(name='Hand masks & cosmetic gloves', title='Private label hand mask and cosmetic glove manufacturer', description='Develop hand masks and cosmetic gloves under your brand with Adex Beauty & Care. Private label cosmetics manufacturing in Poland, EU.', short='Dedicated hand-care formats, developed to fit your brand.', intro='Hand masks and cosmetic gloves bring care into a dedicated application format. We work with you on the product direction and its place within your brand.', heading='A dedicated format for your hand-care collection.', paragraphs=['The starting point can be an existing range you want to extend or a new concept for hand care. Share the intended audience, positioning and application experience with our team.', 'We discuss the formula, format and presentation as one product. Development, manufacturing and documentation responsibilities are then agreed for the project.'], focus=[('Hand-care concept','Define the role of the product in your brand and collection.'),('Formula and application','Explore the connection between formulation and how the product is used.'),('Brand presentation','Discuss the packaging direction and the finished-product experience.')]),
  'pl': dict(name='Maski i rękawiczki kosmetyczne do dłoni', title='Producent masek i rękawiczek kosmetycznych do dłoni', description='Rozwijaj maski i rękawiczki kosmetyczne pod własną marką z Adex Beauty & Care. Produkcja private label w Polsce, w Unii Europejskiej.', short='Dedykowane formaty do pielęgnacji dłoni, dopasowane do Twojej marki.', intro='Maski i rękawiczki kosmetyczne łączą pielęgnację z dedykowaną formą aplikacji. Wspólnie określamy kierunek produktu i jego miejsce w Twojej ofercie.', heading='Osobny format w kolekcji do pielęgnacji dłoni.', paragraphs=['Punktem wyjścia może być istniejąca linia, którą chcesz poszerzyć, lub nowa koncepcja pielęgnacji dłoni. Opowiedz zespołowi o odbiorcach, pozycjonowaniu i oczekiwanym doświadczeniu.', 'Recepturę, format i prezentację omawiamy jako elementy jednego produktu. Zakres rozwoju, produkcji i odpowiedzialności za dokumentację uzgadniamy dla danego projektu.'], focus=[('Koncepcja pielęgnacji','Określ rolę produktu w Twojej marce i kolekcji.'),('Receptura i aplikacja','Omów związek formulacji ze sposobem stosowania produktu.'),('Prezentacja marki','Porozmawiaj o kierunku opakowania i doświadczeniu z gotowym produktem.')]),
 },
 'body': {
  'image':'h3.webp',
  'en': dict(name='Body care', title='Private label body care cosmetics manufacturer in Europe', description='Body care under your brand: discuss lotions, creams and product concepts with Adex Beauty & Care, a cosmetics manufacturer in Poland.', short='Lotions, creams and body-care concepts for your own brand.', intro='Develop body-care cosmetics around your brand and the experience you want to create. We bring formulation, packaging and manufacturing into one conversation.', heading='Your brand, expressed through body care.', paragraphs=['Body-care development starts with the product direction: its place in your range, the intended user and your expectations for the application experience.', 'Bring your own formula, a concept to develop or an existing product to discuss. We agree the development route and consider the formulation alongside packaging and production.'], focus=[('Product direction','Discuss a new lotion, cream or wider body-care concept.'),('Texture and application','Explore how the formula and packaging work together in use.'),('A shared development route','Agree the next steps around your brief and intended market.')]),
  'pl': dict(name='Pielęgnacja ciała', title='Producent kosmetyków do ciała private label w Europie', description='Kosmetyki do ciała pod Twoją marką. Omów balsamy, kremy i koncepcje produktów z Adex Beauty & Care, producentem kosmetyków w Polsce.', short='Balsamy, kremy i koncepcje pielęgnacji ciała pod Twoją marką.', intro='Rozwijaj kosmetyki do ciała wokół swojej marki i doświadczenia, które chcesz stworzyć. Łączymy rozmowę o recepturze, opakowaniu i produkcji.', heading='Twoja marka wyrażona przez pielęgnację ciała.', paragraphs=['Rozwój kosmetyku do ciała zaczynamy od kierunku produktu: miejsca w kolekcji, odbiorcy i oczekiwań wobec sposobu aplikacji.', 'Przynieś własną recepturę, koncepcję do opracowania lub istniejący produkt do omówienia. Wspólnie określamy dalszą drogę i rozpatrujemy formulację razem z opakowaniem oraz produkcją.'], focus=[('Kierunek produktu','Omów nowy balsam, krem lub szerszą koncepcję pielęgnacji ciała.'),('Tekstura i aplikacja','Porozmawiaj o współdziałaniu receptury i opakowania podczas użycia.'),('Wspólna droga rozwoju','Uzgodnij kolejne kroki wokół briefu i rynku docelowego.')]),
 },
}
SERVICE = {
 'manufacturing': {
  'en': dict(title='Cosmetics contract manufacturing in Poland, EU | Adex', description='Cosmetics manufacturing, filling and packing in Poland. Discuss a new product or a production transfer with Adex Beauty & Care.', heading='Cosmetics contract manufacturing in Poland.', intro='A manufacturing partner for your own brand. We connect the development of your cosmetics with filling, packing and preparation of the finished product.', section='A production route built around your product.', paragraphs=['You may be launching a new product, developing a range or considering a transfer of an existing formula. We start with the product and your intended market, then agree the scope of work.', 'Our approach brings formulation, packaging and production into the same discussion. Practical production requirements are reviewed directly with you as the project takes shape.'], cards=[('Contract manufacturing','Discuss manufacturing an existing formula or developing a product together.'),('Filling and packing','Consider the product, its packaging and the finished presentation as one project.'),('Working together','Agree the responsibilities and next steps with the team before production begins.')], panel='Poland, EU', panel_text='Our plant is in Poland. Contact us to discuss your product and a visit to the facility.'),
  'pl': dict(title='Produkcja kontraktowa kosmetyków w Polsce | ADEX', description='Produkcja, napełnianie i konfekcja kosmetyków w Polsce. Omów nowy produkt lub transfer produkcji z Adex Beauty & Care.', heading='Produkcja kontraktowa kosmetyków w Polsce.', intro='Partner produkcyjny dla Twojej marki. Łączymy rozwój kosmetyków z napełnianiem, konfekcją i przygotowaniem gotowego produktu.', section='Droga produkcji dobrana do produktu.', paragraphs=['Możesz wprowadzać nowy produkt, rozwijać linię lub rozważać przeniesienie istniejącej receptury. Zaczynamy od produktu i rynku docelowego, a następnie uzgadniamy zakres prac.', 'O recepturze, opakowaniu i produkcji rozmawiamy wspólnie. Praktyczne wymagania produkcyjne omawiamy bezpośrednio w miarę rozwoju projektu.'], cards=[('Produkcja kontraktowa','Omów produkcję według istniejącej receptury albo wspólny rozwój kosmetyku.'),('Napełnianie i konfekcja','Rozpatruj produkt, opakowanie i prezentację końcową w ramach jednego projektu.'),('Uzgodniona współpraca','Ustal z zespołem odpowiedzialności i kolejne kroki przed rozpoczęciem produkcji.')], panel='Polska, UE', panel_text='Nasz zakład znajduje się w Polsce. Skontaktuj się z nami, aby omówić produkt i wizytę w zakładzie.'),
 },
 'research': {
  'en': dict(title='Cosmetic formulation and product development | Adex', description='In-house cosmetic formulation and development in Poland. Discuss a new formula, a catalogue starting point or your existing product with Adex.', heading='From a product idea to a formula.', intro='Our in-house formulation team works on cosmetics with their application, packaging and intended market in mind.', section='Development starts with the right questions.', paragraphs=['Tell us what you want to launch and the role it should play in your brand. An idea, a product brief or your own formula can be the starting point for our discussion.', 'We consider the formula together with the application and packaging. The development route, sample review and relevant testing scope are agreed for the individual project.'], cards=[('A new formula','Explore a formulation direction built around your concept.'),('A catalogue starting point','Discuss an available formulation as a starting point for your product.'),('Your existing product','Bring an existing formula or product to discuss development or transfer.')], panel='R&D', panel_text='Formulation, application and packaging considered together. Detailed technical discussions can take place under an NDA.'),
  'pl': dict(title='Receptury i rozwój kosmetyków | Adex Beauty & Care', description='Własne laboratorium formulacji w Polsce. Omów nową recepturę, punkt wyjścia z katalogu lub rozwój istniejącego produktu z Adex Beauty & Care.', heading='Od pomysłu na produkt do receptury.', intro='Własny zespół formulacji rozwija kosmetyki z uwzględnieniem aplikacji, opakowania i rynku docelowego.', section='Rozwój zaczyna się od właściwych pytań.', paragraphs=['Opowiedz, co chcesz wprowadzić na rynek i jaką rolę ma pełnić produkt w Twojej marce. Punktem wyjścia do rozmowy może być pomysł, brief albo własna receptura.', 'Formulację rozpatrujemy razem ze sposobem aplikacji i opakowaniem. Ścieżkę rozwoju, akceptację próbek i odpowiedni zakres badań uzgadniamy indywidualnie.'], cards=[('Nowa receptura','Omów kierunek formulacji rozwijanej wokół Twojej koncepcji.'),('Punkt wyjścia z katalogu','Porozmawiaj o dostępnej recepturze jako bazie do rozwoju produktu.'),('Istniejący produkt','Przynieś recepturę lub produkt do omówienia rozwoju albo transferu.')], panel='R&D', panel_text='Receptura, aplikacja i opakowanie rozpatrywane razem. Szczegółowe rozmowy techniczne mogą odbywać się po podpisaniu NDA.'),
 },
 'quality': {
  'en': dict(title='Cosmetics quality and regulatory documentation | Adex', description='Discuss quality control, cosmetic product documentation and regulatory responsibilities for your target market with Adex Beauty & Care.', heading='Quality and documentation, considered together.', intro='A cosmetic product is more than its formula. Quality control, the intended market and the responsibilities for documentation belong in the project from the beginning.', section='An agreed scope for your target market.', paragraphs=['We discuss the documentation and testing relevant to the product, alongside the scope of development and production. Responsibilities are agreed as part of the cooperation.', 'For the EU, the discussion may include the Product Information File, safety assessment and CPNP notification. CPNP is a notification system. For Great Britain, discuss the scope of support for SCPN and Responsible Person requirements with us.'], cards=[('Quality control','Quality is considered throughout the agreed development and production process.'),('Product documentation','The scope of documentation and responsibilities is defined for the product and market.'),('Confidentiality','We respect the confidentiality of private label projects. Ask for an NDA before sharing sensitive materials.')], panel='Your market', panel_text='Tell us where you want to launch. We will discuss the documentation scope and the responsibilities relevant to your project.'),
  'pl': dict(title='Jakość i dokumentacja kosmetyków | Adex Beauty & Care', description='Omów kontrolę jakości, dokumentację produktu kosmetycznego i odpowiedzialności dla rynku docelowego z Adex Beauty & Care.', heading='Jakość i dokumentacja rozpatrywane razem.', intro='Kosmetyk to więcej niż receptura. Kontrola jakości, rynek docelowy i odpowiedzialność za dokumentację są częścią rozmowy od początku projektu.', section='Uzgodniony zakres dla Twojego rynku.', paragraphs=['Dokumentację i badania właściwe dla produktu omawiamy razem z zakresem rozwoju i produkcji. Odpowiedzialności ustalamy w ramach współpracy.', 'Dla UE rozmowa może obejmować dokumentację PIF, ocenę bezpieczeństwa i notyfikację CPNP. CPNP jest systemem zgłoszeń. W przypadku Wielkiej Brytanii omów z nami zakres wsparcia dotyczącego SCPN i wymogów wobec osoby odpowiedzialnej.'], cards=[('Kontrola jakości','Jakość uwzględniamy w uzgodnionym procesie rozwoju i produkcji.'),('Dokumentacja produktu','Zakres dokumentacji i odpowiedzialności określamy dla produktu oraz rynku.'),('Poufność','Szanujemy poufność projektów private label. Poproś o NDA przed przekazaniem materiałów wrażliwych.')], panel='Twój rynek', panel_text='Powiedz, gdzie chcesz wprowadzić produkt. Omówimy zakres dokumentacji i odpowiedzialności dla Twojego projektu.'),
 },
}
HOME = {
 'en': dict(title='Private Label & OEM Cosmetics Manufacturer in Europe | Adex', description='European private label and OEM cosmetics manufacturer in Poland. Explore masks, hydrogel eye patches, hand, foot and body care under your brand.', eyebrow='Cosmetics manufacturing · Poland · European Union', heading='Private label & OEM cosmetics manufacturer <em>in Europe.</em>', intro='Your cosmetics, from idea to shelf. Formulation, packaging, manufacturing and documentation support, brought together around your brand.', benefits=[('Made in Poland','Production in the European Union.'),('In-house R&D','Catalogue starting points or a new formula.'),('Your project','Conditions agreed for your product.'),('Confidentiality','NDA available before sharing details.')], product_head='Beauty, in every form.', product_intro='Explore the product categories we develop and manufacture under your brand.', service_head='One partner. A shared direction.', service_intro='Bring an idea, your own formula or a product to transfer. We will discuss the right route together.', rnd_head='A formula designed for its application.', rnd_intro='The product, its packaging and the way it is used belong in the same conversation. Our formulation team develops them together.', quality_head='A manufacturing partner in Poland.', quality_intro='Discuss your product with the team behind its development and production. Ask about a visit to our facility and the scope of cooperation.', process_head='From first conversation to finished product.', process=[('Your brief','Tell us about the product, your brand and the intended market.'),('Development','Agree a formulation direction and review the product together.'),('Preparation','Discuss packaging, testing and documentation for the project.'),('Production','Manufacturing, filling and packing follow the agreed scope.'),('Delivery','Agree the delivery arrangements for your finished products.')], contact_head='Tell us about your project.', contact_intro='One product, a range or a production transfer. Start with a conversation; you do not need a finished brief.'),
 'pl': dict(title='Producent kosmetyków private label i OEM w Europie | Adex', description='Europejski producent kosmetyków private label i OEM w Polsce. Maski, płatki hydrożelowe oraz pielęgnacja dłoni, stóp i ciała pod Twoją marką.', eyebrow='Produkcja kosmetyków · Polska · Unia Europejska', heading='Producent kosmetyków private label i OEM <em>w Europie.</em>', intro='Twoje kosmetyki, od pomysłu do półki. Receptura, opakowanie, produkcja i wsparcie w dokumentacji połączone wokół Twojej marki.', benefits=[('Produkcja w Polsce','Zakład w Unii Europejskiej.'),('Własne R&D','Baza z katalogu albo nowa receptura.'),('Twój projekt','Warunki ustalane dla produktu.'),('Poufność','NDA przed przekazaniem szczegółów.')], product_head='Kosmetyki w wielu formach.', product_intro='Poznaj kategorie produktów, które rozwijamy i produkujemy pod Twoją marką.', service_head='Jeden partner. Wspólny kierunek.', service_intro='Przynieś pomysł, własną recepturę albo produkt do transferu. Razem omówimy dalszą drogę.', rnd_head='Receptura dopasowana do aplikacji.', rnd_intro='Produkt, opakowanie i sposób użycia są częścią jednej rozmowy. Nasz zespół formulacji rozwija je wspólnie.', quality_head='Partner produkcyjny w Polsce.', quality_intro='Omów produkt z zespołem odpowiedzialnym za rozwój i produkcję. Zapytaj o wizytę w zakładzie i zakres współpracy.', process_head='Od pierwszej rozmowy do gotowego produktu.', process=[('Twój brief','Opowiedz o produkcie, marce i rynku docelowym.'),('Rozwój','Uzgodnij kierunek receptury i wspólnie omów produkt.'),('Przygotowanie','Porozmawiaj o opakowaniu, badaniach i dokumentacji.'),('Produkcja','Produkcja, napełnianie i konfekcja według ustalonego zakresu.'),('Dostawa','Ustal warunki dostawy gotowych produktów.')], contact_head='Opowiedz nam o swoim projekcie.', contact_intro='Jeden produkt, cała linia albo transfer produkcji. Zacznijmy od rozmowy; nie potrzebujesz gotowego briefu.'),
}

for language in LABELS:
    LABELS[language]['blog'] = 'Blog'
    LABELS[language].update({key: article[language]['title'] for key, article in ARTICLES.items()})

SERVICE_LINKS = {
    'en': {'research': 'Explore formulation & development', 'manufacturing': 'Explore manufacturing', 'quality': 'Explore quality & documentation'},
    'pl': {'research': 'Poznaj rozwój receptur', 'manufacturing': 'Poznaj produkcję', 'quality': 'Poznaj jakość i dokumentację'},
}

def e(value): return escape(str(value), quote=True)
def path(key,lang): return ROUTES[key][lang=='pl']
def link(key,lang,label=None,cls='',query='',hidden=False):
    return f'<a href="{path(key,lang)}{e(query)}"'+(' hidden' if hidden else '')+(f' class="{cls}"' if cls else '')+f'>{e(label or LABELS[lang][key])}</a>'
def button(key,lang,label=None,primary=True,query=''):
    return link(key,lang,label,'btn primary' if primary else 'btn',query)
def logo(lang): return f'<a class="logo" href="{path("home",lang)}" aria-label="Adex Beauty &amp; Care"><img src="/assets/adex-logo-white.svg?v={ASSET_VERSION}" width="285" height="148" alt="" aria-hidden="true"></a>'
def nav(key,lang):
    t=LABELS[lang]
    items=''.join(f'<a href="{path(k,lang)}"'+(' aria-current="page"' if k==key or (k=='blog' and key in ARTICLES) else '')+f'>{e(t[k])}</a>' for k in ['products','manufacturing','research','quality','blog','contact'])
    langs=''.join(f'<a href="{path(key,l)}" lang="{l}" hreflang="{l}"'+(' aria-current="true"' if l==lang else '')+f'>{l.upper()}</a>' for l in ['en','pl'])
    return f'''<a class="skip-link" href="#content">{t['skip']}</a><header class="site-header"><div class="wrap header-row">{logo(lang)}<nav class="primary-nav" id="primary-nav" aria-label="{e(t['menu'])}">{items}</nav><div class="lang" role="group" aria-label="{t['language']}">{langs}</div><button class="menu-toggle" aria-label="{t['menu']}" aria-controls="primary-nav" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>{link('contact',lang,t['discuss'],'btn primary header-cta')}</div></header>'''
def footer(lang):
    t=LABELS[lang]
    product_links=''.join(link(k,lang,PRODUCTS[k][lang]['name']) for k in PRODUCTS)
    company_links=''.join(link(k,lang) for k in ['manufacturing','research','quality','blog','contact','privacy'])
    return f'''<footer class="site-footer"><div class="wrap"><div class="footer-grid"><div>{logo(lang)}<p>{e(t['footer'])}</p><p><a href="mailto:{e(CONFIG['email'])}">{e(CONFIG['email'])}</a></p></div><div><p class="footer-label">{t['product_nav']}</p><nav class="footer-links" aria-label="{t['product_nav']}">{product_links}</nav></div><div><p class="footer-label">{t['company']}</p><nav class="footer-links" aria-label="{t['company']}">{company_links}</nav></div></div><div class="legal"><span>© 2026 {e(CONFIG['company'])} · KRS {e(CONFIG['krs'])} · NIP {e(CONFIG['nip'])}</span><a href="{e(CONFIG['linkedin'])}" rel="noopener">LinkedIn</a></div></div></footer>'''
def breadcrumb(key,lang):
    t=LABELS[lang]
    parts=[link('home',lang)]
    if key in PRODUCTS: parts.append(link('products',lang))
    if key in ARTICLES: parts.append(link('blog',lang))
    label=PRODUCTS[key][lang]['name'] if key in PRODUCTS else t[key]
    parts.append(f'<span aria-current="page">{e(label)}</span>')
    return '<div class="wrap"><nav class="breadcrumb" aria-label="'+('Ścieżka strony' if lang=='pl' else 'Breadcrumb')+'">'+''.join(f'<span>{x}</span>' for x in parts)+'</nav></div>'
def cards(items,lang):
    return '<div class="service-grid">'+''.join(f'<article class="card"><h3>{e(title)}</h3><p>{e(text)}</p></article>' for title,text in items)+'</div>'
def product_cards(lang,keys=None):
    t=LABELS[lang]
    return '<div class="product-grid">'+''.join(f'''<a class="product-card" href="{path(k,lang)}"><img src="/assets/{PRODUCTS[k]['image']}" alt="" width="640" height="400" loading="lazy" decoding="async"><div class="card-copy"><h3>{e(PRODUCTS[k][lang]['name'])}</h3><p>{e(PRODUCTS[k][lang]['short'])}</p><span class="card-link">{t['more']}</span></div></a>''' for k in (keys or PRODUCTS))+'</div>'
def callout(lang,category=''):
    t=LABELS[lang];h=HOME[lang]
    return f'''<section class="section" id="contact"><div class="wrap"><div class="callout"><p class="eyebrow">{t['contact']}</p><h2>{e(h['contact_head'])}</h2><p class="lede">{e(h['contact_intro'])}</p><p class="intro">{e(t['individual'])}</p><div class="actions">{button('contact',lang,t['enquire'] if category else t['discuss'],query='?category='+category if category else '')}<a class="text-link" href="mailto:{e(CONFIG['email'])}">{e(CONFIG['email'])}</a></div></div></div></section>'''
def faq(lang, entries=None):
    if entries is None:
        entries=[
      ('Do I need a finished formula?', 'No. Your brief, product idea or existing formula can be the starting point. We will discuss the appropriate development route.'),
      ('How are MOQ and timelines agreed?', LABELS['en']['individual']),
      ('Can we discuss the project confidentially?', LABELS['en']['nda']),
        ] if lang=='en' else [
      ('Czy muszę mieć gotową recepturę?', 'Nie. Punktem wyjścia może być brief, pomysł na produkt albo istniejąca receptura. Wspólnie omówimy odpowiednią drogę rozwoju.'),
      ('Jak ustalamy MOQ i terminy?', LABELS['pl']['individual']),
      ('Czy możemy rozmawiać poufnie?', LABELS['pl']['nda']),
        ]
    title='Before we begin' if lang=='en' else 'Zanim zaczniemy'
    return '<section class="section alt"><div class="wrap"><h2>'+title+'</h2><div class="faq">'+''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in entries)+'</div></div></section>'

def offer_sections(d,lang):
    sections=''.join('<div class="copy"><h2>'+e(title)+'</h2>'+''.join('<p>'+e(p)+'</p>' for p in paragraphs)+'</div>' for title,paragraphs in d['sections'])
    return '<section class="section"><div class="wrap split">'+sections+'</div></section>'

def offer_links(d,lang):
    title='Plan the next step' if lang=='en' else 'Zaplanuj kolejny krok'
    links='<ul class="bullet-list">'+''.join('<li>'+link(key,lang,label)+'</li>' for key,label in d['links'])+'</ul>'
    if 'brief' in d:
        checklist='<div class="copy"><h2>'+e(d['brief_title'])+'</h2><ul class="bullet-list">'+''.join('<li>'+e(item)+'</li>' for item in d['brief'])+'</ul></div>'
        return '<section class="section alt"><div class="wrap split">'+checklist+'<div class="copy"><h2>'+title+'</h2>'+links+'</div></div></section>'
    return '<section class="section"><div class="wrap"><h2>'+title+'</h2>'+links+'</div></section>'

def offer_faq(d,lang):
    conditions=[('How are quantities and timelines agreed?',LABELS[lang]['individual']),('Can we discuss the project confidentially?',LABELS[lang]['nda'])] if lang=='en' else [('Jak ustalamy wielkość zamówienia i termin?',LABELS[lang]['individual']),('Czy możemy rozmawiać poufnie?',LABELS[lang]['nda'])]
    entries=list(d['faq'])
    entries.extend((q,a) for q,a in conditions if a not in [answer for _,answer in entries])
    return faq(lang,entries)
def home(lang):
    h=HOME[lang];t=LABELS[lang]
    benefits=''.join(f'<div class="benefit"><b>{e(a)}</b><span>{e(b)}</span></div>' for a,b in h['benefits'])
    service_cards=''.join(f'<article class="card"><div class="service-mark" aria-hidden="true">{mark}</div><h3>{e(t[k])}</h3><p>{e(SERVICE[k][lang]["intro"])}</p>{link(k,lang,SERVICE_LINKS[lang][k],"text-link")}</article>' for k,mark in [('research','R&D'),('manufacturing','EU'),('quality','QC')])
    steps=''.join(f'<li><h3>{e(title)}</h3><p>{e(text)}</p></li>' for title,text in h['process'])
    return f'''<section class="hero" id="top"><span class="legacy-anchor" id="1" aria-hidden="true"></span><img class="hero-photo" src="/assets/hero-poster.webp" alt="" width="560" height="315" fetchpriority="high"><div class="wrap"><p class="eyebrow">{e(h['eyebrow'])}</p><h1>{h['heading']}</h1><p class="lede">{e(h['intro'])}</p><div class="actions">{button('contact',lang)}{button('products',lang,t['explore'],False)}</div><div class="benefits">{benefits}</div></div></section>
<section class="section" id="products"><span class="legacy-anchor" id="offer" aria-hidden="true"></span><div class="wrap"><div class="section-head"><div><p class="eyebrow">{t['products']}</p><h2>{e(h['product_head'])}</h2></div><p class="intro lede">{e(h['product_intro'])}</p></div>{product_cards(lang)}</div></section>
<section class="section alt" id="what"><span class="legacy-anchor" id="why" aria-hidden="true"></span><div class="wrap"><div class="section-head"><div><p class="eyebrow">{'Our approach' if lang=='en' else 'Nasze podejście'}</p><h2>{e(h['service_head'])}</h2></div><p class="intro lede">{e(h['service_intro'])}</p></div><div class="service-grid">{service_cards}</div></div></section>
<section class="section" id="innov"><div class="wrap split"><div class="brand-panel"><p class="eyebrow">{'Formulation & development' if lang=='en' else 'Receptura i rozwój'}</p><p class="large">R&amp;D</p><p>{e(t['nda'])}</p></div><div class="copy"><p class="eyebrow">{t['research']}</p><h2>{e(h['rnd_head'])}</h2><p class="lede">{e(h['rnd_intro'])}</p><div class="actions">{button('research',lang,SERVICE_LINKS[lang]['research'],False)}</div></div></div></section>
<section class="section alt" id="trust"><span class="legacy-anchor" id="about" aria-hidden="true"></span><span class="legacy-anchor" id="projects" aria-hidden="true"></span><div class="wrap split"><div class="copy"><p class="eyebrow">{'Poland · European Union' if lang=='en' else 'Polska · Unia Europejska'}</p><h2>{e(h['quality_head'])}</h2><p class="lede">{e(h['quality_intro'])}</p><div class="actions">{button('manufacturing',lang,t['manufacturing'],False)}{link('quality',lang,t['quality'],'text-link')}</div></div><div class="brand-panel"><p class="eyebrow">ADEX BEAUTY &amp; CARE</p><p class="large">{'Made in Poland.' if lang=='en' else 'Produkcja w Polsce.'}</p><p>{e(SERVICE['manufacturing'][lang]['panel_text'])}</p></div></div></section>
<section class="section" id="process"><span class="legacy-anchor" id="works" aria-hidden="true"></span><div class="wrap"><p class="eyebrow">{'How we work' if lang=='en' else 'Jak pracujemy'}</p><h2>{e(h['process_head'])}</h2><ol class="process-list">{steps}</ol></div></section>{home_blog(lang)}{callout(lang)}'''

def article_minutes(key,lang):
    d=ARTICLES[key][lang]
    text=' '.join([d['intro']]+[text for section in d['sections'] for text in section.get('paragraphs',[])+section.get('items',[])])
    return max(1,(len(text.split())+219)//220)

def article_date(value,lang):
    d=date.fromisoformat(value)
    months='stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia'.split() if lang=='pl' else 'January February March April May June July August September October November December'.split()
    return f'{d.day} {months[d.month-1]} {d.year}'

def article_cards(lang,heading='h3'):
    result=[]
    for key,article in ARTICLES.items():
        d=article[lang]
        reading=f'{article_minutes(key,lang)} min '+('czytania' if lang=='pl' else 'read')
        result.append(f'''<article class="blog-card"><p class="eyebrow">{e(d['category'])}</p><{heading}>{link(key,lang,d['title'])}</{heading}><p class="blog-excerpt">{e(d['description'])}</p><p class="article-meta"><time datetime="{article['published']}">{article_date(article['published'],lang)}</time><span>{reading}</span></p></article>''')
    return '<div class="blog-grid">'+''.join(result)+'</div>'

def home_blog(lang):
    heading='Before your next product launch.' if lang=='en' else 'Przed premierą Twojego produktu.'
    return f'''<section class="section alt" id="knowledge"><div class="wrap"><div class="section-head"><div><p class="eyebrow">{'Knowledge for beauty brands' if lang=='en' else 'Wiedza dla marek kosmetycznych'}</p><h2>{heading}</h2></div>{link('blog',lang,'Explore the blog' if lang=='en' else 'Przejdź do bloga','text-link')}</div>{article_cards(lang)}</div></section>'''

def blog(lang):
    heading='Plan your next cosmetic product.' if lang=='en' else 'Zaplanuj kolejny produkt kosmetyczny.'
    intro='Practical guides for beauty brands: choosing a manufacturing partner, preparing a brief and starting a private label or OEM project.' if lang=='en' else 'Praktyczne poradniki dla marek kosmetycznych: wybór producenta, przygotowanie briefu i rozpoczęcie projektu private label lub OEM.'
    return f'''<section class="page-hero"><div class="wrap"><p class="eyebrow">Blog</p><h1>{heading}</h1><p class="lede">{intro}</p></div></section><section class="section blog-list"><div class="wrap">{article_cards(lang,'h2')}</div></section>{callout(lang)}'''

def article(key,lang):
    a=ARTICLES[key];d=a[lang];pl=lang=='pl'
    toc=''.join(f'<a href="#{e(s["id"])}">{e(s["heading"])}</a>' for s in d['sections'])
    sections=[]
    for section in d['sections']:
        paragraphs=''.join('<p>'+e(text)+'</p>' for text in section.get('paragraphs',[]))
        items='<ul>'+''.join('<li>'+e(text)+'</li>' for text in section['items'])+'</ul>' if section.get('items') else ''
        links='<div class="article-links">'+''.join(link(target,lang,label,'text-link') for target,label in section.get('links',[]))+'</div>' if section.get('links') else ''
        references='<p class="article-sources">'+('Źródła: ' if pl else 'Sources: ')+ ' · '.join(f'<a href="{e(url)}">{e(label)}</a>' for label,url in section['references'])+'</p>' if section.get('references') else ''
        sections.append(f'<section id="{e(section["id"])}"><h2>{e(section["heading"])}</h2>{paragraphs}{items}{links}{references}</section>')
    next_key=d['next_article'];next_title=ARTICLES[next_key][lang]['title']
    reading=f'{article_minutes(key,lang)} min '+('czytania' if pl else 'read')
    return f'''<article class="editorial"><header class="page-hero article-header"><div class="wrap"><p class="eyebrow">{e(d['category'])}</p><h1>{e(d['title'])}</h1><p class="lede">{e(d['intro'])}</p><p class="article-meta"><span>ADEX Beauty &amp; Care</span><time datetime="{a['published']}">{article_date(a['published'],lang)}</time><span>{reading}</span></p></div></header><div class="reading-wrap"><details class="article-toc"><summary>{'W tym poradniku' if pl else 'In this guide'}</summary><nav aria-label="{'Spis treści artykułu' if pl else 'Article contents'}">{toc}</nav></details><div class="article-body">{''.join(sections)}</div><aside class="article-next"><p class="eyebrow">{e(d['next_label'])}</p><h2>{link(next_key,lang,next_title)}</h2><p>{link('blog',lang,'Wszystkie artykuły' if pl else 'All articles','text-link')}</p></aside></div></article>{callout(lang)}'''
def catalogue(lang):
    t=LABELS[lang];h=HOME[lang];d=CATALOGUE[lang]
    title=d['title']
    return f'''<section class="page-hero"><div class="wrap"><p class="eyebrow">{t['product_label']}</p><h1>{e(title)}</h1><p class="lede">{e(h['product_intro'])}</p><p class="intro">{e(t['individual'])}</p></div></section><section class="section"><div class="wrap"><h2 class="eyebrow">{t['product_nav']}</h2>{product_cards(lang)}</div></section>{offer_sections(d,lang)}{offer_links(d,lang)}{callout(lang)}'''
def product(key,lang):
    t=LABELS[lang];d=PRODUCTS[key][lang];detail=PRODUCT_DETAILS[key][lang]
    return f'''<section class="page-hero with-photo"><div class="wrap"><div><p class="eyebrow">{t['product_label']}</p><h1>{e(d['title'])}</h1><p class="lede">{e(d['intro'])}</p><div class="actions">{button('contact',lang,t['enquire'],query='?category='+key)}</div></div><figure><img src="/assets/{PRODUCTS[key]['image']}" alt="" width="640" height="610" fetchpriority="high"><figcaption>{t['inspiration']}</figcaption></figure></div></section>
<section class="section alt"><div class="wrap split"><div class="copy"><h2>{e(d['heading'])}</h2>{''.join('<p>'+e(x)+'</p>' for x in d['paragraphs'])}</div><div class="callout"><h3>{'Let’s discuss your product.' if lang=='en' else 'Porozmawiajmy o produkcie.'}</h3><p class="intro">{e(t['individual'])}</p><p class="intro">{e(t['nda'])}</p></div></div></section><section class="section"><div class="wrap"><h2 class="eyebrow">{'The starting points' if lang=='en' else 'Punkty wyjścia do rozmowy'}</h2>{cards(d['focus'],lang)}</div></section>{offer_sections(detail,lang)}{offer_links(detail,lang)}{offer_faq(detail,lang)}<section class="section"><div class="wrap"><div class="section-head"><h2>{t['related']}</h2>{link('products',lang,t['products'],'text-link')}</div>{product_cards(lang,[k for k in PRODUCTS if k!=key])}</div></section>{callout(lang,key)}'''
def service(key,lang):
    d=SERVICE[key][lang];t=LABELS[lang];detail=SERVICE_DETAILS[key][lang]
    steps=''
    if detail.get('steps'):
        steps='<section class="section alt"><div class="wrap"><h2>'+e(detail['steps_title'])+'</h2><ol class="process-list">'+''.join('<li><h3>'+e(title)+'</h3><p>'+e(text)+'</p></li>' for title,text in detail['steps'])+'</ol></div></section>'
    return f'''<section class="page-hero"><div class="wrap"><p class="eyebrow">{e(t[key])}</p><h1>{e(d['heading'])}</h1><p class="lede">{e(d['intro'])}</p><div class="actions">{button('contact',lang)}</div></div></section><section class="section alt"><div class="wrap split"><div class="copy"><h2>{e(d['section'])}</h2>{''.join('<p>'+e(x)+'</p>' for x in d['paragraphs'])}</div><div class="brand-panel"><p class="large">{e(d['panel'])}</p><p>{e(d['panel_text'])}</p></div></div></section><section class="section"><div class="wrap"><h2 class="eyebrow">{'Working with ADEX' if lang=='en' else 'Współpraca z ADEX'}</h2>{cards(d['cards'],lang)}</div></section>{offer_sections(detail,lang)}{steps}{offer_faq(detail,lang)}{offer_links(detail,lang)}<!-- Approved certificates and real facility photos can be added here when supplied. -->{callout(lang)}'''

def contact(lang):
    t=LABELS[lang];h=HOME[lang];pl=lang=='pl'
    names=['Imię i nazwisko','Firma','E-mail służbowy','Kategoria produktu','Opowiedz o projekcie'] if pl else ['Name','Company','Business e-mail','Product category','Tell us about the project']
    options='<option value="">'+('Wybierz kategorię (opcjonalnie)' if pl else 'Choose a category (optional)')+'</option>'+''.join(f'<option value="{k}">{e(PRODUCTS[k][lang]["name"])}</option>' for k in PRODUCTS)+f'<option value="other">'+('Inny produkt / cała linia' if pl else 'Another product / a range')+'</option>'
    action=e(ENDPOINT) if ENDPOINT else path('contact',lang)
    if ENDPOINT:
        delivery='Wyślij zapytanie' if pl else 'Send enquiry'
        helper='Zapytanie zostanie przesłane do naszego zespołu. Poufne załączniki prześlij po uzgodnieniu NDA.' if pl else 'Your enquiry will be sent to our team. Share confidential attachments after arranging an NDA.'
    else:
        delivery='Przygotuj e-mail' if pl else 'Prepare e-mail'
        helper='Przygotujemy szkic w Twoim programie pocztowym. Wyślij go tam i dodaj ewentualne załączniki. Możesz również skopiować treść i użyć poczty w przeglądarce.' if pl else 'We will prepare a draft in your e-mail app. Send it there and add any attachments. You can also copy the text and use webmail.'
    return f'''<section class="page-hero"><div class="wrap"><p class="eyebrow">{t['contact']}</p><h1>{e(h['contact_head'])}</h1><p class="lede">{e(h['contact_intro'])}</p></div></section><section class="section"><div class="wrap contact-grid"><div><h2>{'Zacznijmy od rozmowy.' if pl else 'Start a conversation.'}</h2><p class="intro">{e(t['individual'])}</p><form class="form" id="enquiry" action="{action}" method="post" data-endpoint="{e(ENDPOINT)}" data-email="{e(CONFIG['email'])}" data-security="{e(CONFIG.get('form_security', ''))}"><fieldset class="form-fields" disabled><div class="honeypot" aria-hidden="true"><label for="website">Website</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off"></div><input type="hidden" name="lang" value="{lang}"><div class="form-grid"><div class="field"><label for="name">{names[0]}</label><input id="name" name="name" required maxlength="120" autocomplete="name"></div><div class="field"><label for="company">{names[1]}</label><input id="company" name="company" required maxlength="160" autocomplete="organization"></div></div><div class="field"><label for="email">{names[2]}</label><input id="email" name="email" type="email" required maxlength="254" autocomplete="email"></div><div class="field"><label for="category">{names[3]}</label><select id="category" name="category">{options}</select></div><div class="field"><label for="message">{names[4]}</label><textarea id="message" name="message" required rows="6" maxlength="6000"></textarea></div><p class="form-note" id="form-help">{e(helper)}</p><p class="form-note">{e(t['nda'])} {link('privacy',lang)}</p><div class="actions"><button class="btn primary" id="prepare-enquiry" type="{'submit' if ENDPOINT else 'button'}" aria-describedby="form-help">{delivery}</button><button class="btn copy-message" type="button" id="copy-message">{'Skopiuj treść' if pl else 'Copy message'}</button></div><p class="form-status" id="form-status" role="status" aria-live="polite" hidden></p></fieldset><noscript><p class="form-note">{'Napisz bezpośrednio:' if pl else 'E-mail us directly:'} <a href="mailto:{e(CONFIG['email'])}">{e(CONFIG['email'])}</a></p></noscript></form></div><aside class="contact-aside"><h2 class="eyebrow">Adex Beauty &amp; Care</h2><p><a class="contact-email" href="mailto:{e(CONFIG['email'])}">{e(CONFIG['email'])}</a></p><p>{e(CONFIG['company'])}<br>{e(CONFIG['street'])}<br>{e(CONFIG['postal_code'])} {e(CONFIG['locality'])}, {'Polska' if pl else 'Poland'}</p><p>{'Przed przekazaniem poufnych informacji możemy omówić NDA. W pierwszej wiadomości wystarczy ogólny opis produktu.' if pl else 'We can discuss an NDA before you share confidential information. A general product outline is enough for the first message.'}</p><p><a href="{e(CONFIG['linkedin'])}" rel="noopener">LinkedIn</a></p></aside></div></section>'''

def privacy(lang):
    pl=lang=='pl';t=LABELS[lang]
    # Preserve the existing policy's structure and legal bases. Correct factual delivery statements.
    if pl:
        blocks=[('Administrator',f"{CONFIG['company']}, {CONFIG['street']}, {CONFIG['postal_code']} {CONFIG['locality']}, Polska. Kontakt: {CONFIG['email']}."),('Jakie dane przetwarzamy i po co','Przetwarzamy dane przekazane w zapytaniu, takie jak imię i nazwisko, firma, adres e-mail, treść wiadomości i ewentualne załączniki, aby odpowiedzieć na zapytanie, przygotować ofertę, a w razie podjęcia współpracy wykonać umowę. Podstawą prawną są działania podejmowane na Twoje żądanie przed zawarciem umowy (art. 6 ust. 1 lit. b RODO), a w zakresie opartym na zgodzie - art. 6 ust. 1 lit. a RODO.'),('Kontakt przez stronę','Dane wpisane do formularza służą do przygotowania szkicu wiadomości w Twoim programie pocztowym lub skopiowania treści. Zespół ADEX otrzyma wiadomość po jej wysłaniu przez Ciebie. Strona nie zapisuje treści formularza na serwerze i nie używa plików cookie reklamowych ani analitycznych. Fonty są dostarczane z tej samej witryny.'),('Okres przechowywania','Dane z zapytania przechowujemy przez czas potrzebny do udzielenia odpowiedzi, a w razie nawiązania współpracy przez czas jej trwania oraz ustawowe okresy przedawnienia i archiwizacji.'),('Odbiorcy','Dostęp do danych mogą mieć nasi dostawcy IT, poczty i doradcy, wyłącznie w zakresie niezbędnym do świadczenia usług na naszą rzecz. Nie sprzedajemy danych osobowych.'),('Twoje prawa','Masz prawo dostępu do danych, ich sprostowania, usunięcia, ograniczenia przetwarzania, sprzeciwu, przenoszenia danych oraz cofnięcia zgody w zakresie, w jakim przetwarzanie się na niej opiera. Możesz wnieść skargę do Prezesa Urzędu Ochrony Danych Osobowych.'),('Materiały poufne',t['nda'])]
    else:
        blocks=[('Controller',f"{CONFIG['company']}, {CONFIG['street']}, {CONFIG['postal_code']} {CONFIG['locality']}, Poland. Contact: {CONFIG['email']}."),('What data we process and why','We process the information provided in your enquiry, such as your name, company, e-mail address, message and any attachments, to answer the enquiry, prepare an offer and, if cooperation follows, perform the contract. The legal basis is steps taken at your request before entering into a contract (Art. 6(1)(b) GDPR) and, where processing is based on consent, Art. 6(1)(a) GDPR.'),('Contact through the website','Information entered in the form is used to prepare a draft in your e-mail app or copy the text. ADEX receives the message after you send it. This website does not store the form contents on a server and does not use advertising or analytics cookies. Fonts are served from this website.'),('Retention','Enquiry data is kept for the time needed to answer it and, where a business relationship follows, for the duration of that relationship and statutory limitation and record-keeping periods.'),('Recipients','Our IT and e-mail providers and advisers may access the data only to the extent needed to provide their services to us. We do not sell personal data.'),('Your rights','You have the right to access, rectify or erase your data, restrict or object to processing, request portability and withdraw consent where processing is based on it. You may lodge a complaint with the President of the Personal Data Protection Office in Poland.'),('Confidential materials',t['nda'])]
    if CONFIG.get('form_security') == 'session':
        blocks[2]=('Kontakt przez stronę' if pl else 'Contact through the website', 'Po naciśnięciu „Wyślij zapytanie” dane formularza są przesyłane do ADEX przez hosting cyber_Folks i pocztę elektroniczną na adres '+CONFIG['email']+'. Formularz nie zapisuje treści zapytania w osobnej bazie danych. Używa niezbędnego pliku cookie sesji do zabezpieczenia wysyłki oraz technicznych danych ograniczających spam. Nie używamy plików cookie reklamowych ani analitycznych. Fonty są dostarczane z tej samej witryny.' if pl else 'When you select “Send enquiry”, your form data is sent to ADEX through cyber_Folks hosting and e-mail to '+CONFIG['email']+'. The form does not store your enquiry in a separate database. It uses an essential session cookie to secure submissions and technical data to limit spam. We do not use advertising or analytics cookies. Fonts are served from this website.')
    elif ENDPOINT:
        blocks[2]=('Kontakt przez stronę' if pl else 'Contact through the website', 'Zapytanie jest przesyłane do skonfigurowanej usługi obsługi formularza i do zespołu ADEX. W sprawie informacji o dostawcy napisz na '+CONFIG['email']+'.' if pl else 'The enquiry is sent through the configured form-delivery service to the ADEX team. Contact '+CONFIG['email']+' for information about the provider.')
    if CONFIG.get('ga4_measurement_id') and PROFILE=='production':
        blocks[2]=(blocks[2][0],blocks[2][1].replace('Nie używamy plików cookie reklamowych ani analitycznych.','Nie używamy plików cookie reklamowych.').replace('We do not use advertising or analytics cookies.','We do not use advertising cookies.'))
        analytics_pl='Po Twojej zgodzie korzystamy z Google Analytics 4 (Google Ireland Limited), aby analizować odwiedziny, źródła ruchu, strony i skutecznie wysłane zapytania. Nie wysyłamy do Google imienia, adresu e-mail, firmy ani treści formularza. Wysłanie zapytania oznacza potwierdzony odbiór przez serwer, a nie zawarcie umowy. Przed zgodą i po odmowie tag Google nie jest wczytywany. Pliki analityczne _ga i _ga_* mogą działać do 180 dni, a wybór zgody przechowujemy lokalnie do 180 dni. Możesz odmówić lub wycofać zgodę przez „Ustawienia plików cookie” w stopce. Odmowa nie blokuje formularza. Google przetwarza dane zgodnie z zasadami Analytics, w tym z wykorzystaniem infrastruktury poza Europejskim Obszarem Gospodarczym. Informacje o Google i przetwarzaniu danych: https://policies.google.com/technologies/partner-sites oraz https://business.safety.google/adsprocessorterms/.'
        analytics_en='With your consent, we use Google Analytics 4 (Google Ireland Limited) to analyse visits, traffic sources, pages and successfully sent enquiries. We do not send your name, e-mail address, company or form message to Google. A sent enquiry event means the server confirmed receipt, not that a contract was concluded. The Google tag does not load before consent or after rejection. Analytics cookies _ga and _ga_* may last up to 180 days, and your consent choice is stored locally for up to 180 days. You can decline or withdraw consent using “Cookie settings” in the footer. Declining does not block the contact form. Google processes data under its Analytics terms, including infrastructure outside the European Economic Area. Information about Google and data processing: https://policies.google.com/technologies/partner-sites and https://business.safety.google/adsprocessorterms/.'
        blocks.insert(3,('Analityka i pliki cookie' if pl else 'Analytics and cookies',analytics_pl if pl else analytics_en))
    def policy_text(value):
        text=e(value)
        references=[('https://policies.google.com/technologies/partner-sites','Informacje o Google' if pl else 'How Google uses information'),('https://business.safety.google/adsprocessorterms/','Zasady przetwarzania danych Google' if pl else 'Google data processing terms')]
        for url,label in references:
            text=text.replace(url,f'<a href="{url}" rel="noopener">{label}</a>')
        return text
    return '<section class="section"><div class="wrap prose"><h1>'+t['privacy']+'</h1>'+''.join(f'<h2>{e(a)}</h2><p>{policy_text(b)}</p>' for a,b in blocks)+'<p class="form-note">'+(('Aktualizacja: 3 grudnia 2026' if pl else 'Updated: 3 December 2026') if ENDPOINT else ('Aktualizacja: 2 grudnia 2026' if pl else 'Updated: 2 December 2026'))+'</p></div></section>'

def structured(key,lang,title):
    address={'@type':'PostalAddress','streetAddress':CONFIG['street'],'addressLocality':CONFIG['locality'],'postalCode':CONFIG['postal_code'],'addressCountry':'PL'}
    organization={'@type':'Organization','@id':BASE+'/#organization','name':CONFIG['company'],'url':BASE+'/','logo':BASE+'/assets/apple-touch-icon.png','email':CONFIG['email'],'address':address,'sameAs':[CONFIG['linkedin']]}
    page={'@type':'WebPage','@id':BASE+path(key,lang)+'#webpage','url':BASE+path(key,lang),'name':title,'inLanguage':lang,'about':{'@id':BASE+'/#organization'}}
    graph=[organization,page]
    if key=='blog':
        page['@type']='CollectionPage'
        page['mainEntity']={'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'url':BASE+path(k,lang),'name':a[lang]['title']} for i,(k,a) in enumerate(ARTICLES.items())]}
    if key in ARTICLES:
        a=ARTICLES[key];d=a[lang]
        page['mainEntity']={'@id':BASE+path(key,lang)+'#article'}
        graph.append({'@type':'BlogPosting','@id':BASE+path(key,lang)+'#article','url':BASE+path(key,lang),'headline':d['title'],'description':d['description'],'inLanguage':lang,'datePublished':a['published'],'dateModified':a['modified'],'author':{'@id':organization['@id']},'publisher':{'@id':organization['@id']},'mainEntityOfPage':{'@id':page['@id']},'articleSection':d['category']})
    if key!='home':
        keys=['home']+(['products'] if key in PRODUCTS else ['blog'] if key in ARTICLES else [])+[key]
        graph.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':PRODUCTS[k][lang]['name'] if k in PRODUCTS else LABELS[lang][k],'item':BASE+path(k,lang)} for i,k in enumerate(keys)]})
    return json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<','\\u003c')
def document(key,lang,title,description,content):
    url=BASE+path(key,lang);t=LABELS[lang]
    robots='index,follow' if CONFIG['indexable'] and key!='privacy' else 'noindex,follow'
    alternate=''.join(f'<link rel="alternate" hreflang="{l}" href="{BASE+path(key,l)}">' for l in ['en','pl'])+f'<link rel="alternate" hreflang="x-default" href="{BASE+path(key,"en")}">'
    mobile=link('contact',lang,t['discuss'],'btn primary mobile-contact',hidden=True) if key not in ['contact','blog'] and key not in ARTICLES else ''
    preload='<link rel="preload" as="image" href="/assets/hero-poster.webp">' if key=='home' else ''
    og_type='article' if key in ARTICLES else 'website'
    analytics_meta=f'<meta name="adex-ga4" content="{e(CONFIG["ga4_measurement_id"])}">' if CONFIG.get('ga4_measurement_id') and PROFILE=='production' else ''
    article_meta=f'<meta property="article:published_time" content="{ARTICLES[key]["published"]}"><meta property="article:modified_time" content="{ARTICLES[key]["modified"]}">' if key in ARTICLES else ''
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(description)}"><meta name="robots" content="{robots}"><link rel="canonical" href="{url}">{alternate}<meta property="og:type" content="{og_type}">{article_meta}<meta property="og:site_name" content="Adex Beauty &amp; Care"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{'pl_PL' if lang=='pl' else 'en_GB'}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0b1e2c"><link rel="icon" href="/assets/apple-touch-icon.png?v=abc-20261204" type="image/png" sizes="180x180"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v={ASSET_VERSION}"><link rel="stylesheet" href="/assets/site.css?v={ASSET_VERSION}"><noscript><style>.primary-nav{{display:flex!important}}.menu-toggle{{display:none!important}}.form-fields{{display:none}}</style></noscript>{preload}{analytics_meta}<script type="application/ld+json">{structured(key,lang,title)}</script><script type="module" src="/assets/site.js?v={ASSET_VERSION}"></script></head><body{' class="contact-page"' if key=='contact' else ''}>{nav(key,lang)}<main id="content">{breadcrumb(key,lang) if key!='home' else ''}{content}</main>{footer(lang)}{mobile}</body></html>'''
def write(key,lang,html):
    route=path(key,lang).lstrip('/')
    target=SITE/(route+'index.html' if route.endswith('/') or not route else route)
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(html,encoding='utf-8')

for lang in ['en','pl']:
    for key in ROUTES:
        if key=='home':
            d=HOME[lang]; title=d['title'];description=d['description'];content=home(lang)
        elif key=='products':
            title=CATALOGUE[lang]['title']+' | Adex'
            description=CATALOGUE[lang]['description'];content=catalogue(lang)
        elif key in PRODUCTS:
            d=PRODUCTS[key][lang];title=d['title']+' | Adex';description=d['description'];content=product(key,lang)
        elif key in SERVICE:
            d=SERVICE[key][lang];title=d['title'];description=d['description'];content=service(key,lang)
        elif key=='contact':
            title='Discuss your cosmetics manufacturing project | Adex' if lang=='en' else 'Kontakt w sprawie produkcji kosmetyków | Adex'
            description=HOME[lang]['contact_intro'];content=contact(lang)
        elif key=='blog':
            title='Private label cosmetics blog for beauty brands | Adex' if lang=='en' else 'Blog o produkcji kosmetyków dla marek | Adex'
            description='Practical guides to choosing a European cosmetics manufacturer and preparing your private label or OEM product brief.' if lang=='en' else 'Poradniki dla marek: wybór europejskiego producenta kosmetyków i przygotowanie briefu produktu private label lub OEM.'
            content=blog(lang)
        elif key in ARTICLES:
            d=ARTICLES[key][lang];title=d['title']+' | Adex';description=d['description'];content=article(key,lang)
        else:
            title=LABELS[lang]['privacy']+' | Adex Beauty & Care';description=LABELS[lang]['privacy'];content=privacy(lang)
        write(key,lang,document(key,lang,title,description,content))

for filename in ['site.css','site.js','contact.mjs','analytics.mjs']:
    source=(ROOT/'build'/filename).read_text()
    if filename=='site.js':
        for module in ['contact.mjs','analytics.mjs']:
            source=source.replace(f"from './{module}'",f"from './{module}?v={ASSET_VERSION}'")
    (SITE/'assets'/filename).write_text(source,encoding='utf-8')
if PROFILE == 'staging':
    (SITE/'CNAME').write_text(urlparse(BASE).netloc+'\n')
(SITE/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
urls=[BASE+path(key,lang) for key in ROUTES if key!='privacy' for lang in ['en','pl']]
(SITE/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{xml_escape(u)}</loc></url>\n' for u in urls)+'</urlset>\n')
(SITE/'404.html').write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Page not found | Adex Beauty &amp; Care</title><link rel="stylesheet" href="/assets/site.css"><link rel="icon" href="/assets/apple-touch-icon.png?v=abc-20261204" type="image/png" sizes="180x180"></head><body><main class="wrap section"><p class="eyebrow">Adex Beauty &amp; Care</p><h1>Page not found.</h1><p class="intro">The page may have moved. Choose your language to continue.</p><div class="actions"><a class="btn primary" href="/">English homepage</a><a class="btn" href="/pl/">Polska strona główna</a></div></main></body></html>''')
print(f'Built {len(ROUTES)*2+1} HTML pages for {BASE}; indexable={CONFIG["indexable"]}; contact={"form" if ENDPOINT else "e-mail draft"}')
