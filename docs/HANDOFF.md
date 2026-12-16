# Handoff

Läs den här först i varje ny session, oavsett agent. Skriv så att någon utan tillgång till chatten kan fortsätta.

## Agentregler och inventering
- **Agentregler:** v1.18, anpassat 2026-12-16 (tidigare v1.17). v1.18 (AR-052, Q-etiketter på alla frågor) kom från ett förslag från det här projektet och krävde inga ändringar i repot. Ändringar som kräver ägarens ja står under "Väntande anpassning".
- **Inventory: 2026-11-26**
  - Repot var helt tomt: inga commits, inga grenar, inga PR och inga Issues. Ingen befintlig dokumentation, inget att anpassa.
  - Lagar och regler: inget ännu. Se över när innehållet är bestämt (t.ex. om sidan visar personuppgifter, bilder eller tredjepartstjänster).
- **Projektspråk:** inte bestämt. Standard enligt agentreglerna är engelska för nya projekt (samma som trythis.one). Arbetsdokumenten skrivs på svenska.
- **Publicering:** GitHub Pages via `.github/workflows/pages.yml`, automatiskt vid push till `main` (F-006, beslut 2026-11-26). Cloudflare och underdomänen är parkerade (F-002).
- **Miljöns begränsningar (2026-11-26, molnsession):**
  - 2026-12-07: nätverket släpper inte längre igenom YouTube eller `*.github.io`, så kanalbilder kan inte hämtas och den publicerade sidan kan inte kontrolleras härifrån. Publiceringens status går att läsa med `gh api repos/BadBagel47/trythis-links/actions/runs`. En push startade en gång ingen publicering; den kan startas manuellt med `gh api -X POST repos/BadBagel47/trythis-links/actions/workflows/pages.yml/dispatches -f ref=main`.
  - `trythis.one` nås inte från miljön (proxy 403), så agenten kan inte kontrollera den publicerade sidan.
  - Repot `BadBagel47/trythis.one` gick att läsa (för design och publiceringssätt). Läsåtkomst till `BadBagel47/trythis-infra` nekades.
  - Agenten har ingen åtkomst till Cloudflare (DNS, Workers).
  - 2026-11-26 (senare): ägaren ändrade nätverket. YouTube, material.io, developer.chrome.com, styles.refero.design och 21st.dev nås nu. `trythis.one` svarar fortfarande 403, nu från Cloudflare själv (zonens skydd stoppar troligen molnagenter, samma som noterat i trythis.one-repot).

## Dokumentkarta
- `AGENTS.md`: hänvisning till agentreglerna + projektregler
- `CLAUDE.md`: bara en pekare till `AGENTS.md`
- `docs/BACKLOG.md`: buggar, funktioner och planering (B-/F-/D-) samt föreslagna körningar
- `index.html`: hela sidan (HTML, CSS och JS i en fil, inget byggsteg)
- `links.json`: alla grupper och länkar. Sidan byggs från den här filen; nya länkar läggs till här.
- `assets/fonts/`: Inter (lokalt, OFL-licens bredvid), samma fil som trythis.one
- `assets/images/`: kortbilder, hämtade med `tools/fetch-images.py` (kräver Pillow)
- `.github/workflows/pages.yml`: publicerar bara sidans filer till GitHub Pages vid push till `main`
- `.assetsignore`: det Cloudflare inte ska publicera (används först när F-002 tas upp igen)

## Beslut
- **2026-12-16:** Gruppen "Codes & ciphers" heter nu "Codes & security" (ägarens besked).
- **2026-12-16:** Grupperna (D-035): på dator och surfplatta bryts de på flera rader; på mobil en svepbar rad med en pilknapp som fäller ut alla grupper på flera rader.
- **2026-12-15:** När en länks riktiga ikon inte går att hämta ritar agenten en egen ikon (SVG i `assets/own-icons/`, satt som `icon` i `links.json`) i stället för initialer.
- **2026-12-15:** Produktidéerna i D-030 är parkerade; tas inte upp igen förrän ägaren ber om det.
- **2026-12-15:** Valet av videominiatyrer sparas i besökarens webbläsare (localStorage, nyckel `trythis-links:thumbs`). Ägarens ja efter info om lagen om elektronisk kommunikation; lagringen bedöms nödvändig för en funktion besökaren själv valt och inga uppgifter lämnar enheten (ingen juridisk bedömning).
- **2026-12-15:** Webbgrunder från WEB.md v1.16 och borttagning av fyllnadstext (v1.17) godkända och genomförda (anpassningspunkt 1.1 och 1.2).
- **2026-12-14:** Egen design (WEB.md punkt 9): sidan har redan en etablerad egen design i trythis.one-anda och använder inte den delade grunddesignen. Ändringar av delad design hanteras av trythis-design-sessionen.
- **2026-12-09:** Designlyft enligt rekommendationerna: kanalkort med senaste videons bild överst i stort format (F-018); sidhuvud med stjärnfält och färgaccenter i trythis.one-anda men lugnare (F-015); raden med senaste video döljs när videon är äldre än ett halvår (F-020). Ägarens "Kör alla rek".
- **2026-11-27:** Projektregel godkänd: länkar som ägaren skickar i chatten läggs in och publiceras direkt när de passar en befintlig grupp. Nya grupper och större ändringar går via körförslag. Står i `AGENTS.md`.
- **2026-11-26:** Sidan ligger på GitHub Pages medan den utvecklas. trythis.one och underdomänen ignoreras tills vidare (F-002 parkerad). Ägarens besked.
- **2026-11-26:** Sidan är en länksamling med grupper av länkar, inte en "länk i bio"-sida. Först YouTube-kanaler, senare andra platser. Det är tips på saker ägaren gillar som kan intressera alla, utan profil eller annat som knyter sidan till ägaren personligen. Den ska vara snygg och strukturerad, inte bara rena länkar (ägarens besked).

