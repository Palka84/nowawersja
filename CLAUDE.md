# Fly4Smile – zasady dla planów leczenia

## Obowiązujący cennik Esnan
- Cennik Esnan z 19.06.2026 obowiązuje, dopóki Paulina go nie zmieni.
- Pliki: `cennik/Esnan_cennik_2026-06-19.pdf` (oryginał) i `cennik/Esnan_cennik_2026-06-19.csv` (te same dane w tabeli).
- Ceny wyjściowe to zawsze ceny promocyjne w EUR (kolumna `cena_promocyjna_eur`). Liczysz od nich kalkulacje, podajesz je w planach i od nich liczysz obniżki (np. −10% z 200 na 180 EUR).
- Cen regularnych używaj tylko w podsumowaniu rabatu. W ramce rabatu kwoty muszą się zgadzać z tabelą płatności (cena po zniżce = suma „na miejscu”), ale w tekście nie piszemy o transferach. Wzór: „Cena regularna według cennika kliniki: X EUR · zniżka ok. 30% (Y EUR) · cena po zniżce: Z EUR”.
- Jeśli zabiegu nie ma w cenniku, nie zgaduj ceny. Zapytaj.

Najczęściej używane ceny promocyjne (EUR):

| Zabieg | Cena |
|---|---|
| Korona cyrkonowa Amann Girrbach lub Ivoclar (własny ząb) | 200 |
| Korona cyrkonowa na implancie | 242 |
| Leczenie kanałowe jednokanałowe / trzonowce | 149 / 166 |
| Licówka Laminate Veneer / korona porcelanowa Empress (Empress Veneer) | 421 |
| Licówka kompozytowa | 149 |
| Implant Medentika / Straumann | 421 / 849 |
| Podniesienie zatoki / szerokie | 718 / 973 |
| Stała praca tymczasowa (1 łuk) / tymczasowa korona na implancie | 421 / 55 |
| Ekstrakcja / ekstrakcja chirurgiczna (Extraction-2) | 30 / 149 |
| Surgical Extraction (osobna pozycja w cenniku) | 336 |

Terminologia kliniki (wg Pauliny): Empress Veneer = pełna korona porcelanowa (Empress), Laminate Veneer = licówka (tylko przednia część zęba). Obie po 421 EUR. Zapis kliniki „laminate/empress veneers” = licówki, a tam gdzie potrzeba (np. most) korony Empress. W ofertach pisz „korona porcelanowa Empress” i „licówka porcelanowa Laminate Veneer”.

## Koordynator
- Domyślnie koordynator jest zawsze polskojęzyczny. Anglojęzycznego liczymy tylko wtedy, gdy Paulina wyraźnie powie, że u danego pacjenta jest anglojęzyczny.
- Koordynator anglojęzyczny = 0 EUR za koordynatora (zaliczka = sam hotel). W ofercie piszemy „opieka anglojęzycznego koordynatora”, a w nocie o zaliczce tylko „Zaliczka obejmuje zakwaterowanie…”.
- Koordynator turecko- lub anglojęzyczny (np. pacjent pochodzenia tureckiego) = 0 EUR. W JSON ustaw `"koordynator_jezyk": "turecko- lub anglojęzycznego"`: generator wpisze „opieka turecko- lub anglojęzycznego koordynatora”, a w nocie o zaliczce tylko zakwaterowanie.
- Polskojęzyczny: 300 EUR, gdy płatność w klinice za wizytę > 2500 EUR, w przeciwnym razie 200 EUR, chyba że Paulina poda inaczej.

## Nazewnictwo
Zawsze pisz „korony cyrkonowe Amann Girrbach lub Ivoclar”, także w podsumowaniach i tabelach.
Wyjaśnienie dla pacjentów (wg Pauliny): klinika dysponuje materiałami Amann Girrbach i Ivoclar. Zapis „lub” zostawia wybór, bo w zależności od rodzaju pracy są ograniczenia: najpierw laboratorium określa, które materiały można zastosować, a jeśli możliwe są oba, wybiera pacjent.

10-letnia gwarancja dotyczy tylko koron Amann Girrbach; korony Ivoclar mają 5 lat gwarancji kliniki – zawsze to zaznaczaj, gdy oferta lub odpowiedź mówi o gwarancji i o wyborze materiału.
Warunki gwarancji Esnan (PL tłumaczenie Fly4Smile, stan 21.11.2026; oryginał esnandentalclinics.com/warranty-conditions): leczenie kanałowe i wypełnienia – 2 lata; prace tymczasowe oraz rekonstrukcje kości / sinus lift jako samodzielne zabiegi – bez gwarancji; implanty Straumann/Medentika – dożywotnio producent; przeloty, hotel i transfery nie są objęte gwarancją; kontrola u dentysty min. raz na 12 mies. (może być w kraju pacjenta); zgłoszenia najpierw do Fly4Smile, potem dział jakości Esnan (quality@esnan.com.tr); potwierdzenie 2 dni robocze, wstępna ocena 10 dni roboczych, odwołanie 30 dni. Nie pisz „na wszystkie prace 10 lat”.
Gwarancja na korony: pisz tylko „Korony cyrkonowe Amann Girrbach: 10 lat gwarancji producenta”. Nie pisz „Zolid”, „certyfikat oryginalności”, norm (EN ISO, MDR) ani „wyprodukowane w Austrii”.

