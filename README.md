# Adex Beauty & Care

Produkcja działa na cyber_Folks pod `https://www.adexbeauty.com`. `adexabc.com` pozostaje oddzielną wersją roboczą z `noindex`. Poniższe instrukcje przygotowania opisują także historyczny etap przed przeniesieniem; bieżący stan wdrożenia jest zapisany w raporcie projektu.

Statyczna, dwujęzyczna witryna HTML/CSS/JS. Istniejący GitHub Pages publikuje folder `site/` po zmianie gałęzi `main`.

## Budowanie i sprawdzanie

Wymagany jest Python 3, bez dodatkowych pakietów:

```sh
python3 build/generate.py
python3 build/check_site.py
node --test build/contact.test.mjs
python3 -m http.server 8765 --bind 127.0.0.1 --directory site
```

Treści i szablony: `build/generate.py`. Wspólne style i skrypty: `build/site.css`, `build/site.js`, `build/contact.mjs`. Zmieniaj źródła i ponownie generuj `site/`; nie edytuj wygenerowanych stron osobno. Font Plus Jakarta Sans jest dostarczany lokalnie wraz z licencją OFL w `site/assets/fonts/`.

Rozbudowane treści oferty EN/PL są w `build/offer_content.py`: katalog, pięć kategorii produktów, produkcja, R&D i jakość. Mapa grup fraz i potwierdzone szacunki wyszukiwań są w `docs/seo/keyword-map-2026-12-05.json`; każda liczba ma przypisany rynek i źródło. Frazy bez danych nie otrzymują wymyślonych wolumenów. Aktualizacja produkcyjna obejmuje tylko zmienione pliki HTML, z osobną kopią do przywrócenia; nie publikuje automatycznie wersji roboczej.

## Przygotowanie cyber_Folks bez przełączenia domeny

Domyślne polecenia nadal dotyczą wyłącznie `adexabc.com`. Oddzielny profil produkcyjny używa `build/site.production.json` i zapisuje wynik w ignorowanym katalogu `dist/production`:

```sh
python3 build/generate.py --profile production
python3 build/check_site.py --profile production
```

Opcja `--output /pełna/ścieżka` pozwala przygotować osobne wydanie. Profil produkcyjny nie może nadpisać katalogu `site/`, nie zawiera GitHub CNAME ani nieużywanego filmu. Adres kanoniczny produkcji to `https://www.adexbeauty.com`. Gotowe pliki mają zgodę na indeksowanie oferty i bloga; polityki prywatności i strona 404 pozostają poza indeksem.

`build/production.htaccess` jest kopiowany tylko do wydania produkcyjnego. Zawiera przekierowanie na HTTPS i www, normalizację bezpośrednich adresów index.html, poprawną stronę błędu 404 oraz wyjątek dla walidacji ACME. Stare odnośniki do sekcji strony głównej są zachowane jako kotwice. Te reguły nie działają na publicznej domenie do czasu osobnego uruchomienia wydania.

Pakiet przed przełączeniem należy przechowywać poza `public_html`. Nie wypakowywać do aktywnego katalogu ani nie zmieniać rekordów A/CNAME/MX/NS podczas samych przygotowań. Wystawienie i sprawdzenie ważnego certyfikatu dla domeny głównej i www jest warunkiem uruchomienia. Gdy standardowa walidacja HTTP trafia do starego hostingu, należy uzgodnić walidację DNS lub osobny plan wystawienia certyfikatu, bez wyłączania sprawdzania TLS.

## Blog

Blog znajduje się pod `/blog/` i `/pl/blog/`. Treści, ścieżki oraz daty artykułów są w `build/blog_content.py`. Każdy temat ma wersję EN i PL, opis, sekcje z unikalnymi identyfikatorami, opcjonalne listy, linki do oferty i źródła. Nowy artykuł wymaga obu wersji językowych; generator dodaje strony, hreflang, okruszki, sitemapę i dane BlogPosting. Autorstwo jest przypisane organizacji ADEX, bez fikcyjnej osoby lub deklaracji weryfikacji eksperckiej. Daty należy aktualizować przy publikacji lub faktycznej zmianie treści.

