# Backlog

ID: `B-###` buggar · `F-###` funktioner · `D-###` planering/design. En gemensam nummerserie. Prioritet: Hög, Medel, Låg.

## Föreslagna körningar
Ögonblicksbild, ersätts vid varje nytt förslag.

Prioriterat för: nytt innehåll först
- **A** – standardmodell, låg nivå – Ny grupp Home servers
  - F-036 – Ny grupp med HexOS, Umbrel och StartOS
- **B** – standardmodell, låg nivå – Grupperna på flera rader – väntar på svar
  - D-035 – Alla grupper syns på dator och surfplatta; svepbar rad kvar på mobil

Parkerat: F-002 (publicering på links.trythis.one), D-030 (produktidéer från designgranskningen)

## Öppet

### F-002 Publicering på underdomänen
- **Prioritet:** Låg
- **Status:** Parkerad 2026-11-26 – ägaren vill låta sidan ligga på GitHub Pages under arbetet (F-006).
- **Obs (regler v1.15):** domäner, DNS och Cloudflare-konto hanteras av trythis-infra-sessionen. När F-002 tas upp: fråga trythis-infra först.
- **Vad:** Publicera sidan på Cloudflare Workers (static assets) som trythis.one, med `.assetsignore` så att dokumentation och verktyg inte publiceras. Ägaren gör en engångsåtgärd hos Cloudflare: koppla repot och lägga till underdomänen.
- **Frågor (2026-11-26):**
  - Vilken underdomän? Rekommendation: `links.trythis.one`.

### Designgranskning 2026-12-09
Egen granskning plus en oberoende granskning av designmodellen Fable (skärmbilder i 1440, 1024, 768, 390 och 320 px, tangentbord, sök, filter). Kontrollerat: filterfältet är 176 px högt på dator och 280 px på mobil; sökning med vald grupp ger noll träffar fast träffar finns; ingen favicon eller delningsbild.

### D-030 Produktidéer från designgranskningen (ägarens beslut)
- **Prioritet:** Låg
- **Status:** Parkerad 2026-12-15 (ägarens besked). Tas upp igen bara om ägaren ber om det.
- **Vad:** "Fresh this week"-rad överst av senaste videorna; "New"-märke på nyligen tillagda länkar; sortering (kurerad, senast aktiv, A–Ö); en eller två "Start here"-favoriter per grupp som större kort; delningsknapp och direktlänk per länk (t.ex. `#astrum`); filter Videos/Tools; dela upp i två sidor (Watch / Make); "Surprise me"-knapp; om Comedy ska finnas med bara en länk.

### D-035 Grupperna på flera rader?
- **Prioritet:** Medel
- **Pågår:** 2026-12-16 (Claude, gren `claude/laughing-keller-0r00gv`)
- **Vad:** Ägarens fråga 2026-12-15. I dag ligger grupperna i en svepbar rad (B-011, för att det klistrade fältet inte skulle ta en tredjedel av mobilskärmen). På dator syns inte de sista grupperna utan att svepa.
- **Förslag:** grupperna bryts på flera rader på skärmar bredare än 600 px (alla syns, fältet blir cirka två rader högt), men stannar som svepbar rad på mobil. Väntar på ägarens svar.

### F-036 Ny grupp: hemmaservrar
- **Prioritet:** Medel
- **Pågår:** 2026-12-16 (Claude, gren `claude/laughing-keller-0r00gv`)
- **Vad:** Ägaren skickade 2026-12-16 tre operativsystem för hemmaservrar. Passar ingen befintlig grupp. Förslag: ny grupp "Home servers" (id `homelab`, "Run your own cloud at home: photos, files, media and apps on a server you own.") med:
  - https://hexos.com/ – HexOS: "A home server OS that makes self-hosting simple: photos, media, files, apps and smart home under your own roof."
  - https://umbrel.com/ – Umbrel: "A personal home cloud: umbrelOS runs 400+ self-hosted apps like Nextcloud, Jellyfin and local AI in one click."
  - https://start9.com/software/startos – StartOS: "Free, open-source OS that turns any computer into a private server you run entirely from your browser."
- Grupplistan i snabbspara-formuläret uppdateras samtidigt.

## Klart