Kości: nigdy nie pisz „przeszczep kości”. Pisz „rekonstrukcja kości”, np. „Podniesienie zatoki z rekonstrukcją kości” (Sinus Lifting & Bone Grafting) i „Rekonstrukcja kości (augmentacja)” (Augmentation (Bone Grafting)).

Możliwy sinus lift („Sinus lifting (possibility)”, „S?” na RTG): nie wliczaj do kwot. W „Ważnych informacjach” napisz, że możliwe jest podniesienie zatoki z rekonstrukcją kości, koszt dodatkowy 718 EUR za stronę, doliczany tylko po potwierdzeniu przez lekarza po badaniu i diagnostyce na miejscu.

## Notatki kliniki
- Każdą notatkę z oferty kliniki (np. „** If the patient know implant brand, we can use them and add abutment price”) zawsze przenoś do oferty, przetłumaczoną, w „Ważnych informacjach”. Nie decyduj sam, że jakaś notatka nie dotyczy pacjenta – jeśli masz wątpliwość, zapytaj Paulinę.

## Numery zębów
W ofercie zawsze wypisuj numery zębów (FDI): w opisie planu (wstęp) i przy każdej pozycji zakresu leczenia (implanty, korony, mosty, prace tymczasowe). Numery ustalaj ze schematu i RTG kliniki.

## Ekstrakcje
- Ekstrakcje przy implantach: jeśli zęby usuwa się tylko w miejscach, gdzie wstawiamy implanty i robimy pracę, klinika nie liczy za te ekstrakcje. Nie pytaj o nie i nie zgłaszaj ich braku w wycenie jako problemu. Płatne są tylko ekstrakcje w innych miejscach (wtedy są w wycenie kliniki).

## Długość pobytu
- Pierwsza wizyta z implantacją: domyślnie zawsze „5 dni / 4 noce” (hotel 4 noce), nawet gdy klinika poda 4 dni / 3 noce – pacjenci chcą odpocząć.
- Dotyczy to KAŻDEJ wizyty (także samych koron): gdy klinika poda 4 dni / 3 noce, w ofercie zawsze 5 dni / 4 noce (hotel 4 noce), chyba że Paulina powie inaczej.
- Jeśli klinika planuje krótszą wizytę (np. 3 dni / 2 noce), zapytaj Paulinę, zanim ją skrócisz lub wydłużysz.

## Oznaczenia kliniki na schemacie
- Tylko konkretny znak: czerwony „?” z trzema poziomymi liniami pod nim (podkreślony) oznacza ewentualny bone graft (możliwą rekonstrukcję kości) w danym łuku. Sam „?” bez tych linii może oznaczać różne rzeczy – nie zgaduj.
- Na razie przy KAŻDYM znaku zapytania na schemacie/RTG kliniki (także tym z trzema liniami) najpierw zapytaj Paulinę, co oznacza, zanim cokolwiek dopiszesz do oferty. Zapisuj tu nowe znaczenia, żeby nauczyć się je czytać.
- Jeśli to bone graft i Paulina potwierdzi: w „Ważnych informacjach” napisz, że możliwa jest konieczność rekonstrukcji kości w danej szczęce, z kosztem dodatkowym wg cennika (Augmentation (Bone Grafting) 846 EUR za obszar), doliczanym tylko po potwierdzeniu przez lekarza. Nie wliczaj go do kwot.

## Odpowiedzi do pacjentów
- Pisz „badanie i diagnostyka na miejscu”, nigdy „tomografia”.
- Kontakt w razie problemów: „z Fly4Smile” / „do nas”, nie „ze mną” (nie personalnie do Pauliny).
- Znieczulenie: standardowo zabiegi (także implantacje) w znieczuleniu miejscowym. Sedacji nie zalecamy (możliwa tylko na wyraźne życzenie pacjenta), narkozy nie robimy – nie ma potrzeby. Inaczej tylko, jeśli zaleci to np. konsultacja kardiologiczna.
- Zabieg chirurgiczny (implantacja) trwa zwykle maks. ok. 2 godziny – zwykle nie ma potrzeby dzielenia na krótsze sesje.
- Szpitale: w okolicy kliniki jest wiele szpitali; szczegóły ustalamy indywidualnie, gdy pacjent przejdzie do konkretów.

## Linki do opinii
- W sekcji opinii w ofercie są dwa przyciski do opinii Fly4Smile w Google: https://maps.app.goo.gl/8K3caWcMiL2NKZZ58 oraz (od 13.12.2026) https://maps.app.goo.gl/5JZ6hsNera4yiTd29. Generator dodaje oba automatycznie.

## Starsze plany
Nie wracaj do wcześniej przygotowanych planów i nie zmieniaj ich bez wyraźnej prośby Pauliny, nawet przy zmianie zasad.

## Format PDF
Oferty przygotowuj tylko w wersji na telefon (szerokość 520 px, reguły mobilne włączone). Nie rób wersji na komputer. Nazwa pliku bez dopisku „telefon”: `Plan-leczenia-Esnan-pl-Imie-Nazwisko.pdf`.