## Tło strony głównej

Obecna strona używa nieruchomego `/assets/hero-poster.webp` (6 602 B). W przebudowie `0aa6a85` odtwarzacz wideo został zastąpiony obrazem. Oryginalny plik `/assets/hero.mp4` (6 317 570 B) pozostał w repozytorium i nie jest obecnie ładowany przez stronę. Wersja sprzed przebudowy odtwarzała film tylko na większych ekranach, z wyłączeniem ograniczonego ruchu i oszczędzania danych. Dodanie bloga nie zmienia tego tła.

## Uzgodniony zakres

- Zachowana domena robocza `adexabc.com`, stylistyka granatowa i istniejące logo.

Oficjalne logo z plików właściciela znajduje się w `build/brand/`. Od 3 grudnia 2026 produkcja używa białego pełnego znaku w nagłówku i stopce oraz zgodnych ikon przeglądarki. Generator kopiuje gotowe krzywe SVG z zachowaniem proporcji; wcześniejszy uproszczony rysunek został zastąpiony.
- Osobne strony produktów, produkcji, R&D, jakości i kontaktu w EN i PL.
- Bez case studies i szczegółów zleceń klientów objętych NDA.
- MOQ, terminy i parametry produkcji ustalane indywidualnie, bez liczników i publicznych tabel.
- Certyfikaty zostaną uzupełnione po audycie; rzeczywiste zdjęcia zakładu zostaną dostarczone później. Obecne ilustracje produktów są opisane jako inspiracje. Nie pokazujemy niepotwierdzonych odznak certyfikacji.

## Kontakt na produkcji

Profil `build/site.production.json` uruchamia `/api/enquiry.php` przez lokalny mechanizm wysyłki PHP na cyber_Folks. Odbiorca i adres nadawcy są na stałe ustawione na `kontakt@adexbeauty.com`; odpowiedź trafia do zweryfikowanego składniowo adresu wpisanego przez klienta. Skrypt nie potrzebuje haseł skrzynek i nie zmienia ustawień poczty. Przyjęcie przez serwer pocztowy wymaga jeszcze osobnego potwierdzenia doręczenia podczas wdrożenia.

Formularz ma token sesji, kontrolę pochodzenia żądania, walidację po stronie serwera, pole antyspamowe oraz limity 5 wiadomości na IP i 50 łącznie w ciągu godziny. Ponowienie tego samego zapytania w sesji zwraca poprzedni numer bez ponownej wysyłki. Treść pozostaje wyłącznie w wiadomości, a techniczny plik limitów z zahaszowanymi adresami IP jest przechowywany poza katalogiem publicznym. Po błędzie formularz zachowuje treść i umożliwia jej skopiowanie. Polityka EN/PL opisuje hosting i niezbędny plik cookie sesji.

Weryfikacja bez prawdziwej wysyłki:

```sh
php -l build/enquiry.php
python3 build/test_enquiry.py
```

Test uruchamia lokalny PHP z atrapą transportu poczty i sprawdza poprawne wiadomości, błędy transportu, wstrzykiwanie nagłówków, sesję, limity i ponowienia. Backend jest kopiowany tylko do wydania produkcyjnego.

## Kontakt na wersji roboczej

W `build/site.config.json` nie ma jeszcze adresu usługi wysyłki formularza. W tej konfiguracji przycisk **Prepare e-mail / Przygotuj e-mail** otwiera szkic w programie pocztowym użytkownika. Wiadomość wysyła użytkownik. Można także skopiować treść lub użyć bezpośredniego linku do `kontakt@adexbeauty.com`. Strona nie zgłasza fikcyjnego powodzenia wysyłki i nie przechowuje zapytań.

Jeśli właściciel poda działający adres usługi formularza, ustaw `form_endpoint` na ten adres HTTPS, uzupełnij politykę prywatności o faktycznego dostawcę i jego warunki przetwarzania danych, a następnie przebuduj i sprawdź doręczenie. Nie zapisuj kluczy API ani haseł w tym pliku. Załączniki są dodawane w programie pocztowym, po ustaleniu zasad poufności.