### F-034 Ta bort raden med antal länkar och senast uppdaterad
- **Prioritet:** Medel
- **Vad:** Ägarens önskemål 2026-12-15: raden "30 links in 7 groups · updated today" i sidhuvudet tas bort.
- **Klar:** 2026-12-15. Raden och dess kod borttagna; delningsbilden omtagen.

### B-029 Poly Pizza saknar bild
- **Prioritet:** Låg
- **Vad:** Enda kortet med initialer. Sajten blockerar automatiska anrop; använd `icon`-fältet med en officiell ikonadress.
- **Klar:** 2026-12-15. Egen ikon (lågpolygonig pizzabit, `assets/own-icons/poly-pizza.svg`) enligt ägarens beslut; bildverktyget kan nu använda lokala ikonfiler.

### F-033 Inställning för att visa videominiatyrer
- **Prioritet:** Medel
- **Vad:** Ägarens önskemål 2026-12-15: en inställning för att visa eller dölja miniatyrbilderna i videolänkarna, på som standard. Med miniatyrer av visas videon som en textrad (titel och ålder).
- **Fråga:** ska valet sparas i besökarens webbläsare (localStorage) så att det gäller nästa besök också? Rör lagen om elektronisk kommunikation (lagring i användarens utrustning). Rekommendation: ja – lagringen behövs för en funktion besökaren själv valt, och inga uppgifter lämnar enheten; enligt PTS vägledning kräver sådan lagring normalt inget samtycke. Ingen juridisk bedömning.
- **Klar:** 2026-12-15. Reglaget "Video thumbnails" bredvid sökrutan, på som standard; valet "av" sparas i webbläsaren (localStorage `trythis-links:thumbs`), "på" tar bort det sparade.

### D-032 Fyllnadstext på sidan
- **Prioritet:** Låg
- **Vad:** Enligt regeln om fyllnadstext (v1.17) förklarar "Pick a group or search." i ingressen och "Links open on the original site in a new tab." i sidfoten det självklara. Förslag: ta bort båda. Väntar på ägarens ja (anpassningspunkt 1.2).
- **Klar:** 2026-12-15. Båda meningarna borttagna (anpassningspunkt 1.2).

### F-031 Ny grupp för chiffer och kryptografi
- **Prioritet:** Medel
- **Vad:** Ägaren skickade 2026-12-14 https://www.aperisolve.com/ och https://www.geocachingtoolbox.com/, och 2026-12-15 https://cirg.org/. De passar inte i någon grupp, och CyberChef ligger i dag lite fel i "Tools & design". Förslag (uppdaterat 2026-12-15): ny grupp "Codes & ciphers" (id `codes`, "Ciphers, hidden messages and the people who break them.") med:
  - CyberChef (flyttas hit)
  - Aperi'Solve: "Free online steganography analyser: pulls hidden layers, bits and files out of images with zsteg, steghide, binwalk and more."
  - Geocaching Toolbox: "Ciphers, coordinate converters and other puzzle tools geocachers use, all in one box."
  - CIRG (Cryptography Incident Review Group): "Leading cryptographers who review new attacks on encryption and advise on how to disclose and respond to them."
- Grupplistan i snabbspara-formuläret uppdateras samtidigt.
- **Klar:** 2026-12-15. Gruppen "Codes & ciphers" (nyckelsymbol, orange) med CyberChef, Aperi'Solve, Geocaching Toolbox och CIRG; snabbspara-formulärets gruppval uppdaterat.

### F-024 Favicon, delningsbild och sidtitel
- **Prioritet:** Medel
- **Vad:** Inga ikoner eller `og:`-taggar; fliken heter "Try this links". Förslag: "Things worth your time – trythis.one", egen ikon och delningsbild, lokalt.
- **Klar:** 2026-12-10. Flikikon (`favicon.svg/.ico`, `apple-touch-icon.png`) i trythis.one-stil, delningsbild `og-image.jpg` (skärmbild av sidan), titeln "Things worth your time – trythis.one". Adresserna i `og:`-taggarna pekar på GitHub Pages och måste ändras om sidan flyttar (F-002).

### B-025 Tomt läge vid sökning
- **Prioritet:** Låg
- **Vad:** Streckad kant syns knappt och rutan går ihop med sidfoten. Marginal under och förslag på grupper.
- **Klar:** 2026-12-10. Tydligare streckad ram, luft mot sidfoten, och knappar för att bläddra i en grupp när sökningen inte hittar något.

