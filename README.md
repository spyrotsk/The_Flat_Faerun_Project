# 🧭 The Flat Faerûn Project

[![D&D 5e Compatible](https://img.shields.io/badge/D%26D%205e-Compatible-crimson.svg?style=for-the-badge&logo=dungeons-and-dragons)](https://dnd.wizards.com/)
[![Genre Steampunk](https://img.shields.io/badge/Genre-Steampunk%20%7C%20Fantasy%20%7C%20Cosmic%20Horror-orange.svg?style=for-the-badge)](https://en.wikipedia.org/wiki/Steampunk)
[![Languages En/It](https://img.shields.io/badge/Languages-English%20%7C%20Italiano-blue.svg?style=for-the-badge)](README_IT.md)

Welcome to **The Flat Faerûn Project**, a conspiratorial, steampunk, and high-fantasy campaign setting for **D&D 5e**. Set in an alternate **1830 AD**, this world explores the boundless possibilities of an Infinite Earth composed of vast concentric rings, ancient gods, clockwork conspiracies, and cosmic observers.

---

## 📖 Introduction: The Great Expedition

The year is 1830. The Napoleonic Wars did not end with a whimper, but with a revelation. A secret cartographer for the Crown discovered that the Earth does not end at the poles. The ice is merely a barrier—a **"Summer Gate"** to vast habitable continents beyond the known horizon.

In this campaign, players embark as members of **"The Flight of the Eagle"**, a secret international expedition aboard the experimental steam-airship *Aetherius*. Their mission: cross the Antarctic Ice Wall through one of its four perilous passages—**"The Sentinel's Gate"**, **"The Serpent's Gate"**, **"The Leviathan's Gate"**, or **"The Tiger's Gate"**—map the Unknown World (*Ignotum Mundo*), and secure its mystical resources before rival factions or the enigmatic **"Round Earth Cult"** can sabotage the journey.

---

## 📁 Repository Structure

*   **[`/English`](English)**: Primary campaign documents in English.
    *   [**`Story_Bible.md`**](English/Story_Bible.md): The campaign setting guide, detailing 56 chapters in three parts: Part I, the Royal Society's chronicle (Chapters 1–29, aligned with the maps; the Society's code-names are tied to real places); Part II, *The Atlas Cycle* (Chapters 30–41: the Black Moon, Holvenism, the powers of 1830, Zerzura, Aten, the Vogelvolk, Pitatia, Thoth); Part III, *The Atlas Gazetteer* (Chapters 42–56: every other land described on Map1).
    *   [**`Monster_Manual.md`**](English/Monster_Manual.md): Custom bestiary featuring ready-to-use D&D 5e stat blocks for every region.
    *   [**`Items_and_Materials.md`**](English/Items_and_Materials.md): Reference guide for special steampunk gear, metals, and magic items.
*   **[`/Italian`](Italian)**: Original campaign documents in Italian.
    *   [**`Story_Bible.md`**](Italian/Story_Bible.md): La guida ufficiale della campagna in italiano.
    *   [**`Monster_Manual.md`**](Italian/Monster_Manual.md): Il bestiario completo con schede statistiche in italiano.
    *   [**`Oggetti_e_Materiali.md`**](Italian/Oggetti_e_Materiali.md): La guida di riferimento per oggetti speciali e materiali rari.
*   **`Map1.jpg` / `Map2.jpg`**: High-resolution maps. `Map1.jpg` ("AD 1830 – The Flight of the Eagle") describes the nations and peoples of Atlas and the Known World in 1830; `Map2.jpg` ("The World Beyond the Ice Wall") shows the whole system: Earth, Atlas and Akupara. See also [`docs/Verifica_Mappe.md`](docs/Verifica_Mappe.md), the map consistency audit (Italian).

> [!NOTE]
> **Map credits**: both maps come from the collaborative worldbuilding project "The World Beyond the Ice Wall" (DeviantArt, Ohawhewhe and co-authors: Dishwasherpossum, Mate888, Indigo, GlarnBoudin, Tiffinstorm, Scriv, Somebody-someone, Bizarroland, Strawguy, Boredombear). Part II adapts the lore printed on `Map1.jpg`.

---

## 🗺️ Cosmology of the Infinite Earth

The explorers learned that the Earth sits atop a stack of ever larger globes. Seen from above (Map2) they look like concentric rings:

```mermaid
graph TD
    A[Known World / Notum Mundo] -->|Antarctica, the First Ring| B[The Ice Wall and its Four Gates]
    B -->|Serpent's, Tiger's, Leviathan's and Sentinel's Gates| C[Atlas, the Second Globe: Aten, Zerzura, Pitatia, Geminia, Thoth...]
    C -->|The Montane Ring: Shambala, Shangri-La, New Caribbea| D[Akupara: Asgard, Lemuria, Horus, Amun-Ra, Mu, Atlantis...]
    D -->|The Wastes at the edge of the world| E[Walls of Asgard, Titanic Forest, Frozen, Volcanic, Sunken, Scorched and Irradiated Wastes]
    E -.->|Keeper secrets at the edge| F[Panoptica, the Spotlight Sea, the eye of the Tiffin Storm: Nibiru]
```

### 🧭 Key Regions & Rings
*   **The Ice Wall**: A two-mile wall encircling the Earth and Antarctica, opened in 1522; four gates, each an ecosystem with its own people.
*   **Atlas**: The second globe, carved up by the colonial powers of 1830, where each region obeys a single "paradigm": the noise of Aten, the hallucinations of Zerzura, the builder-animals of Pitatia, the pairs of Geminia, the wandering continent of Thoth.
*   **The Montane Ring**: The mountain wall between Atlas and Akupara, home of Shangri-La and the Vogelvolk, and of Shambala, the Gates of Agartha.
*   **Akupara**: The vast outer realm, where the laws of reality barely apply: Asgard, Lemuria, Horus, Amun-Ra, Mu, Atlantis and hundreds of other lands.
*   **The Society's Code-Names**: The Royal Society calls some lands "Mars", "Saturn", "Ophir" or "Nibiru"; Part I says which real places on the maps they are (Umurangi, Eiwass, Port Rothschild, the eye of the Tiffin Storm…).

---

## 👾 Custom Bestiary Highlights

The setting's [**Monster Manual**](English/Monster_Manual.md) provides fully balanced creature statistics custom-made for the campaign. Here is a brief preview:

| Monster | Type | Challenge & Behavior | Region |
| :--- | :--- | :--- | :--- |
| **Clockwork Assassin** | Construct | Swift brass killers that self-destruct upon defeat. | Known World |
| **Terror Mammoth** | Beast | Gargantuan megafauna that tramples targets in their path. | Asgard (Akupara) |
| **Ancestor Giant (Tall Whites)** | Giant | Noble guardians who wield psychic auras and solar spears. | Asgard (Akupara) |
| **Saurian Warrior** | Humanoid | Lizardfolk soldiers utilizing coordinated pack tactics. | Lemuria |
| **Observer (Grey Keeper)** | Aberration | Psionic observers monitoring the borders of the simulation. | Outer Darkness |
| **Anubian Guard** | Humanoid | Jackal-headed soldiers immune to fear and blessed with soul sight. | Egyptian Continents |
| **Celestial Kraken** | Aberration | A gaseous, levitating aerial kraken exhaling freezing frost. | Heavy Realms |
| **Living Moai** | Construct | Ancient basalt monoliths firing high-intensity radiant eye beams. | Moai Archipelago |

---

## 🛠️ Running the Campaign

> [!TIP]
> **Modular Design:** Dungeon Masters can run this setting as a grand 1-to-20 level exploration campaign, or pick individual rings/chapters to serve as exotic demiplanes in any homebrew D&D setting.

### 🎭 Core Themes
1.  **Exploration & Survival**: Manage your crew's resources, ship integrity, and temperature controls aboard the *Aetherius*. Since traditional compasses fail beyond the Ice Wall, players must rely on ancient star charts and celestial navigation.
2.  **Steampunk Vril Tech**: Smuggle and refine "Vril", a mysterious radioactive mineral from the outer rings used to power electric sabers, gravity shields, and advanced airships.
3.  **Cosmic Conspiracies**: Engage in a shadowy cold war between the *Royal Society of Aether*, the *Round Earth Cult* (who kill to keep the flat plane a secret), and the cosmic *Keepers* who manage the simulation.

---

## 🌍 Multilingual Support / Supporto Multilingua

This project is fully available in both English and Italian. 

*   **🇬🇧 English version**: You can find all campaign materials in the [`/English`](English) directory.
*   **🇮🇹 Versione Italiana**: Per la documentazione in italiano, leggi il [**README in Italiano (README_IT.md)**](README_IT.md) o visita la cartella [`/Italian`](Italian).

---

*🧭 Safe travels, seekers of truth. May the ether winds guide your airship safely beyond the edge of the known world!*
