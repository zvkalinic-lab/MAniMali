# MAniMali: kako je igra složena

Jedna HTML datoteka (`source/index.html`), bez build koraka. Otvori je u pregledniku ili objavi kao artifact.
Web verziju za GitHub Pages napravi iz korijena repozitorija: `python3 source/build_site.py v2` (doda manifest, ikone i offline cache te podigne verziju u `sw.js`).

## Tok igre
Jezik (HR, DE, IT, FR, EN) → kratka priča (sporo, za djecu koja polako čitaju) → odabir junaka i imena → karta.
Karta: 🎒 Moja škola → razine 1–12 → slagalica nakon razina 3, 6, 9 i 12 → 🏆 Velika slagalica → diploma.
Mali gumb ◀ BACK je dolje lijevo na svakom ekranu.

## Sadržaj (sve na vrhu `<script>`)
- **Tekstovi**: svaki tekst je niz `[hr, it, en, de, fr]`. Sučelje je u `T`. U francuskom ide neprelomivi razmak prije `! ? : ;`.
- **Razine** `LV`: `{n, code, z (zona), ti (naslov), q:[...]}`. Dodatni zadaci su u `XQ` i spajaju se u `LV` po broju razine. Svaka razina ima 15 zadataka, a redoslijed se miješa pri svakom igranju.
  - `mc`: pitanje i 5 odgovora, **prvi je točan** (`o:[...]`). U igri se pokaže 3–5 odgovora koji jure po stazi.
  - `ty`: upisivanje, `a:[[hr...],[it...],[en...],[de...],[fr...]]` (prihvaća se bilo koji jezik, bez obzira na velika slova i kvačice).
  - `cl`: klik na sliku, `m` = slika (`plant`, `relief`, `rijeka`), `a` = cilj (`data-t`), `sh` = naziv za prikaz.
- **Zone**: `priroda`, `plaza`, `grad`, `rijeka`, `svemir`. Svaka ima svoju pozadinu, rupe u stazi i svoju melodiju (`SONGS`).
- **LIMIT**: vrijeme razine (300 s = 20 s po zadatku). Ostatak sekundi postaje bonus bodovi.
- **Otključavanje**: prve dvije razine su otvorene (`OPEN_START=2`), ostale se otvaraju redom. Za pregled svega dodaj `#preview` na kraj poveznice (npr. `.../MAniMali/#preview`).
- **Velika slagalica** (`startGrand`): odabir junaka, 48 komada (30 na mobitelu), džoker 🪄 s 10 pomoći u kojem mali junak sam odnese komad na mjesto.
- **Moja škola**: Moj razred (dijete upiše imena prijatelja iz razreda i odabere im životinju; oni pomažu i navijaju u igri i stoje na diplomi) i Zbirka životinja (30 prijatelja).
- **Junaci** `CH`: Ovca Vunka, Mačka Mica, Orka Oki, Vuk Vuki, Hrt Hitko. Pri odabiru kažu "hu-hu!" i svoj zvuk (`heroVoice`).

## Spremanje
`localStorage` pod ključem `manimali_v1` (jezik, junak, ime, riješene razine, bodovi, prijatelji, imena iz razreda). Sve ostaje samo na tom uređaju.
