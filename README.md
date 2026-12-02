# Adex Beauty & Care - adexabc.com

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

## Blog

Blog znajduje się pod `/blog/` i `/pl/blog/`. Treści, ścieżki oraz daty artykułów są w `build/blog_content.py`. Każdy temat ma wersję EN i PL, opis, sekcje z unikalnymi identyfikatorami, opcjonalne listy, linki do oferty i źródła. Nowy artykuł wymaga obu wersji językowych; generator dodaje strony, hreflang, okruszki, sitemapę i dane BlogPosting. Autorstwo jest przypisane organizacji ADEX, bez fikcyjnej osoby lub deklaracji weryfikacji eksperckiej. Daty należy aktualizować przy publikacji lub faktycznej zmianie treści.

## Tło strony głównej

Obecna strona używa nieruchomego `/assets/hero-poster.webp` (6 602 B). W przebudowie `0aa6a85` odtwarzacz wideo został zastąpiony obrazem. Oryginalny plik `/assets/hero.mp4` (6 317 570 B) pozostał w repozytorium i nie jest obecnie ładowany przez stronę. Wersja sprzed przebudowy odtwarzała film tylko na większych ekranach, z wyłączeniem ograniczonego ruchu i oszczędzania danych. Dodanie bloga nie zmienia tego tła.

## Uzgodniony zakres

- Zachowana domena robocza `adexabc.com`, stylistyka granatowa i istniejące logo.
- Osobne strony produktów, produkcji, R&D, jakości i kontaktu w EN i PL.
- Bez case studies i szczegółów zleceń klientów objętych NDA.
- MOQ, terminy i parametry produkcji ustalane indywidualnie, bez liczników i publicznych tabel.
- Certyfikaty zostaną uzupełnione po audycie; rzeczywiste zdjęcia zakładu zostaną dostarczone później. Obecne ilustracje produktów są opisane jako inspiracje. Nie pokazujemy niepotwierdzonych odznak certyfikacji.

## Kontakt

W `build/site.config.json` nie ma jeszcze adresu usługi wysyłki formularza. W tej konfiguracji przycisk **Prepare e-mail / Przygotuj e-mail** otwiera szkic w programie pocztowym użytkownika. Wiadomość wysyła użytkownik. Można także skopiować treść lub użyć bezpośredniego linku do `kontakt@adexbeauty.com`. Strona nie zgłasza fikcyjnego powodzenia wysyłki i nie przechowuje zapytań.

Jeśli właściciel poda działający adres usługi formularza, ustaw `form_endpoint` na ten adres HTTPS, uzupełnij politykę prywatności o faktycznego dostawcę i jego warunki przetwarzania danych, a następnie przebuduj i sprawdź doręczenie. Nie zapisuj kluczy API ani haseł w tym pliku. Załączniki są dodawane w programie pocztowym, po ustaleniu zasad poufności.

## Indeksowanie i przyszłe wdrożenie

`base_url` to obecnie `https://adexabc.com`, a `indexable` ma wartość `false`. Strony robocze mają `noindex,follow`; robots.txt pozwala na odczyt tych dyrektyw. Przełącznik języka prowadzi do odpowiednika aktualnej podstrony. Każda strona ma własne canonical, hreflang, metadane i dane Organization/WebPage.

Przy przyszłym, oddzielnie zleconym wdrożeniu na **adexbeauty.com** należy ustawić właściwy `base_url`, zmienić `indexable` na `true`, przebudować stronę i skonfigurować docelowy hosting/DNS oraz wymagane przekierowania. Aktualne zmiany nie dotyczą adexbeauty.com i nie zmieniają jej DNS. Nie dodano identyfikatorów analityki ani weryfikacji Search Console, których właściciel jeszcze nie przekazał.

## Publikacja

Wygenerowany folder `site/` jest jedynym artefaktem publikowanym przez `.github/workflows/pages.yml`. `site/CNAME` pozostaje `adexabc.com`. Workflow wdraża zmiany z `main`; wynik uruchomienia należy sprawdzić przed uznaniem publikacji za zakończoną.