### B-026 Kontrast på kanter
- **Prioritet:** Låg
- **Vad:** Sökfältets och knapparnas kanter har 1,26:1 (3:1 väntas). Platshållartext och antal på vald knapp ligger precis på gränsen.
- **Klar:** 2026-12-10. Sökfältets kant cirka 3:1, knappkanter starkare.

### B-027 Skärmläsare och reducerad rörelse
- **Prioritet:** Låg
- **Vad:** Gruppknapparna läses som "Space 2"; ge `aria-label` "Space, 2 links". Vid reducerad rörelse skalar `.chip:active` och `.latest:active` fortfarande.
- **Klar:** 2026-12-10. Gruppknapparna läses "Space, 2 links"; vid reducerad rörelse ingen skalning, i stället ljusare/mörkare tryckläge.

### B-011 Filterfältet är för högt och genomskinligt i nederkant
- **Prioritet:** Hög
- **Vad:** 176 px på dator, 280 px på mobil (en tredjedel av skärmen), 45 % i liggande läge. Gradienten släpper igenom kort och rubriker. Gör grupperna till en svepbar rad med tonad kant, solid bakgrund och hårfin linje; på mobil är bara grupperna klistrade (mål ≤ 64 px).
- **Klar:** 2026-12-10. En svepbar rad, 65 px på alla bredder; genomskinlig i vila, nästan ogenomskinlig med lätt oskärpa när den sitter fast.

### B-012 Val av grupp tar en inte till gruppen
- **Prioritet:** Hög
- **Vad:** Vald grupp långt ner på sidan lämnar en mitt i listan med första raden under filterfältet. Scrolla till listans början vid gruppbyte; `scroll-margin-top`.
- **Klar:** 2026-12-10. Gruppval scrollar till listans början; vald grupp syns alltid i raden.

### B-013 Sök och gruppfilter krockar
- **Prioritet:** Hög
- **Vad:** Med Comedy vald ger "astr" "No links match" trots tre träffar i andra grupper. "Clear search" återställer gruppen i tysthet. Sök i alla grupper eller visa "inga i Comedy – sök i alla".
- **Klar:** 2026-12-10. Visar "Nothing in X matches…, but N links in other groups do" med knappen "Search all groups"; "Clear search" behåller gruppen; "/" fokuserar sökrutan.

### B-014 Fokus hamnar under filterfältet och fokusringen varierar
- **Prioritet:** Medel
- **Vad:** `scroll-padding-top` efter filterfältets höjd. Fokusringen tar kortets färg (21st.dev 4,4:1, Excalidraw 4,2:1) medan videoraden har cyan; använd samma tydliga ring överallt.
- **Klar:** 2026-12-10. `scroll-padding-top` följer fältets höjd; samma cyan fokusring överallt.

### F-015 Sidhuvud med identitet
- **Prioritet:** Medel
- **Vad:** I dag en enkel rubrik och grå text på nästan svart bakgrund; diset syns knappt. Lekfullare, i trythis.one-stil: tydligare dis eller stjärnfält, ett accentord i rubriken, rad med antal länkar och senast uppdaterad.
- **Klar:** 2026-12-10. Stjärnfält (seedat, statiskt), dis, två banor med planeter, accentfärg på "your time", rad med antal länkar och senast uppdaterad. Gjort av Fable.

### F-016 Tydligare grupprubriker
- **Prioritet:** Medel
- **Vad:** Accent per grupp (liten symbol eller färg), antal, 56–64 px luft ovanför; klistrade grupprubriker på mobil.
- **Klar:** 2026-12-10. Färg och symbol per grupp (även på knapparna), antal, 60 px luft. Gjort av Fable.

### F-017 Kortens färg syns för lite
- **Prioritet:** Medel
- **Vad:** Kanten har cirka 1,25:1 mot bakgrunden, så alla kort ser marinblå ut. Starkare ton och kant, accentglöd vid hovring.
- **Klar:** 2026-12-10. Starkare färgton och kant, glöd vid hovring; sämsta textkontrast 5,16:1. Gjort av Fable.