## Engångsåtgärder
- **Föreslagen 2026-12-14:** slå på CodeQL (kodskanning, standardinställning) för repot. Kontrollerat 2026-12-14: Dependabot-säkerhetsuppdateringar, hemlighetsskanning och push-skydd är på; CodeQL är inte uppsatt. Säkerhetslarm: 0 öppna Dependabot-larm; hemlighets- och kodskanningslarm går inte att läsa från molnmiljön.
- **Klar 2026-11-26:** GitHub Pages med källa "GitHub Actions".
- **Klar 2026-11-26:** ägaren öppnade molnmiljöns nätverk för YouTube och länkarnas sajter.
- **Kommer att föreslås (F-002):** koppla repot till en Worker hos Cloudflare och lägg till underdomänen som egen domän, så att varje push till `main` publiceras automatiskt.
- **Kan föreslås:** tillåt `trythis.one` (och underdomänen) i molnmiljöns nätverk, så att agenten kan kontrollera den publicerade sidan.

## Väntande anpassning
_Inget._ (Anpassningen till v1.15–v1.17 genomförd 2026-12-15.)

## Läget nu
- **2026-11-28–29: GitHub-kontot flaggades och är upplåst igen.** GitHubs automatiska spamskydd spärrade kontot, slumpade lösenordet och kopplade bort alla anslutna appar (Claude, Cloudflare, Codex, Copilot). Profil, repon och GitHub Pages svarade 404 utåt. Säkerhetsloggen visade inga tecken på intrång. Ägaren bytte lösenord och fick kontot granskat (ärende 5072714). 2026-11-29: kontot syns igen, repot oförändrat, sidan fungerar, Claude ansluten igen. Kvar: ägaren ansluter Cloudflare på nytt för trythis.one.
- Sidan har 24 länkar i sex grupper: Space, Science & curiosities, Animals & good news, Comedy, Tools & design, Game making. Kort med riktiga bilder utom Poly Pizza (blockerar hämtning) och CrackerMilk (YouTube blockerat i miljön 2026-12-07), sökruta och gruppfilter.
- Bilderna hämtas med `tools/fetch-images.py` (kör den när nya länkar läggs till) och sparas i `assets/images/`.
- Snabbspara (F-003): bokmärket på https://badbagel47.github.io/trythis-links/save.html öppnar ett förifyllt GitHub-ärende; ägarens ärenden läggs in och publiceras automatiskt.
- Senaste videon (F-005): uppdateras var sjätte timme av en GitHub Action, som också hämtar saknade kortbilder.
- Designlyft 2026-12-09–10 (B-011–B-027, F-015–F-024): sidhuvud med stjärnfält, färg och symbol per grupp, videokort med miniatyr överst, kompakta verktygskort, svepbar gruppremsa, bättre sök, flikikon och delningsbild. Det visuella lyftet (F-015–F-021, B-022, B-023) gjordes av designmodellen Fable och granskades/justerades av Claude.
- Publicerad på GitHub Pages (F-006): https://badbagel47.github.io/trythis-links/ – varje push till `main` publiceras automatiskt.

## Nästa steg
1. Ägaren tittar på sidan och ger synpunkter.
2. Nästa körningar: F-003 (snabbspara-knapp) och F-005 (senaste videon).

## Senaste ändringar
| Datum | Agent | Vad |
|---|---|---|
| 2026-12-15 | Claude | F-031 gruppen Codes & ciphers, F-033 reglage för videominiatyrer, anpassning till regler v1.17 (webbgrunder, fyllnadstext). |
| 2026-12-10 | Claude + Fable | Designlyft: B-011–B-027, F-015–F-024. B-029 väntar (Poly Pizza blockerar). |
| 2026-12-07 | Claude | F-003 snabbspara-bokmärke och F-005 senaste videon per kanal. |
| 2026-12-07 | Claude | F-010: gruppen Comedy med CrackerMilk. Sedan 11-27 även OpenBot, Tripo AI, OpenUI och CyberChef enligt regeln om direkt tillägg. |
| 2026-11-27 | Claude | F-007–F-009: tio nya länkar, grupperna Animals & good news och Game making, Design & web heter nu Tools & design. Projektregel om direkt tillägg godkänd. |
| 2026-11-26 | Claude | F-001, F-004: nio länkar i tre grupper med riktiga bilder. F-006: GitHub Pages-workflow. |
| 2026-11-26 | Claude | F-001: demodesign med fem kanaler i två grupper, ej publicerad. |
| 2026-11-26 | Claude | Beslut: länksamling, först YouTube-kanaler. F-003–F-005 inlagda. |
| 2026-11-26 | Claude | Repot uppsatt enligt agentreglerna v1.14: AGENTS.md, handoff och backlog. F-001 och F-002 inlagda. |
