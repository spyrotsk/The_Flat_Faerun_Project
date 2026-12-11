# Verifica di coerenza: testi del progetto vs mappe

**Data**: 11 dicembre 2026
**Cosa ho controllato**: `Story_Bible`, `Monster_Manual`, `Items_and_Materials` / `Oggetti_e_Materiali` (EN e IT, capitoli 1–41, inclusa la Parte II della PR #1) e i README, confrontati con `Map1.jpg` (15000×13000, "AD 1830 – The Flight of the Eagle") e `Map2.jpg` (14000×14147, "The World Beyond the Ice Wall").
**Come**: ho letto entrambe le mappe a piena risoluzione, settore per settore (~70 ritagli), trascrivendo etichette e riquadri di testo. Le mappe vengono dal progetto collaborativo "The World Beyond the Ice Wall" (Ohawhewhe e coautori, DeviantArt).
**Non ho corretto nulla**: questo file elenca soltanto i problemi e propone come risolverli.

Legenda gravità:
- 🔴 **Contraddice la mappa**: il testo dice una cosa e la mappa l'opposto.
- 🟡 **Parziale o spostato**: il nome c'è, ma posizione, natura o dettagli non coincidono.
- ⚪ **Non sulla mappa**: invenzione del progetto, compatibile ma senza riscontro cartografico.

> [!NOTE]
> **Stato (11 dicembre 2026, PR #1)**: le correzioni proposte qui sono state applicate in italiano e in inglese. La Parte II è corretta (sezione 5); i capitoli 1–29, i Cancelli, il bestiario e gli oggetti sono allineati alle mappe (sezioni 2–4 e 6). I luoghi senza riscontro sono segnati **[Oltre le Mappe]** / **[Beyond the Maps]** invece di essere cancellati. La lore mancante di Map1 (sezione 7) è diventata la **Parte III, Capitoli 42–56**, con 13 nuove creature (Regioni 34–37) e 10 nuovi oggetti. Il resto di questo documento descrive lo stato **prima** delle correzioni. Anche le schede incomplete della sezione 8 sono state completate (PR #2): tutte le 83 creature hanno velocità, caratteristiche, sensi, linguaggi e Grado di Sfida.

---

## 1. Sintesi: i 12 problemi più importanti

1. 🔴 **Cosmologia**. La Parte I mette **Asgardia subito oltre il Muro di Ghiaccio** (Cap. 3). Sulle mappe, oltre il Muro c'è **Atlas** (Aten, Zerzura, Pitatia, Geminia…). **Asgard ("The First Empire")** è all'estremo nord-ovest dell'anello esterno (Akupara), contro le **Walls of Asgard**. Valhalla ("The Hyperborean Vanguard") sta addirittura **oltre** le Mura.
2. 🔴 **La storia del 1830 è diversa**. Sulla mappa il Muro si è aperto nel **1522** (la *Trinidad* di Magellano) e la Luna è rimasta nera fino al **9 febbraio 1830**. **Napoleone è stato assassinato** prima di Mosca; la Francia è retta dalla **reggenza di Talleyrand**; il Regno Unito ha perso. L'introduzione e il Cap. 1 parlano invece della scoperta del "nonno di Byrd" nel 1830.
3. 🔴 **I quattro Cancelli** sulla mappa sono ecosistemi naturali con popoli nativi, non macchine o spettri:
   - **Sentinels' Gate**: pianura di stagni e **pinguini alti 2,5 m** immobili ("le sentinelle"), più il popolo Senti.
   - **Serpents' Gate**: grandi **serpenti acquatici** e il popolo Serpenti.
   - **Leviathan's Gate**: acque profonde e **balene corazzate** ("Leviathans") con il loro "gioiello"; è l'unico cancello senza nativi.
   - **Tigers' Gate**: colline vulcaniche e il **Tigre del Glaciar**, uno sparassodonte vero e non uno spettro, più Tigeriani e Tigreños.
4. 🔴 **Il Piccolo Popolo (Cap. 16)**. Leprecauni, Brownie/Orchi, Goblin, Gnomi, Nani e Hobgoblin sulla mappa sono **tutti popoli di Aten**: i *Duendes* e i loro ibridi. Non vivono in "Hibernia Minor" né in "Svartalfheim".
5. 🔴 **Noshyvollo, Quiriva e Cibola (Cap. 17)**. I Noshyvollo sono **umani arrivati dal Madagascar nel 900 d.C.** e vivono su **Quiriva & Cibola**, le "terre delle lucertole sontuose", dove allevano lucertole. Non sono giganti pastori di mammut delle steppe gelate. Quiriva e Cibola non hanno città galleggianti né città d'oro.
6. 🔴 **Thule (Cap. 12)**. Sulla mappa è un arcipelago di **megafauna nella nebbia**: "Isles of the Screaming Mists" su Map1, "Land of the Howling Mists" su Map2. Non è una base del "Sole Nero"; il "nazismo occulto" è anche anacronistico nel 1830. **Neuenschwabenland** esiste sulla mappa, ma è la nazione di profughi tedeschi che controlla il **Sentinels' Gate**.
7. 🔴 **Atlantide (Cap. 23)**. Il testo la vuole "che riemerge"; Map2 la chiama **"The Sinking Empire"**, l'impero che **affonda**.
8. 🔴 **Errori miei nella Parte II (PR #1)**, da correggere prima del merge:
   - gli **Zhuado** non sono "superstiti del reset": sono il popolo nativo e pacifista di **Geminia**, "Prison of the Zhuado";
   - i **Golok** sono un **impero umano tibetano**, non cinocefali (i cinocefali di Pitatia sono **lemuri bipedi**);
   - **Napoleone è morto**, quindi non può essere "il Grande Uomo" vivente;
   - i **Blemmye** sono stati creati dall'alieno **Sfath** e sono stati loro a sterminare gli "uomini con la testa", non il contrario;
   - **Andolont** è un regno norreno, e ho omesso l'**Impero Makamazuh**;
   - il mistico di Baspiskopolis veniva **dalle Avalon**, non era un doppelganger.
9. 🟡 **Shambhala e Shangri-La (Cap. 18)**. Non sono nelle vette del Mondo Conosciuto: stanno **sull'Anello Montano** di Atlas. "Shambala" è **The Gates of Agartha**, quindi **Agartha non è in Asgardia** come dice il Cap. 3.
10. 🟡 **Il Ciclo Egizio (Cap. 6 e 24)**. Sulla mappa:
    - **Anubis** è "The Supercolony" (nord di Akupara), non una necropoli;
    - **Amun-Ra** è "Stronghold of the Nephilim";
    - **Horus** è "The Great Pillar of Akupara";
    - **Thoth** è un continente nomade di Atlas.

    Ra/Helios Prime, Osiride, Iside, Set, il fiume Stige e Giza II non ci sono.
11. ⚪ **Mancano dalle mappe** Marte, Venere, Giove, Saturno, Mercurio, Nettuno, Urano (Cap. 8, 11, 25, 27), Nibiru e la Monade (29), Rupes Nigra (14), Ophir e Tarshish (19), la Repubblica Ancestrale (22), le Terre dei Cloni (26), l'Oscurità Esterna e la Barriera Omega (5), Amenti (9) e l'Arcipelago Moai / Rapa Nui II (28). Sulla mappa **Rapa Nui** è invece un impero ostile nel Pacifico del Mondo Conosciuto: i **Moaimen**, che vogliono restaurare Mu.
12. 🔴 **Quasi metà della lore di Map1 non è coperta da nessun documento**. Mancano per esempio Xenonesia, Dishipossu, Geminia, Aljuzur Aldunyawia, Henrettia (solo citata), Kun Lun Sea, Scriviniorta, Apisia, Ketumati, Paititi, le Isole dei Beati, Elysium, Ogigya, Hybremasog, le Avalon e Arthornia, gli imperi Golok e Rapa Nui, e la Tartaria. L'elenco completo è nella sezione 7.

---

## 2. Struttura del mondo (cosmologia e geografia)

| Tema | Cosa dicono i testi | Cosa dicono le mappe | Gravità |
| :--- | :--- | :--- | :--- |
| Forma del mondo | Anelli concentrici: Notum Mundo → Asgardia → Lemuria → Continenti Celesti → Oscurità Esterna → Nibiru (README, Parte I) | Map1 ("The true shape of the world"): **Terra → Atlas → Akupara**, globi impilati. Map2: Terra dentro il Muro, Atlas tra il Muro e l'**Anello Montano**, Akupara fino ai bordi | 🔴 |
| Bordi del mondo | Cap. 20: Foresta Titanica N, Lande Vulcaniche E, Sommerse S, "Arse e Irradiate" O, Gelide NE | Map2: Titanic Forest N, Frozen Wastes NE, Volcanic Wastes E, Abyssal Ocean + **Tiffin Storm** SE, Sunken Wastes S, **Scorched Wastes** SO (con **Iram**, città dalle mille colonne), **Irradiated Wastes** O, **Walls of Asgard** NO (con il portale **Hyperborea** e **Valhalla** oltre le Mura) | 🟡 (le "Arse" e le "Irradiate" sono due lande distinte; mancano le Mura di Asgard, l'Oceano Abissale e la Tempesta) |
| Polo Nord | Cap. 14: Rupes Nigra, montagna magnetica di 33 miglia, Maelstrom | Il centro di entrambe le mappe è un Artico normale. Nessuna Rupes Nigra | ⚪ |
| Altezza del Muro | "2 miglia" (Cap. 2) | Non indicata | ⚪ |
| Posizione dei Cancelli | Non indicata | Map2: **Serpent's Gate a N**, **Tiger's Gate a O**, **Leviathan's Gate a E**, **Sentinel's Gate a SO**. Map1: Serpent's Gate vicino alle colonie russe e coreane, Tiger's Gate di fronte a Rapa Nui, Leviathan's Gate sotto Zerzura | 🟡 (da aggiungere) |
| "First Ring" / "Second Ring" | Il testo usa "anelli" in modo libero | Map1: **First Ring = Antartide** (le terre tra la Terra e il Muro, con le colonie argentine e i Tigreños); **Second Ring / Second Circle = Atlas** | 🟡 |
| Nome della Terra | — | Map1 chiama il mondo "**Pillar Mundi**" (testo di Le Généreux) | ⚪ (spunto) |
| Oceani di Atlas | Cap. 13 "Mari Ancestrali" generici | Map2: Hathornian, Tangaroan, Sirsirian, Neptunian, Ocean of Yam, Ocean of Nu. In Akupara: Bifrost, Calamitous, Mazuic, Carousel, Circumscribed, Empty, Archipelagocean, Farniric, Triumverate, Torrential, Enlightened, Sea of Shadows, Abyssal, Sea of Turan, Thousand Worlds, Timorous, Glacial, Ouroboros, Ocean of Destiny, Terminal, Sea of Monsters, Spotlight Sea | 🟡 |

**Proposta**: riscrivere il diagramma mermaid del README come *Notum Mundo → (Muro) → Atlas → (Anello Montano) → Akupara → (Lande ai bordi)* e spostare i capitoli "planetari" in un'appendice "Oltre le mappe".

---

## 3. Parte I, capitolo per capitolo (Story Bible 1–29)

| Cap. | Problema | Gravità | Proposta |
| :--- | :--- | :--- | :--- |
| Intro | Scoperta del "nonno di Byrd" nel 1830; "le guerre napoleoniche finite con una rivelazione" | 🔴 | Rendere canonico il 1522 (Magellano e la *Trinidad*). Il "nonno di Byrd" diventa la versione ufficiale costruita dal Culto (già impostato nel Cap. 30) |
| 1 | Londra e Parigi come centri pari. Il Vril "contrabbandato dal Nord" | 🟡 / ⚪ | Mappa: la Francia domina (reggenza Talleyrand, Holvenisti) e il Regno Unito è sconfitto, con un'aristocrazia londinese immersa nell'**occulto** (spunto perfetto per la Royal Society). **Il Vril non compare sulle mappe** |
| 2 | Descrizione dei quattro Cancelli (golem d'ottone, vermi dei ghiacci, canale subglaciale, spettri) | 🔴 | Vedi tabella 3.1 |
| 2 | Stazione Zero, "spedizione perduta del XVI secolo" | ⚪ | Può diventare un relitto della **Trinidad** (1522) |
| 3 | Asgardia subito oltre il Muro; Agartha in Asgardia; Valhalla come catena montuosa; Yggdrasil, Occhio di Odino, Città delle Guglie d'Oro | 🔴 | Asgard è in fondo all'anello esterno (NO); Agartha si raggiunge da **Shambala** (Anello Montano N); Valhalla sta oltre le Mura. Ci sono anche **Jotunheimr** ("Tomb of the Titans"), **Alcheringa** ("The Dreamlands") e **Robensonia** |
| 4 | Lemuria "a sud-est, tropicale" | 🔴 | Map2: **Lemuria "The Forsaken Empire"** e **Greater Lemuria "The Fertile Graveyard"** sono a **NE**, vicino alle Frozen Wastes |
| 5 | Barriera Omega, Piramide Nera | ⚪ | Non presenti |
| 6 | Helios Prime/Ra, Necropoli di Anubi, Biblioteca di Thoth, Stige, Giza II, Deserto dello Scorpione | 🔴 / ⚪ | **Anubis = "The Supercolony"** (isola N di Akupara, nella Bay of Boudin); **Thoth = continente nomade di Atlas**; la Biblioteca non è sulla mappa |
| 7 | "Terre Gemini": Castore e Polluce, città speculari, doppelganger | 🔴 | **Geminia = "Prison of the Zhuado"**: continenti gemelli dove tutto nasce a coppie (montagne con due cime, fiumi appaiati, animali gemelli), patria degli **Zhuado** |
| 8 | Marte, Venere, Giove | ⚪ | Assenti |
| 9 | Amenti, Cancello d'Estate | ⚪ | Assenti |
| 10 | Amazzonia con Paititi ed El Dorado | 🔴 | **Amazonia** è una piccola isola dell'anello esterno (NO). **Paititi** = "Land of Empty Towers" (Atlas, vicino a Pitatia: torri di conchiglie di lumaca). **El Dorado** è in **Aten** (rovine e pozzi colonizzati dagli spagnoli, da cui "a volte esce qualcosa") |
| 11 | Giove e Saturno | ⚪ | Assenti |
| 12 | Thule base nazista; Neu-Schwabenland; generatore Vril-Ya | 🔴 | Thule è un arcipelago di megafauna. Neuenschwabenland è la nazione tedesca del Sentinels' Gate ("the Gatekeepers"). Il nazismo è anacronistico nel 1830 |
| 13 | Sargasso, Fossa Abissale, Isola delle Sirene, Balene del Cielo | 🟡 | Usare gli oceani reali delle mappe; Scylla & Charybdis ("Home of the Harpies") può ospitare le sirene |
| 14 | Rupes Nigra, Maelstrom, Paradiso Polare | ⚪ | Assenti |
| 15 | Avalon (Cavalieri Verdi), Hy-Brasil "ogni 7 anni", Thyle rovina ghiacciata | 🟡 | Mappa: **The Avalons** sono **due continenti gemelli** (Camelotiani e Neanderthal Bogb'bo e Khenwug); **Arthornia**; Merlino ha portato Camelot da **Hy-Brasil**; Hy-Brasil è un'isola sacra che si è spostata accanto a **Hybremasog**. Thule ≠ "Thyle" |
| 16 | Hibernia Minor, Svartalfheim, Palude Putrida, Nani contro Leprecauni | 🔴 | Tutti i popoli citati sono **Duendes di Aten** (sezione 4). La guerra tra gnomi e altri popoli esiste, ma ad Aten |
| 17 | Noshyvollo giganti delle steppe; Quiriva città di balsa; Cibola sette città d'oro; Pte-Roi dei Monti Thuleani | 🔴 | Vedi il punto 5 della sintesi. I Pte-Roi potrebbero stare su **Pteraterra** ("The Winged Wilderness") |
| 18 | Shambhala e Shangri-La nelle vette del Mondo Conosciuto | 🔴 | Shambala ("Gates of Agartha") e Shangri-La ("Garden of the Vogelvolk") sono sull'**Anello Montano** |
| 19 | Ophir, Tarshish | ⚪ | Assenti |
| 20 | Lande di confine | 🟡 | Vedi la sezione 2 |
| 21 | Eden, Terra Nova, Greater Lemuria, Athenia, Asclepia | 🟡 | Eden "The Primordial Garden" ✓; **Terra Nova "The Legacy of Suminia"**; Asclepia "The Living Hospital" ✓; **Athenia non esiste** |
| 22 | Repubblica Ancestrale "subito oltre il Muro", Boreal Port | 🔴 / ⚪ | Oltre il Muro c'è Atlas con decine di colonie, non una repubblica di Alti Bianchi |
| 23 | Atlantide che riemerge | 🔴 | "**The Sinking Empire**", a sud, vicino alle Sunken Wastes |
| 24 | Horus: Edfu Prime, Flotta Falco, guerra con Marte | 🟡 | Horus "**The Great Pillar of Akupara**"; le **Ascending Isles** sono "The Stairway to Horus" |
| 25 | Mercurio, Bazar di Argentum | ⚪ | Potrebbe agganciarsi a **Celeria** ("Nature's Racetrack") o **Expressia** ("Circus of the Montane Ring") |
| 26 | Terre dei Cloni | ⚪ | Possibile aggancio: **Oikiosa** ("The Psychic Melting Pot") o **Heterotopia** ("Isles of Defiance") |
| 27 | Nettuno e Urano | ⚪ | Esiste però il **Neptunian Ocean** in Atlas |
| 28 | Arcipelago Moai, Rapa Nui II | 🔴 | Map1: l'**Impero di Rapa Nui** ("Shadow of the Waves") è nel Pacifico della Terra. I **Moaimen** dalla pelle grigia resuscitano i corpi pietrificati degli antenati per restaurare **Mu**; usano sottomarini di legno e delfini d'attacco e presidiano il **Tiger's Gate**. **Mu "The Empire of Stone Men"** è a SE di Akupara |
| 29 | Nibiru, Monade | ⚪ | Assenti |

### 3.1 I quattro Cancelli: testo vs mappa

| Cancello | Story Bible / Bestiario / Oggetti | Map1 | Proposta |
| :--- | :--- | :--- | :--- |
| **Sentinel's** | Ottone, ingranaggi, *Golem Sentinella* | Pianura piatta con migliaia di stagni collegati da canali scavati da **artropodi acquatici**. **Pinguini alti 2,5 m** stanno immobili a intervalli regolari sulla riva e attaccano in modo coordinato e letale chi li disturba; i nativi **Senti** li imitano nei rituali e hanno visioni della "**Ice Woman**". Nazioni: **Neuenschwabenland**, Crown colony (Gran Bretagna), Terra do Fiorde (Portogallo) | Sostituire o affiancare il golem con le "Sentinelle" pinguino. Collegare la Ice Woman alla "Donna sul Muro" del Cap. 30 |
| **Serpent's** | Tunnel di ghiaccio, *Regina dei Vermi dei Ghiacci* | Monticelli simili a stalagmiti; "**serpenti**" acquatici lunghi decine di metri e innocui, che i pesci *preferiscono* come scorta; il popolo **Serpenti** (discendenti di aborigeni tasmaniani, culti di "dèi contorti"). Colonie: Ghiaccio Splendente (post-veneziana, casinò e torri di ghiaccio), Batavia Port, New Porthsmouth (un aristocratico bostoniano occultista), Republic of Soledad, Puerto Lejano, Novo Yakutia, New Poland, Yi Colony, Toulé | Il "verme" può restare come minaccia rara, ma l'ecologia va riallineata |
| **Leviathan's** | Canale subglaciale sommerso, *Leviatano Subglaciale* malvagio | Acque profonde con sbalzi di temperatura. "The Leviathan" è in realtà **una popolazione di balene corazzate** con micro-ecosistemi sul corpo; d'inverno sfondano il mare ghiacciato; hanno un "**gioiello**", organo luminoso che esplode dopo la morte; zone di riproduzione vulcaniche. È **l'unico cancello senza nativi**. Colonie: Earsh Alwahsh (Oman, li venera), Baie de la Bestiole, Lance de l'Empereur, Todesgriffreich (Zerzura: palle di cannone allucinogene), Therionesia, Indie della Bestia, Deniz Kuyruğu, Ny Friesland, Sydindien, Ihozgo | Rendere il Leviatano una bestia e non "neutrale malvagio"; aggiungere il Gioiello del Leviatano come oggetto |
| **Tiger's** | Canyon ventoso, *Spettro delle Brine dai Denti a Sciabola* (non morto) | Regione collinare con **sorgenti calde e vulcani attivi**; **Tigre del Glaciar**: grandi sparassodonti simili a felini che si seppelliscono nel ghiaccio, saltano fuori dall'acqua e resistono alle armi da fuoco. Nativi **Tigeriani** (lame d'ossidiana, cicatrici di caccia); **Tigreño Republiquetas** (caudillos); Vreedzame Kuil, rifugio pirata; minaccia di **Rapa Nui** | Trasformare lo spettro in una bestia (o lasciarlo come variante "fantasma" rara) |

Anche la guida "Superare il Muro" negli Oggetti va aggiornata di conseguenza.

---

## 4. Popoli: testo vs mappa

| Popolo | Testi | Mappa | Gravità |
| :--- | :--- | :--- | :--- |
| **Duendes** (Aten) | Parte II: un unico popolo piccolo e "primitivo" che "sente la partitura"; Parte I: fate irlandesi sparse | Ominidi non sapiens discesi da una specie diminutiva dell'Indonesia, arrivati sull'isola di **Paeriri** 900.000 anni fa e divisi in **4 specie**: **Orc-Brownies** (150 cm, contadini "Brownie" e nomadi "Orc", cavalcano uccelli inetti al volo), **Leprecauni** (90 cm, i più arcaici, isolazionisti, ratti giganti come compagni, oro accumulato in "pentole" comuni), **Goblin** (110 cm, pirati marinai, case sugli alberi), **Gnomi** (100 cm, minatori, barbe curate). Ibridi: **Nani** (130 cm, gnomi e umani mirorolani) e **Hobgoblin** (145 cm, pirati xenonesiani e goblin). Poi i **Semiduendes** | 🔴 |
| **Blemmye** | Region 13: "mostri senza testa" generici. Parte II: "cacciati dagli uomini con la testa" | Creati dall'alieno **Sfath**, che tolse la testa a un popolo di Xenonesia per farlo smettere di decapitarsi. Furono loro a **sterminare** gli umani "con la testa". **Dimorfismo**: *Exalta* (più piccoli, ruoli domestici) e *Bruta* (grandi, ermafroditi, guerrieri e gestanti). Il **Blemmye Barbaro** nasce da un incrocio forzato. Fratellanza con i Prussiani (Einheit, Zerzero-Blemmye) | 🔴 |
| **Zhuado** | Parte II: "superstiti del reset, totalmente alieni" | Nativi di **Geminia**: la prima intelligenza "veramente non umana"; pacifisti, empatici, sempre in contatto fisico con un amico, appendici poco abili; lingua sfumata quasi non verbale; trattati come animali e sterminati dai coloni. Legenda delle "Sapiens–Zhuado relations". Zerzura li ha portati su altre terre come **partner** (Zuadoschatza) | 🔴 |
| **Golok** | Parte II: "cinocefali" | **Impero umano tibetano** (regina-dea, dominato da "giganti dai capelli rossi" detti *Kandahar folk*), vassallo della Birmania, colonie in Aten, Xenonesia, Geminia, Pitatia e Leviathan's Gate | 🔴 |
| **Cinocefali** | Region 13: uomo-cane legale malvagio | Su Pitatia (monti di Pescadores) sono **lemuri bipedi** che imitano gli umani; i Portoghesi cercano di convertirli | 🔴 |
| **Noshyvollo** | Giganti di 2,5–3 m, pastori di mammut, Pietre Cantanti | Umani austronesiani e bantu del **Madagascar**, approdati su Quiriva & Cibola nel 900 d.C.; allevatori di lucertole; fabbri-sciamani | 🔴 |
| **Zhenkilashi** | — | Naufraghi della flotta di **Zheng He** (1420) che hanno sottomesso i Noshyvollo | ⚪ manca |
| **Vogelvolk** | Parte II ✓ (5 specie) | ✓; in più: grandi imperi Choban (**Akrasoog**, **Havichi Horde**, Derrku, Arooii), **Plucked Kingdoms** dei Buzavchis, **Bailarines** (spagnoli rapiti e tenuti come "animali da compagnia" dai Mizrak) | 🟡 da arricchire |
| **Neanderthal** | — | **Khenwug** (Hybremasog e Avalon nord) e **Bogb'bo** (Avalon sud): coltivatori di moscerini e pastori di pinguini; il **Moscerino Benedetto** | ⚪ manca |
| **Mosonoson**, **Kuunluuniaan**, **Bae Noongeor** / **Yaghan**, **Norgri**, **Foshayti**, **Kawegaula**, **Senti**, **Serpenti**, **Tigeriani**, **Mirorolani**, **Whenua Teitei**, **Pzulpipzal**, **Zhungxiani**, **Iñiñik**, **Ehcebasqal** | — | Popoli nativi o creoli con testo dedicato su Map1 | ⚪ mancano |
| **Alti Bianchi / Ancestrali** | Cap. 3 e 22 | Non sulle mappe. Sulla mappa ci sono però i "**tall-white-folk**" venerati dal culto cannibale della Cannibal Coast (Aten), oltre ai **Nephilim** (Amun-Ra; gli Yeti erano i loro servi sotto l'Himalaya) | 🟡 aggancio possibile |

---

## 5. Parte II (PR #1): errori miei da correggere

| Cap. | Errore | Correzione |
| :--- | :--- | :--- |
| 30 | "Atlas prende il nome dalla figura della visione" | Invenzione mia: la mappa non lo dice. Dichiararla come teoria in-game |
| 31 | "Map2 = mappa della Royal Society con le regioni della Parte I su Akupara" | Map2 mostra **sia Atlas sia Akupara**. Le regioni dei Cap. 3–29 che esistono sono quasi tutte su Akupara, molte non esistono affatto |
| 32 | Gli Holvenisti salutano **Napoleone** come il Grande Uomo che guiderà la Francia | Napoleone è stato **assassinato** (l'immagine dell'Uomo Qualunque…). Oggi governa la **reggenza di Talleyrand**. Gli Holvenisti studiano la **fede Ma'alik** di Thoth (Baal ≈ Ragione/Spirito dell'Epoca) |
| 32 | "Enclavi holveniste governano Henrettia" | Non sulla mappa: Henrettia è il porto francese di **Port Henri**, unico scalo sulle "Isole Karmiche" che puniscono l'avidità |
| 33 | Giappone: New Ezo "in Xenonesia e Geminia" | **New Ezo è in Aten**; Xenonesia e Geminia sono le *altre* colonie giapponesi (Dofyroza, Hoshifima, Minamiguchi, Emoyasu-Ryo) |
| 33 | Mancano molte potenze attive su Atlas | Aggiungere: **Russia**, **Portogallo**, **Corea**, **Raj di Sarawak**, **ADEIC** (Anglo-Dutch East India Co.), **Impero Golok**, **Oman**, **Scandinavia**, **Paesi Bassi**, **Repubblica del Mare del Nord**, **Persia safavide**, **Austria**, **Ungheria** (pirati), **Mundaberria** (basca, su Thoth), **Priorato Ospitaliero di Cienmares** (Antillia), **Rapa Nui** |
| 35 | Duendes = un popolo che "sente la partitura" | Vedi la sezione 4. Aggiungere: il nome **Aten** viene da **Qamat** (egiziani esuli che fondarono un impero goblin devoto ad "Akhenaton"); **El Dorado**; i Nani; le colonie francesi gnomiche; la Cannibal Coast |
| 35 | Malinovak "conquistata dagli hobgoblin" | I Malinov **negoziarono** per essere sottomessi anziché massacrati e furono liberati dopo la caduta dell'**Impero delle Stelle Bianche** |
| 37 | "Golok (cinocefali)" | Golok = umani; cinocefali = lemuri bipedi |
| 37 | Mancano Ketumati e Paititi | **Ketumati** ("Land of a Million Walls": gli animali costruiscono muri) e **Paititi** ("Land of Empty Towers": torri di conchiglie di lumaca) completano il tema "costruttori" |
| 38 | Il mistico di Baspiskopolis era un **Doppelganger Gemini** holvenista | Mappa: un mistico **delle Avalon**. Il rituale evocò una vera **entità eterea** che prese il ruolo dell'angelo |
| 39 | Thoth "vaga attorno all'Anello Montano"; "si staccò dal vicino" | Gira attorno al Secondo Mondo a **latitudine costante**, **1.500 anni per giro**; 37 milioni di anni fa faceva parte dell'Antartide ("la Parede") |
| 39 | "Stato neo-cartaginese, poi Repubblica evangelica di Andolont" | Prima gli **Yaghan** (7.500 anni fa, poi Bae Noongeor), poi i Cartaginesi (**Foshayti**), poi i **Norgri** (scandinavi passati dal vortice delle Bermuda), poi il **regno norgri di Andolont**, ora l'**Impero Makamazuh** con la fede evangelica **Ma'alik** |
| 39 | "Mundaberria stato pirata" | **Nazione basca su Thoth** che si espande usando pirati e coloni scaricati: Antillia, Eaux Maldantes, il vulcano di **Ogigya** |
| 39 | Il parassita "conquista ogni animale che tocca" (minaccia futura) | Sulla mappa **ogni** animale di Antillia, **umani compresi**, lo porta già. Forma "*homemaker*", centinaia di stadi vitali. In Sardegna formaggio contaminato dalle larve |
| 40 | Blemmye, Zhuado, Golok | Vedi la sezione 4 |
| 41 | "Amun-Ra sulla Costa Comatosa" | Sono due luoghi diversi: **Comatose Coast "The Dominion of Sleep"** e **Amun-Ra "Stronghold of the Nephilim"** |
| 41 | Iram "sepolta nel vetro"; Skycaverns "sotto la Foresta Titanica"; Polybius e Weldrhom "menti senza corpo"; Ascending Isles "pietre fluttuanti" | Dettagli inventati da me: la mappa dà solo i sottotitoli (*City of a Thousand Pillars*, *Labyrinth of the Glidelings*, *Psychonauts' Oasis*, *Destiny Manifest*, *Stairway to Horus*). Da segnalare come invenzioni |
| Arco | "Il Muro è stato aperto dall'esterno" | Compatibile, ma va ricollegato alla **Ice Woman** dei Senti |

---

## 6. Bestiario e Oggetti

### 6.1 Schede in conflitto con la mappa
| Scheda | Problema | Gravità |
| :--- | :--- | :--- |
| Golem Sentinella, Regina dei Vermi, Leviatano Subglaciale, Spettro delle Brine | Vedi la tabella 3.1 | 🔴 |
| Blemmyae (Region 13) | Spaventosi e "da combattimento"; mancano Exalta/Bruta e il Blemmye Barbaro | 🟡 |
| Cinocefalo (Region 13) | Uomo-cane legale malvagio vs lemure bipede imitatore | 🔴 |
| Leprecauno, Orc-Brownie, Gnomo, Hobgoblin (Region 14) | Taglie e tratti diversi dalla mappa (vedi la sezione 4). L'Orc-Brownie "pulizia aggressiva caotico malvagio" non c'entra con i Brownie agricoltori | 🔴 |
| Nomade Noshyvollo, Marinaio di Quiriva, Guardia d'Oro Cibolan (Region 15) | Vedi la sezione 4 | 🔴 |
| Stregone di Thule (Region 11) | Thule non è occultista | 🔴 |
| Guerriero di Pietra di Mu | Compatibile, ma i Moaimen di Rapa Nui sono il ponte narrativo mancante | 🟡 |
| Parte II: Duende, Residuo Zhuado | Vedi la sezione 5 | 🔴 |

### 6.2 Creature della mappa senza scheda
Tigre del Glaciar · Pinguino Sentinella (2,5 m) · Serpente del Serpent's Gate · Leviatano corazzato (balena) · Delfino d'attacco di Rapa Nui · Moaiman · Foca razziatrice xenonesiana · Exalta / Bruta / Blemmye Barbaro · Zhuado · Supremosaurus (sauropode cornuto di Apisia) · Baochaud (il più grande animale delle isole di Thoth) · Weed-Wacking Wanderer (sauropode di Pitatia) · Pangolino gigante · Coccodrillo delle buche di sabbia di Pitatia · Gyungechus (coccodrillo simbionte del parassita) · Cane Su'to · forma "homemaker" del parassita · **Chupacabra** (importati dagli spagnoli per cacciare i Duendes; il morso fa mutare) · **Ningen** (forma di terra e d'acqua, sul Muro) · Dzhotxoria (pinguino da pascolo) · Eizvelugi (pinguino dalle pinne-lama) · Moscerino Benedetto · Dobhar-chú (re delle lontre) · Neanderthal Khenwug e Bogb'bo · Cavaliere Avaloniano · ratto gigante dei leprecauni · uccello da monta degli Orc-Brownie · Orso Grigio di Thule e megafauna di Thule (elefantini, bradipi, rinoceronti, ippopotami, "uomo-scimmia") · Yeti e Nephilim · verme gigante e cavallo-drago della Tartaria · Mokele Mbembe · lucertole di Quiriva (shedskin, tailfruit, lucertola da tatuaggio, lucertola di lusso) · Likhupod · segugio barbuto di Thoth · Spudmen di Potatopia · "Globster" e bestia titanica di Eaux Maldantes · uccelli spazzini di Ogigya · Gewirrbeaste (✓ già fatto).

### 6.3 Oggetti della mappa senza scheda
**Gioiello del Leviatano** · **Nettare Ogigiano** · **Excalibur** (artefatto venuto da oltre il Muro) · manufatti alieni di **Scriviniorta** · cristalli di **Dazhboga** · prodotti di lucertola (carta di pelle di shedskin, inchiostro di lucertola da tatuaggio) · **Erba dei Sogni di Thoth** · palle di cannone allucinogene di Zerzura · conchiglie ringiovanenti di **Ryukyu** · stivali di pelle di serpente del Serpent's Gate · "pentole" d'oro dei leprecauni · lama d'ossidiana tigeriana · fuoco sacro Ma'alik.

---

## 7. Contenuti di Map1 con testo descrittivo non coperti dai documenti

**Mondo Conosciuto (riquadri "Notum Mundo")**: Haiti di Toussaint I · Trinita e Tobago (Compagnia genovese) · Perù y Charcas (monarchia inca) · Gran Colombia · Brasile · Hawaii (protettorato russo) · Repubblica delle Pampas (Dandolo, "città dei coltelli") · Argentina (colonia Marambio in Antartide) · Francia (Holvenisti, reggenza) · Regno d'Italia (Murat) · Portogallo (guerra civile) · Russia · Austria (serragli di creature del Secondo Anello) · Scandinavia (neopaganesimo norreno) · Sardegna (quarantena) · Repubblica di Prussia · Paesi Bassi · Svizzera (Reasoncult) · Confederazione del Reno (mostri nelle foreste) · Mare del Nord · Ducato di Varsavia · Impero Sikh · Persia · Oman · Egitto · Impero Ottomano · Zazzau · **Impero Golok** · **Orda Blu della Grande Tartaria** (il "Cancello Sacro" nell'Himalaya) · Giappone, Corea, Sarawak, ADEIC, dinastie Ming, Wei e Shun · Fiji maratha · **Ryukyu** (fonte di giovinezza) · Aotearoa · **Impero di Rapa Nui** · l'**Isola di Man scomparsa nel 1656** (su Map2 è "Isle of Mann, the Castaway Island").

**Atlas**: Xenonesia ("Circle of Invasion") · Dishipossu ("The Phantom Guerella") · Geminia · Aljuzur Aldunyawia ("The Earthly Islands", inquietantemente normali) · Neu Nestoria · Henrettia · Kun Lun Sea ("The Slow Burn": tutto rallenta, si vive 150 anni) · Scriviniorta (megacittà sepolta) · Paeriri · Kaipuke · Motuputua · Apisia · Saguenay · Sowhaka · Ehcebasqal · Ketumati · Paititi · Quiriva & Cibola · **Isole dei Beati** (Le Généreux, Eilfaeri, Tapis de Vigne, Bamboucéleste, Eaux Maldantes, Potatopia, Dazhboga) · **Elysium** (continente sospeso sopra le nuvole, legato al suolo da "tether" vegetali) · Ogigya (vulcano vivo che divora) · Hybremasog e Hy-Brasil · Avalon e Arthornia · Antillia (con Cienmares) · le isole al seguito di Thoth · Thule (arcipelago di megafauna).

**Solo etichette su Map2** (in Atlas, senza descrizione su Map1): Pteraterra, Expressia, Cockaigne, Celeria, Arcadia, Fraternitas, The Oblivion Isles, Nysa, Doveland ("God's Blindspot"), The Chinvatian Isles ("Cities of the Giants"), Alpheos ("The Endless Rivers"), New Caribbea ("**Embassies of Akupara**"), Canals of Aken, Bay of Boudin, Indigo Caverns, Amphetamina.

**Solo etichette su Map2** (Akupara): Refijia, Namastatia, Sequoya, Oracula, Yakuruna Seaforest, Umurangi, Formosa Ultima ("Land of the Broken Moon"), Patmos, Oikiosa, Singularis, Shin Deep Sea, Heterotopia, Garden Isles, Inunaki Islands, Cup of Poseidon, Panoptica, Bigel, Spreinesia, Niflheim ("Land of the Six Gates"), Comatose Coast, Psychonographa ("The Phantom Library": candidata ideale per la Biblioteca di Thoth), Luscanesia, New Taured, Siwasiguo, Lālā, Mountains of Kong, Aurora, Draconic Isles, Scylla & Charybdis, Polybius, Macromicronesia, Minerva ("Croatoan"), Eiwass, Nuit, New Cahokia, Xia, Ü ("Land of the Monopods"), Abraxas, Peyi Dwòl, Jotunheimr, Robensonia, Alcheringa, Maria Theresa Reef, Hyperborea.

---

## 8. Coerenza interna e tra le lingue

- **Statistiche IT/EN**: ho confrontato tutti i dadi, le CD e i bonus di attacco tra le versioni: **coincidono**.
- **Tipi di creatura in italiano non uniformi**: *monstrosity* è tradotto "Aberrazione" (Regina dei Vermi, Leviatano), "Abominio" (Doppelganger, Kraken, Predatore Mutato) e "Mostruosità" (Parte II). Nel manuale italiano ufficiale il termine è "mostruosità". Refuso: "**Piante** grande" (Pianta Carnivora Venusiana).
- **"Region N" negli Oggetti** indica il numero di *capitolo* della Story Bible (es. Asgardia "Region 3", Ancestral Republic "Region 22"), ma nel Bestiario "Region" ha un'altra numerazione (Asgardia = Region 2, Repubblica Ancestrale = Region 20). Conviene scrivere "Capitolo N".
- **Rupes Nigra**: "33 miglia di **larghezza**" (Story Bible) contro "picco alto 33 miglia" (Oggetti).
- **Schede incomplete**: molte schede della Parte I non hanno caratteristiche né Grado di Sfida (es. Osservatore, Fenice, Kraken Celestiale). Non è un problema di mappa, ma per giocare servono.
- **README**: il diagramma mermaid e le "Key Regions" seguono la vecchia cosmologia (sezione 2).

---

## 9. Priorità consigliate

1. **Correggere la Parte II** (sezione 5) prima del merge della PR #1: è poco lavoro e rimuove errori introdotti da me.
2. **Riallineare cosmologia e storia** (Intro, Cap. 1–3, README): definisce tutto il resto.
3. **Riscrivere i Cancelli** (Cap. 2, le 4 schede del Bestiario e la guida negli Oggetti).
4. **Riposizionare i Cap. 15, 16 e 17** su Avalon, Aten e Quiriva & Cibola, che esistono e sono ricchi di dettagli.
5. Decidere cosa fare dei capitoli **⚪ senza riscontro** (pianeti, Nibiru, Ophir…): tenerli come "Oltre le mappe" (Parte III / Akupara profonda) oppure agganciarli a luoghi reali della mappa (sezioni 3 e 7).
6. Aggiungere i **capitoli mancanti** di Map1 (sezione 7) e le **schede** della sezione 6.2.