### F-018 Olika korttyper för videor och verktyg
- **Prioritet:** Medel
- **Vad:** Kanalkort med senaste videons miniatyr överst i 16:9; verktyg som kompakt rad med fyrkantig, rundad ikon. 16 av 25 länkar är verktyg.
- **Klar:** 2026-12-10. Kanaler med färsk video har 16:9-miniatyr överst; övriga som kompakta kort med fyrkantig ikon. Miniatyrerna hämtas nu i 640 px. Gjort av Fable.

### F-019 Ta bort den upprepade raden "YouTube … Visit"
- **Prioritet:** Låg
- **Vad:** Upprepas 25 gånger och tar cirka 50 px per kort. Plattformsikonen flyttas till handtagsraden, pilen visas i hörnet vid hovring/fokus.
- **Klar:** 2026-12-10. Raden borttagen; plattform i handtagsraden, pil i hörnet vid hovring/fokus. Gjort av Fable.

### F-020 Senaste video-raden: plats och ålder
- **Prioritet:** Medel
- **Vad:** Kapas på 1440 px ("Sounds Like A Bad…"). Etiketten ovanför titeln, mindre miniatyr eller tre rader. Dölj eller märk om när videon är äldre än cirka sex månader (That Good News Girl visar "17 months ago").
- **Klar:** 2026-12-10. Titeln får fyra rader; videor äldre än 182 dagar döljs. Gjort av Fable.

### F-021 Ensamma kort och tomrum
- **Prioritet:** Medel
- **Vad:** Space har 2 kort i 3 kolumner, Comedy 1, PixelLab står ensam, The Dodo ensam på 768 px. Låt små grupper dela rad eller använd 4 kolumner för verktyg på breda skärmar.
- **Klar:** 2026-12-10. Korten fyller raden; ett kort i bred plats läggs ut på bredden. Gjort av Fable.

### B-022 Intoningen är långsam
- **Prioritet:** Låg
- **Vad:** 60 ms mellan 25 kort gör att sista kortet börjar efter 1,44 s. Max cirka 300 ms totalt, eller om per grupp.
- **Klar:** 2026-12-10. Intoning per grupp, högst 270 ms, av vid reducerad rörelse. Gjort av Fable.

### B-023 Verktygsikoner ser olika ut
- **Prioritet:** Låg
- **Vad:** Vissa fyller cirkeln, vissa ligger på vitt med marginal (Refero, ElevenLabs), vissa beskärs. Enhetlig ruta med marginal; vissa ikoner är uppskalade och suddiga (t.ex. Tripo 48 px).
- **Klar:** 2026-12-10. Verktygsikoner på en vit rundad ruta med jämn marginal; kanalbilder runda. Gjort av Fable.

### F-003 Snabbspara-knapp (bokmärke)
- **Prioritet:** Medel
- **Vad:** Ett bokmärke i ägarens webbläsare som, när man står på t.ex. en YouTube-kanal, öppnar ett förifyllt formulär på GitHub (länk, namn, välj grupp). En GitHub Action lägger in länken i listfilen och sidan publiceras. Kräver troligen en engångsåtgärd om agenten inte får skapa workflow-filer.
- **Klar:** 2026-12-07. Bokmärket finns på `save.html`; formuläret är `.github/ISSUE_TEMPLATE/add-link.yml` och automatiken `.github/workflows/add-link.yml` (bara ägarens ärenden). Kortets färg tas från bilden om ingen anges. Inte provad av ägaren än.

### F-005 Senaste videon per kanal
- **Prioritet:** Låg
- **Vad:** YouTubes öppna flöde per kanal (ingen API-nyckel) läses av en schemalagd GitHub Action som uppdaterar senaste videons bild och titel. Ingen inbäddad spelare, så inga kakor från YouTube.
- **Utredning (2026-11-26):**
  - Flödet `https://www.youtube.com/feeds/videos.xml?channel_id=UC…` är öppet och tillhandahålls av YouTube för flödesläsare. Det behöver kanalens ID (UC…), inte @namnet. ID:t slås upp en gång och sparas i `links.json`.
  - Flödet kan inte läsas direkt från besökarens webbläsare (YouTube tillåter inte det, CORS), så hämtningen måste ske på serversidan: schemalagd GitHub Action (rekommenderas) eller en Cloudflare Worker.
  - Flödet tar med Shorts. Ett inofficiellt flöde för bara vanliga videor finns (`playlist_id=UULF…`), men det kan sluta fungera utan förvarning.
  - Flödet svarar ibland med fel; behåll då senast kända video.
  - Miniatyrbilden laddas ner och sparas på sidan, så att besökarna inte kontaktar Google.
  - Rättat 2026-11-26: Tom Scott är tillbaka sedan mars 2026 med en veckoserie ("Tom Scott: England", först på Nebula, en vecka senare på YouTube), så flödet ger färska videor.
