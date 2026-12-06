# v0.12 — Förmågor, processer och strategisk differentiering

Område 02 heter nu Förmågor & processer / Business capabilities & processes. Strategisk inriktning och verksamhetsarkitektur tillkommer före framtida arbetssätt. Ursprungliga work-ID 0–5 och områdes-ID process behålls; 6–11 läggs till.

Förmågekartläggning och Core/Non-core-analys öppnar en valfri förmågekarta med strategisk, taktisk och operativ nivå samt sju verksamhetsområden. Alla 21 exempel är oklassificerade från början. En uttryckligt märkt exempelklassificering kan visas. Verksamhetskritikalitet skiljs från differentiering.

Gap Resolution i område 03 har en valfri 2×2-matris för Core/Non-core och standardlösningens kravuppfyllnad. Direktlänkar kopplar samman fördjupningarna i område 02 och 03. Ingen kvadrant föreskriver kundanpassning. Båda fördjupningarna finns på svenska och engelska, utan att läggas till i huvudöversikten.

## Integration och kontroll

- Integrerad på mergad main eda8e3336d41024960f2c45d7519d738aadede40. Paketets äldre prototyp ersätter inte aktuell applikation; befintliga mobil- och tillgänglighetsfixar behålls.
- Paketets patch hade ett formatfel; levererade JSON-data lästes ur prototypen och kontrollerades mot den begränsade ändringen i område 02. Endast motsvarande JS-ändringar applicerades.
- Build, JSON/12 områdes-ID, JavaScript-syntax och reproducerbar paketering kontrolleras för releasekandidaten.
- Chrome Crest: båda språk, 21 oklassificerade exempel, valfri exempelvisning, fyra beslutskvadranter, navigation mellan fördjupningarna och tangentbordsöppning kontrollerade.
- Mobil 390×844: ingen sidöverströmning; tabellerna rullas inom egna regioner. Nytt område 02 har 12 arbetsrutor, utan text utanför rutorna på något språk. Ljust/mörkt tema och konsol kontrollerade.
- Inga externa beroenden eller lagring av kundklassificering tillkommer. Exempeldata och matristext är illustrativ implementering av godkänt överlämningsunderlag, inte återgivning av en kundmodell.

Produktion kräver Patriks godkännande av exakt kandidat. Denna PR ändrar inte hosting eller DNS.