## Indeksowanie i przyszłe wdrożenie

`base_url` to obecnie `https://adexabc.com`, a `indexable` ma wartość `false`. Strony robocze mają `noindex,follow`; robots.txt pozwala na odczyt tych dyrektyw. Przełącznik języka prowadzi do odpowiednika aktualnej podstrony. Każda strona ma własne canonical, hreflang, metadane i dane Organization/WebPage.

Przy przyszłym, oddzielnie zleconym wdrożeniu na **adexbeauty.com** należy ustawić właściwy `base_url`, zmienić `indexable` na `true`, przebudować stronę i skonfigurować docelowy hosting/DNS oraz wymagane przekierowania. Aktualne zmiany nie dotyczą adexbeauty.com i nie zmieniają jej DNS. Nie dodano identyfikatorów analityki ani weryfikacji Search Console, których właściciel jeszcze nie przekazał.

## Publikacja

Wygenerowany folder `site/` jest jedynym artefaktem publikowanym przez `.github/workflows/pages.yml`. `site/CNAME` pozostaje `adexabc.com`. Workflow wdraża zmiany z `main`; wynik uruchomienia należy sprawdzić przed uznaniem publikacji za zakończoną.


## Pomiar GA4 dla produkcji

Konfiguracja `build/site.production.json` wskazuje usługę GA4 `566973920` i identyfikator `G-7RZF3MT6RP`. Konto firmowe: `biuro@adexbeauty.com`. Kod jest aktywny wyłącznie dla `adexbeauty.com` i `www.adexbeauty.com`, po zgodzie na analitykę. Staging nie otrzymuje metadanych GA4.

`build/analytics.mjs` wczytuje tag Google po zgodzie, filtruje URL i odsyłacz, a po wycofaniu zgody usuwa analityczne cookies i przeładowuje stronę bez tagu. Wybór zgody i cookies analityczne mają maksymalny okres 180 dni. Google Signals i funkcje reklamowe są wyłączone. Polityki prywatności EN/PL opisują pomiar i wycofanie zgody.

Banner EN/PL ma krótką informację o cookies oraz trzy równorzędne przyciski: akceptacja, odrzucenie i ustawienia. Osobne okno ustawień pokazuje cookies niezbędne (zawsze aktywne) oraz statystyczne (opcjonalne, domyślnie wyłączone), z nazwą Google Analytics 4 i dostawcą. Wybór można zmienić w stopce. Pakiet `ADEX-cookie-preferences-2026-12-03.zip` opublikowano na cyber_Folks i porównano wszystkie 35 plików wydania przez HTTPS.

`generate_lead` wywołujemy dopiero po poprawnej odpowiedzi serwera z `ok=true` i prawidłowym numerem zapytania. Ten numer służy wyłącznie do lokalnego ograniczenia duplikatów w danej sesji i nie trafia do GA4. Nie przekazujemy pól kontaktowych ani treści formularza. Zdarzenie zawiera `form_id`, `site_language` i kategorię z zamkniętej listy. Zdarzenie jest oznaczone jako kluczowe w GA4, raz na zdarzenie, bez domyślnej wartości pieniężnej. Pomiar zaawansowany formularzy jest wyłączony.

Weryfikacja logiki: `node --test build/analytics.test.mjs build/contact.test.mjs`. Pomiar wdrożono 3 grudnia 2026 i potwierdzono w GA4: jedna odsłona nowej strony oraz jedna konwersja po technicznym wysłaniu formularza. Google tag wysyła początkową odsłonę z konfiguracji; nie wysyłamy drugiego zdarzenia ręcznego. Stan wdrożenia i archiwum raportów są w `output/analytics-reports/measurement-setup.json` w katalogu projektu nadrzędnego. Końcowy pakiet ADEX-analytics-final-2026-12-03.zip wdrożono na cyber_Folks. Dane techniczne z dnia uruchomienia należy oddzielić od wyników handlowych.