- **Klar:** 2026-12-07. `.github/workflows/latest-videos.yml` var sjätte timme, `tools/fetch-latest-videos.py`. Kortet visar miniatyr, titel och ålder; klick på raden öppnar videon. Fyller också i saknade kortbilder.

### F-010 Ny kanal: CrackerMilk (ny grupp)
- **Prioritet:** Medel
- **Vad:** Lägg till https://www.youtube.com/@CrackerMilk (ägaren 2026-12-07). Australisk sketchkomedi från Brisbane, cirka 2 miljoner prenumeranter, nya korta sketcher varje vecka (enligt webbsökning; YouTube nås inte från miljön 2026-12-07). Passar ingen befintlig grupp.
- **Förslag:** ny grupp "Comedy" (id `comedy`, "Sketches and silliness for when you need a laugh.") och korttexten "Absurd Australian sketch comedy from Brisbane, with new short sketches every week."
- **Bild:** kanalbilden kan inte hämtas så länge YouTube är blockerat i miljöns nätverk; kortet visar initialer tills dess.
- **Klar:** 2026-12-07. Kanalbild saknas än (YouTube blockerat i miljön); kör `tools/fetch-images.py` när YouTube nås.

### F-007 Nya kanaler: djur och goda nyheter
- **Prioritet:** Medel
- **Vad:** Lägg till tre kanaler från ägaren (2026-11-27) i en ny grupp. Ingen passar befintliga grupper.
  - https://www.youtube.com/@thatgoodnewsgirl/videos – That Good News Girl (Jenn Crumm): "Cozy animal stories and good news, a calm break from the headlines."
  - https://www.youtube.com/@GeoBeatsAnimals/videos – GeoBeats Animals: "Short, uplifting stories about people going out of their way to help animals."
  - https://www.youtube.com/@TheDodo/videos – The Dodo: "Heartwarming animal rescues and friendships, from one of the biggest animal channels on YouTube."
- **Förslag:** ny grupp "Animals & good news" (id `animals`, "Kind people, lucky animals and stories that lift your mood."). Bilder hämtas med `tools/fetch-images.py`.
- **Klar:** 2026-11-27

### F-008 Nya verktyg: Excalidraw och ElevenLabs
- **Prioritet:** Medel
- **Vad:** Lägg till två länkar från ägaren (2026-11-27):
  - https://excalidraw.com/ – Excalidraw: "A free online whiteboard for quick diagrams and sketches that look hand-drawn."
  - https://elevenlabs.io/ – ElevenLabs: "Lifelike AI voices for text-to-speech, dubbing and voice agents, in 90+ languages."
- **Förslag:** byt namn på gruppen "Design & web" till "Tools & design" ("Tools and references for making things, from sketches to voices.") och lägg båda där, i stället för en ny grupp med bara två länkar. Bilder hämtas med `tools/fetch-images.py`.
- **Klar:** 2026-11-27

### F-009 Nya länkar: fria speltillgångar
- **Prioritet:** Medel
- **Vad:** Lägg till två länkar från ägaren (2026-11-27) i en ny grupp "Game making" (id `games`, "Free art and assets for making your own games."):
  - https://quaternius.com/ – Quaternius: "Hundreds of free low-poly 3D models for games, all CC0 and free to use however you like."
  - https://kenney.nl/ – Kenney: "Thousands of free 2D, 3D and audio game assets in a clean, consistent style, all CC0."
  - Tillagda samma dag enligt den nya regeln (direkt i befintlig grupp): https://poly.pizza/ (Poly Pizza), https://polyhaven.com/ (Poly Haven), https://www.mixamo.com/ (Mixamo).
  - Poly Pizza blockerar automatiska anrop (Cloudflare 403), så kortet visar initialer i stället för bild.
