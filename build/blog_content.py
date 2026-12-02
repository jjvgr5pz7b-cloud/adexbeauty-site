"""Bilingual editorial content. Dates change only when the article is published or revised."""

ARTICLES = {
    'choose_manufacturer': {
        'routes': ('/blog/choosing-cosmetics-manufacturer-europe/', '/pl/blog/jak-wybrac-producenta-kosmetykow-w-europie/'),
        'published': '2026-12-02',
        'modified': '2026-12-02',
        'en': {
            'title': 'How to choose a cosmetics manufacturer in Europe',
            'description': 'A practical guide to choosing a European private label or OEM cosmetics manufacturer: product fit, development, quality, confidentiality and comparing proposals.',
            'category': 'Choosing a manufacturing partner',
            'intro': 'Choosing a private label or OEM cosmetics manufacturer starts with a clear view of your product and the work you need a partner to perform. A useful shortlist connects your brand plans with the supplier’s actual development and manufacturing scope.',
            'sections': [
                {'id': 'define-the-project', 'heading': 'Start with the product and the target market', 'paragraphs': [
                    'Describe the product category, intended user, application and the countries where you plan to sell. Explain whether you are launching a new brand, extending a range or transferring an existing product. These starting points give a manufacturer enough context to assess the fit.',
                    'For example, a sheet mask project involves the serum, the sheet and its packaging as one product. A body lotion raises a different set of formulation, filling and packaging questions. A supplier’s general cosmetics offer is a starting point for checking the specific format you need.'
                ], 'links': [('products', 'Explore ADEX product categories')]},
                {'id': 'verify-the-scope', 'heading': 'Ask where the work takes place and who performs it', 'paragraphs': [
                    'Confirm the location of the manufacturing facility and which stages the proposed partner performs directly. Ask how any external laboratories, packaging suppliers or other partners are involved. A European business address alone does not describe the production route.',
                    'Discuss development, bulk manufacture, filling, packing and delivery separately. Establish who coordinates each stage and who will be your day-to-day contact. A factory visit or a technical conversation can help you understand the proposed scope without requesting another customer’s confidential information.'
                ], 'links': [('manufacturing', 'Discuss manufacturing in Poland')]},
                {'id': 'development-route', 'heading': 'Agree the development route and sample process', 'paragraphs': [
                    'Tell the supplier whether you have a concept, an existing formula or a product you want to transfer. Ask what can be adapted from an available formulation and what would require new development. Terms such as private label and OEM can describe different scopes between suppliers, so record the actual work included.',
                    'Clarify how feedback on samples will be collected, what needs approval and how changes to the formula or packaging affect the next stage. Agree ownership, permitted use and access to the formula and development outputs in the contract. Do not assume that paying for development automatically gives you every right you may need.'
                ], 'links': [('research', 'Explore formulation and development')]},
                {'id': 'quality-and-market', 'heading': 'Clarify quality and market responsibilities', 'paragraphs': [
                    'Ask what quality information the supplier can share, how batches are traced and how deviations or complaints are handled. For any certification discussed during procurement, check the holder, covered site, scope and validity rather than relying on a logo alone.',
                    'For the EU market, clarify arrangements for the Responsible Person, safety assessment, Product Information File and CPNP notification. The European Commission describes these requirements in its cosmetics guidance. CPNP is a notification system; a notification is not a product approval. Agree which tasks are included in the proposal and which remain with your brand or another provider.',
                    'Europe includes markets with different requirements. Define the intended sales countries early and ask for the relevant documentation scope. The location of the factory does not, by itself, settle the requirements for every market.'
                ], 'links': [('quality', 'Explore quality and documentation')], 'references': [
                    ('European Commission: cosmetics legislation', 'https://single-market-economy.ec.europa.eu/sectors/cosmetics/legislation_en'),
                    ('European Commission: Cosmetic Product Notification Portal', 'https://single-market-economy.ec.europa.eu/sectors/cosmetics/cosmetic-product-notification-portal_en')
                ]},
                {'id': 'compare-proposals', 'heading': 'Compare proposals on the same basis', 'paragraphs': [
                    'Give shortlisted manufacturers the same initial brief and ask them to explain assumptions, included work and exclusions. Compare development, packaging, testing, documentation, production and delivery scope together. A price without this context can be difficult to compare.',
                    'Ask how minimum order quantities and the schedule are determined for your product and packaging. Discuss launch priorities, dependencies and reorder plans privately. A useful schedule identifies the decisions and approvals needed before each stage can proceed; production terms should be agreed for the individual project.'
                ]},
                {'id': 'confidentiality', 'heading': 'Protect confidential information from the first exchange', 'paragraphs': [
                    'Begin with a non-confidential outline. Arrange an NDA before sending proprietary formulas, detailed specifications or sensitive commercial material. Agree what information can be shared with external partners and for what purpose.',
                    'A manufacturer may be unable to name private label customers or disclose their projects. You can still assess the proposed cooperation through questions about the workflow, documentation, sample review and your own project. Request information the supplier is entitled to share.'
                ]},
                {'id': 'shortlist-checklist', 'heading': 'A checklist for your first supplier conversation', 'items': [
                    'Does the proposed scope cover our product format and intended market?',
                    'Where will development, manufacture and packing take place?',
                    'Who approves samples, documentation and changes?',
                    'What is included in the proposal, and what needs a separate agreement?',
                    'How will formula rights, confidentiality and communication be handled?',
                    'What information is needed to agree the next step?'
                ], 'paragraphs': ['Use the answers to identify a partner with a clear, agreed route for your project. At ADEX, the starting point can be your idea, a product brief or an existing formula. MOQ, timings and production details are discussed individually.']}
            ],
            'next_label': 'Prepare for the first conversation',
            'next_article': 'product_brief',
        },
        'pl': {
            'title': 'Jak wybrać producenta kosmetyków w Europie?',
            'description': 'Jak wybrać europejskiego producenta kosmetyków private label lub OEM? Sprawdź dopasowanie produktu, rozwój, jakość, poufność i zakres ofert.',
            'category': 'Wybór partnera produkcyjnego',
            'intro': 'Wybór producenta kosmetyków private label lub OEM warto zacząć od określenia produktu i zakresu potrzebnego wsparcia. Dobra lista potencjalnych partnerów łączy plany Twojej marki z rzeczywistym zakresem rozwoju i produkcji oferowanym przez dostawcę.',
            'sections': [
                {'id': 'produkt-i-rynek', 'heading': 'Zacznij od produktu i rynku docelowego', 'paragraphs': [
                    'Opisz kategorię kosmetyku, odbiorcę, sposób stosowania oraz kraje planowanej sprzedaży. Wyjaśnij, czy tworzysz nową markę, rozszerzasz kolekcję, czy przenosisz istniejący produkt. To pozwoli producentowi wstępnie ocenić dopasowanie projektu.',
                    'Przykładowo w masce w płachcie serum, materiał płachty i opakowanie tworzą jeden produkt. Balsam do ciała wymaga omówienia innego zestawu zagadnień dotyczących receptury, napełniania i opakowania. Ogólna oferta produkcji kosmetyków jest punktem wyjścia do sprawdzenia konkretnego formatu.'
                ], 'links': [('products', 'Poznaj kategorie produktów ADEX')]},
                {'id': 'zakres-wspolpracy', 'heading': 'Ustal, gdzie i przez kogo wykonywane są prace', 'paragraphs': [
                    'Potwierdź lokalizację zakładu oraz etapy realizowane bezpośrednio przez proponowanego partnera. Zapytaj o udział zewnętrznych laboratoriów, dostawców opakowań i innych podmiotów. Sam europejski adres firmy nie opisuje drogi produkcyjnej.',
                    'Osobno omów rozwój receptury, produkcję masy, napełnianie, konfekcję i dostawę. Ustal, kto koordynuje poszczególne etapy oraz bieżący kontakt. Wizyta w zakładzie lub rozmowa techniczna może pomóc zrozumieć zakres współpracy bez żądania poufnych informacji innych klientów.'
                ], 'links': [('manufacturing', 'Porozmawiaj o produkcji w Polsce')]},
                {'id': 'rozwoj-i-probki', 'heading': 'Uzgodnij drogę rozwoju i ocenę próbek', 'paragraphs': [
                    'Wyjaśnij, czy dysponujesz pomysłem, gotową recepturą, czy produktem do transferu. Zapytaj, co można oprzeć na dostępnej formulacji, a co wymaga nowego opracowania. Pojęcia private label i OEM bywają używane dla różnych zakresów współpracy, dlatego warto zapisać konkretne zadania.',
                    'Określ sposób zbierania uwag do próbek, potrzebne akceptacje oraz wpływ zmian receptury lub opakowania na kolejny etap. W umowie ustal własność, zasady wykorzystania i dostęp do receptury oraz rezultatów prac rozwojowych. Samo opłacenie rozwoju nie rozstrzyga wszystkich potrzebnych praw.'
                ], 'links': [('research', 'Poznaj rozwój receptur')]},
                {'id': 'jakosc-i-dokumentacja', 'heading': 'Wyjaśnij odpowiedzialność za jakość i rynek', 'paragraphs': [
                    'Zapytaj, jakie informacje dotyczące jakości może udostępnić dostawca, jak zapewnia identyfikowalność partii i jak postępuje w przypadku odchyleń lub reklamacji. Przy omawianiu certyfikacji sprawdź podmiot, zakład, zakres i ważność dokumentu.',
                    'Dla rynku UE wyjaśnij ustalenia dotyczące osoby odpowiedzialnej, oceny bezpieczeństwa, dokumentacji produktu PIF oraz zgłoszenia CPNP. Komisja Europejska opisuje te wymagania w materiałach dotyczących kosmetyków. CPNP jest systemem zgłoszeń; zgłoszenie nie stanowi zatwierdzenia produktu. Ustal, które zadania obejmuje oferta, a które pozostają po stronie marki lub innego usługodawcy.',
                    'Europa obejmuje rynki o różnych wymaganiach. Wskaż kraje planowanej sprzedaży i omów właściwy zakres dokumentacji. Lokalizacja fabryki sama w sobie nie rozstrzyga warunków wprowadzenia kosmetyku na każdy rynek.'
                ], 'links': [('quality', 'Poznaj jakość i dokumentację')], 'references': [
                    ('Komisja Europejska: przepisy dotyczące kosmetyków', 'https://single-market-economy.ec.europa.eu/sectors/cosmetics/legislation_en'),
                    ('Komisja Europejska: portal zgłoszeń CPNP', 'https://single-market-economy.ec.europa.eu/sectors/cosmetics/cosmetic-product-notification-portal_en')
                ]},
                {'id': 'porownanie-ofert', 'heading': 'Porównuj oferty przy tych samych założeniach', 'paragraphs': [
                    'Przekaż wybranym producentom ten sam wstępny brief i poproś o wskazanie założeń, prac objętych ofertą oraz wyłączeń. Porównuj łącznie rozwój, opakowanie, badania, dokumentację, produkcję i dostawę. Sama cena bez tego kontekstu może być trudna do oceny.',
                    'Zapytaj, od czego zależą minimalne zamówienie i harmonogram dla Twojego produktu oraz opakowania. Priorytety premiery, zależności i plany kolejnych zamówień omów indywidualnie. Przydatny harmonogram pokazuje decyzje i akceptacje potrzebne przed kolejnymi etapami; warunki produkcji należy ustalić dla danego projektu.'
                ]},
                {'id': 'poufnosc', 'heading': 'Zadbaj o poufność od pierwszej wymiany informacji', 'paragraphs': [
                    'Zacznij od ogólnego opisu. Uzgodnij NDA przed przekazaniem własnych receptur, szczegółowych specyfikacji i wrażliwych materiałów handlowych. Ustal, jakie informacje mogą trafić do podwykonawców i w jakim celu.',
                    'Producent może nie mieć możliwości ujawnienia marek klientów private label ani szczegółów ich projektów. Współpracę można ocenić przez pytania o proces, dokumentację, ocenę próbek i własny projekt. Proś o informacje, które dostawca ma prawo udostępnić.'
                ]},
                {'id': 'lista-pytan', 'heading': 'Lista pytań na pierwszą rozmowę', 'items': [
                    'Czy proponowany zakres obejmuje nasz format produktu i rynek docelowy?',
                    'Gdzie odbędą się rozwój, produkcja i konfekcja?',
                    'Kto zatwierdza próbki, dokumentację i zmiany?',
                    'Co zawiera oferta, a co wymaga osobnego uzgodnienia?',
                    'Jak ustalimy prawa do receptury, poufność i komunikację?',
                    'Jakie informacje są potrzebne, aby ustalić kolejny krok?'
                ], 'paragraphs': ['Odpowiedzi powinny pomóc wybrać partnera z jasną, uzgodnioną drogą realizacji projektu. W ADEX punktem wyjścia może być pomysł, brief lub istniejąca receptura. MOQ, terminy i szczegóły produkcji omawiamy indywidualnie.']}
            ],
            'next_label': 'Przygotuj się do pierwszej rozmowy',
            'next_article': 'product_brief',
        },
    },
    'product_brief': {
        'routes': ('/blog/cosmetics-product-brief/', '/pl/blog/jak-przygotowac-brief-kosmetyku/'),
        'published': '2026-12-02',
        'modified': '2026-12-02',
        'en': {
            'title': 'How to prepare a cosmetics product brief for a manufacturer',
            'description': 'Prepare a useful cosmetics brief: brand, intended user, product format, formula direction, packaging, market and project priorities. Includes a starting checklist.',
            'category': 'Planning your product',
            'intro': 'A product brief gives your cosmetics manufacturer a shared starting point for development. It can begin as a short outline: what you want to launch, who it is for and what help you need. Open questions are useful when they are clearly identified.',
            'sections': [
                {'id': 'brand-and-user', 'heading': 'Explain the brand, the user and the product’s role', 'paragraphs': [
                    'Introduce your brand and the customer you want to serve. Describe where the product will sit in your range, the sales channels you expect to use and the countries you plan to sell in. Explain the problem or care routine the product should address.',
                    'Use a concrete description such as “a single-use face-care product to extend our existing skincare range”. This gives the development conversation a clearer direction than a broad request for a new cosmetic. Tell the manufacturer which aspects are already decided and which you want to explore.'
                ]},
                {'id': 'format-and-experience', 'heading': 'Describe the format and the intended experience', 'paragraphs': [
                    'State the product category and how it should be used. Describe your priorities for texture, fragrance, application and the experience during and after use. Separate essential requirements from preferences so the team can discuss realistic options.',
                    'For a sheet mask, explain the intended care direction, use occasion and presentation. The serum, sheet and packaging need to be considered together. For a body-care product, the relationship between formula, dispensing and application will lead to different questions.'
                ], 'links': [('sheet', 'Explore private label sheet masks'), ('body', 'Explore body-care products')]},
                {'id': 'formula-and-claims', 'heading': 'Give the formula direction and proposed claims', 'paragraphs': [
                    'Explain whether you want a new formula, an available formulation as a starting point or development of an existing product. List ingredient preferences, exclusions and fragrance requirements where relevant, and explain the reason behind them. Treat these as inputs for technical discussion.',
                    'Record the benefits you would like to communicate separately from approved packaging wording. In the EU, cosmetic claims need adequate, verifiable support under the common criteria in Regulation (EU) No 655/2013. Discuss the evidence needed for proposed claims before finalising artwork.',
                    'A reference product can help explain a texture or application preference. Describe what you value about it and what should be different in your own product. This makes the reference useful for discussion without turning it into an instruction to copy.'
                ], 'links': [('research', 'Discuss formulation and development')], 'references': [
                    ('EU common criteria for cosmetic claims', 'https://eur-lex.europa.eu/eli/reg/2013/655/oj/eng')
                ]},
                {'id': 'packaging-and-market', 'heading': 'Include packaging and the intended sales market', 'paragraphs': [
                    'Describe the packaging concept, dispensing method and whether you already have a packaging supplier or artwork. Identify any presentation requirements that are essential to the brand. Ask which decisions are needed to assess formula and packaging compatibility.',
                    'Name the intended sales countries and packaging languages. Agree who will coordinate the relevant testing, documentation and label review. Packaging artwork should follow the agreed product and market requirements, with responsibilities clear before final approval.'
                ], 'links': [('quality', 'Explore quality and documentation')]},
                {'id': 'commercial-priorities', 'heading': 'Share commercial priorities without fixing unconfirmed terms', 'paragraphs': [
                    'Explain the planned launch, which decisions are time-sensitive and whether the product is part of a larger range. Commercial priorities, indicative demand and any cost expectations can be discussed directly with the manufacturer. State assumptions clearly when plans are still developing.',
                    'Ask the partner to assess feasibility before treating the brief as a commitment. MOQ, lead times and production conditions depend on the product, packaging and agreed scope. They should be confirmed individually as the project takes shape.'
                ]},
                {'id': 'confidential-materials', 'heading': 'Keep the first outline non-confidential', 'paragraphs': [
                    'A first enquiry can describe the concept and the support needed without including a proprietary formula or detailed commercial documents. Arrange an NDA and agree how materials will be handled before sending sensitive information.',
                    'For an existing formula or production transfer, identify that this is the starting point and ask which documents the team will need through the agreed confidential channel. Clarify rights to use the formula and any development outputs as part of the cooperation.'
                ]},
                {'id': 'brief-checklist', 'heading': 'A starting checklist you can copy into your brief', 'items': [
                    'Brand, intended user and role within the range.',
                    'Product category, application and desired experience.',
                    'Sales countries, channels and packaging languages.',
                    'Formula starting point, preferences and essential requirements.',
                    'Proposed benefits and questions about supporting evidence.',
                    'Packaging concept and work already completed.',
                    'Launch priorities and assumptions to discuss privately.',
                    'Support needed, open questions and next approval step.'
                ], 'paragraphs': ['Mark each item as decided, preferred or open for discussion. You can start a conversation with ADEX even when the brief is incomplete. Use the first exchange to agree what information is needed next, and share confidential attachments only after agreeing the appropriate arrangements.']}
            ],
            'next_label': 'Choose the right partner for your brief',
            'next_article': 'choose_manufacturer',
        },
        'pl': {
            'title': 'Jak przygotować brief kosmetyku dla producenta?',
            'description': 'Co powinien zawierać brief kosmetyku? Marka, odbiorca, format, kierunek receptury, opakowanie, rynek i priorytety projektu. Praktyczna lista na początek.',
            'category': 'Planowanie produktu',
            'intro': 'Brief daje producentowi kosmetyków wspólny punkt wyjścia do rozwoju produktu. Na początku wystarczy krótki opis: co chcesz wprowadzić, dla kogo i jakiego wsparcia potrzebujesz. Otwarte pytania też są wartościowe, jeśli wyraźnie je zaznaczysz.',
            'sections': [
                {'id': 'marka-i-odbiorca', 'heading': 'Opisz markę, odbiorcę i rolę produktu', 'paragraphs': [
                    'Przedstaw markę i klienta, do którego kierujesz ofertę. Opisz miejsce kosmetyku w kolekcji, planowane kanały sprzedaży oraz kraje dystrybucji. Wyjaśnij, na jaką potrzebę lub etap pielęgnacji ma odpowiadać produkt.',
                    'Pomocny jest konkretny opis, na przykład „jednorazowy produkt do pielęgnacji twarzy uzupełniający naszą obecną linię”. Pozwala lepiej ukierunkować rozmowę niż samo zapytanie o nowy kosmetyk. Wskaż, które elementy są już ustalone, a które chcesz wspólnie opracować.'
                ]},
                {'id': 'format-i-stosowanie', 'heading': 'Określ format i oczekiwane doświadczenie', 'paragraphs': [
                    'Podaj kategorię kosmetyku i sposób stosowania. Opisz priorytety dotyczące konsystencji, zapachu, aplikacji oraz odczuć podczas użycia i po nim. Oddziel wymagania konieczne od preferencji, aby zespół mógł omówić możliwe rozwiązania.',
                    'Przy masce w płachcie opisz kierunek pielęgnacji, okazję do stosowania oraz prezentację produktu. Serum, materiał płachty i opakowanie trzeba rozpatrywać razem. Przy kosmetyku do ciała zależność między recepturą, dozowaniem i aplikacją będzie prowadzić do innych pytań.'
                ], 'links': [('sheet', 'Poznaj maski w płachcie private label'), ('body', 'Poznaj produkty do pielęgnacji ciała')]},
                {'id': 'receptura-i-deklaracje', 'heading': 'Wskaż kierunek receptury i planowane deklaracje', 'paragraphs': [
                    'Wyjaśnij, czy potrzebujesz nowej receptury, dostępnej formulacji jako punktu wyjścia, czy rozwoju istniejącego produktu. W razie potrzeby wskaż preferowane składniki, wykluczenia i oczekiwania dotyczące zapachu wraz z ich uzasadnieniem. To informacje do omówienia z zespołem technicznym.',
                    'Korzyści, które chcesz komunikować, zapisz osobno od zatwierdzonego tekstu na opakowanie. W UE deklaracje dotyczące kosmetyków wymagają odpowiedniego, możliwego do zweryfikowania uzasadnienia zgodnie z kryteriami rozporządzenia (UE) nr 655/2013. Omów potrzebne dowody przed zatwierdzeniem projektu graficznego.',
                    'Produkt referencyjny może pomóc opisać oczekiwaną konsystencję lub sposób aplikacji. Wskaż, co w nim cenisz i co w Twoim kosmetyku ma wyglądać inaczej. Dzięki temu referencja wyjaśnia kierunek prac i nie staje się poleceniem kopiowania.'
                ], 'links': [('research', 'Porozmawiaj o rozwoju receptury')], 'references': [
                    ('Wspólne kryteria uzasadniania deklaracji kosmetycznych w UE', 'https://eur-lex.europa.eu/eli/reg/2013/655/oj/pol')
                ]},
                {'id': 'opakowanie-i-rynek', 'heading': 'Uwzględnij opakowanie i rynek sprzedaży', 'paragraphs': [
                    'Opisz koncepcję opakowania, sposób dozowania oraz to, czy masz już dostawcę opakowań lub projekt graficzny. Zaznacz elementy prezentacji kluczowe dla marki. Zapytaj, jakie decyzje są potrzebne do oceny zgodności receptury z opakowaniem.',
                    'Wymień kraje sprzedaży i języki na opakowaniach. Uzgodnij, kto będzie koordynował odpowiednie badania, dokumentację i sprawdzenie oznakowania. Projekt graficzny powinien uwzględniać uzgodnione wymagania produktu i rynku, a odpowiedzialność stron musi być jasna przed akceptacją.'
                ], 'links': [('quality', 'Poznaj jakość i dokumentację')]},
                {'id': 'priorytety-projektu', 'heading': 'Przedstaw priorytety bez ustalania niepotwierdzonych warunków', 'paragraphs': [
                    'Opisz planowaną premierę, decyzje wrażliwe na czas oraz powiązanie produktu z szerszą kolekcją. Priorytety handlowe, orientacyjne zapotrzebowanie i oczekiwania kosztowe możesz omówić bezpośrednio z producentem. Jeżeli plany dopiero powstają, wyraźnie zaznacz założenia.',
                    'Poproś partnera o ocenę wykonalności, zanim potraktujesz brief jako zobowiązanie. MOQ, terminy i warunki produkcji zależą od kosmetyku, opakowania i zakresu współpracy. Potwierdza się je indywidualnie w miarę doprecyzowywania projektu.'
                ]},
                {'id': 'materialy-poufne', 'heading': 'Pierwszy opis przygotuj bez materiałów poufnych', 'paragraphs': [
                    'Pierwsze zapytanie może przedstawiać koncepcję i potrzebne wsparcie bez własnej receptury oraz szczegółowych dokumentów handlowych. Przed przesłaniem informacji wrażliwych uzgodnij NDA i sposób postępowania z materiałami.',
                    'Jeżeli punktem wyjścia jest gotowa receptura lub transfer produkcji, zaznacz to i zapytaj, jakie dokumenty będą potrzebne w uzgodnionym kanale poufnym. Prawa do wykorzystania receptury i rezultatów dalszych prac wyjaśnij w ramach ustaleń współpracy.'
                ]},
                {'id': 'lista-do-briefu', 'heading': 'Lista, którą możesz wykorzystać w swoim briefie', 'items': [
                    'Marka, odbiorca i miejsce produktu w kolekcji.',
                    'Kategoria, sposób aplikacji i oczekiwane doświadczenie.',
                    'Kraje, kanały sprzedaży i języki na opakowaniach.',
                    'Punkt wyjścia receptury, preferencje i wymagania konieczne.',
                    'Planowane korzyści i pytania o dowody ich potwierdzenia.',
                    'Koncepcja opakowania i prace już wykonane.',
                    'Priorytety premiery i założenia do rozmowy indywidualnej.',
                    'Potrzebne wsparcie, otwarte pytania i następna akceptacja.'
                ], 'paragraphs': ['Przy każdym punkcie zaznacz, czy jest ustalony, preferowany, czy otwarty do rozmowy. Z ADEX możesz skontaktować się również z niepełnym briefem. W pierwszej wymianie ustalimy, co będzie potrzebne dalej; poufne załączniki prześlij dopiero po uzgodnieniu odpowiednich zasad.']}
            ],
            'next_label': 'Wybierz partnera do swojego projektu',
            'next_article': 'choose_manufacturer',
        },
    },
}