- Bilder hämtas med `tools/fetch-images.py`.
- **Klar:** 2026-11-27

### F-006 Publicering på GitHub Pages under arbetet
- **Prioritet:** Hög
- **Vad:** En GitHub Action publicerar bara sidans filer (`index.html`, `links.json`, `assets/`) till GitHub Pages vid varje push till `main`, så att dokumentationen inte blir en del av sajten. Adress: https://badbagel47.github.io/trythis-links/
- **Engångsåtgärd för ägaren:** Settings → Pages → Source: "GitHub Actions". Behövs också om agenten inte får skapa workflow-filer: lägg in filen via github.com.
- **Klar:** 2026-11-26. Publicerad och kontrollerad: sidan svarar, dokumentation och verktyg publiceras inte.

### F-001 Länksida: första versionen
- **Prioritet:** Hög
- **Vad:** En länksamling med grupper av länkar, först YouTube-kanaler, senare andra platser. Snygg, inte bara rena länkar: varje länk visas som ett kort (bild, namn, ägarens egen kommentar), grupperat i sektioner, med sökruta och filtrering på grupp. Alla länkar ligger i en enda lättläst listfil som sidan byggs från. Allt utan ramverk, som trythis.one. Webbgrunderna i agentreglernas `WEB.md` ingår från start.
- **Nya länkar från ägaren (2026-11-26)**, föreslagen ny grupp "Design & web" (id `design`) med korttexter:
  - https://material.io/ – Material Design: "Google's open design system: guidelines, components, colour and type tools, and icons."
  - https://developer.chrome.com/docs/modern-web-guidance – Modern Web Guidance: "Chrome's vetted guides that teach AI coding agents modern web patterns, with browser support data."
  - https://styles.refero.design/ – Refero Styles: "Over 2,000 design systems pulled from real product sites, ready to copy as tokens or DESIGN.md."
  - https://21st.dev/ – 21st.dev: "Over 12,000 hand-made React components, templates and themes, ready to drop into your project."
  - Beskrivningarna kontrollerade mot sajternas egna beskrivningar 2026-11-26. Alla fyra har en delningsbild (og:image) som kan användas som kortbild (F-004).
- **Förslag på ny korttext för Tom Scott** (införd 2026-11-26): "Short videos about amazing places and odd facts, now back with a weekly road trip through England."
- **Svar 2026-11-26:** länksamling, i första hand YouTube-kanaler (se Beslut i HANDOFF).
- **Ägarens första länkar (2026-11-26):**
  - https://www.youtube.com/@EverydayAstronaut/videos
  - https://www.youtube.com/@joescott/videos
  - https://www.youtube.com/@TomScottGo/videos
  - https://www.youtube.com/@astrumspace/videos
  - https://www.youtube.com/@AstrumEarth/videos
  - Förslag på grupper: "Space" (Everyday Astronaut, Astrum) och "Science & curiosities" (Joe Scott, Tom Scott, Astrum Earth). Agenten skriver en kort kommentar per kanal på engelska som ägaren kan ändra.
- **Frågor (2026-11-26):**
  - Grupper? Rekommendation: se förslaget ovan.
  - Utseende och språk? Rekommendation: mörkt rymdtema och typsnittet Inter som trythis.one men lugnare; kort med kanalbild; sidans text på engelska.
  - Hur läggs länkar till? Rekommendation: en listfil som agenten fyller på när ägaren skickar länkar i chatten (eller som ägaren redigerar på github.com); snabbspara-knapp senare (F-003).
- **Klar:** 2026-11-26

### F-004 Hämta kanalbild och namn automatiskt
- **Prioritet:** Hög
- **Vad:** Bild, namn och beskrivning hämtas från länkens förhandsinformation och sparas på sidan, så att besökarnas webbläsare inte kontaktar YouTube (inga kakor från tredje part). Sedan ägaren ändrade nätverket 2026-11-26 når molnmiljön YouTube och de övriga länkarnas sajter, så agenten kan hämta och prova själv.
- **Lag och regler:** kanalbilder och namn används som förhandsvisning med länk till källan, vilket är vanligt, men bilderna tillhör kanalerna. Ingen juridisk bedömning; ägaren kan välja att ta bort en bild på begäran.
- **Klar:** 2026-11-26

