# De stridbara svenskarna - Dashboard Prototype

En interaktiv visualisering av arbetarrörelsen i Sverige 1820-1940.

**⚠️ VARNING: Detta är en prototyp med genererad mockdata - INTE verklig historisk data.**

## Om projektet

Detta är en dashboard-prototyp utvecklad för projektet [Contentious Gatherings](https://www.contentiousgatherings.se/). Dashboarden visar hypotetiska händelser från den svenska arbetarrörelsen under perioden 1820-1940.

### Teknisk implementation

- **Klientbaserad SQLite-databas**: Hela databasen laddas i webbläsaren med sql.js (SQLite kompilerat till WebAssembly)
- **Statisk sajt**: Ingen backend behövs - perfekt för GitHub Pages
- **Visualiseringar**: D3.js för grafer, Leaflet för kartor
- **Data**: 2000 genererade händelser med realistisk temporal distribution (toppar kring 1880 och 1910)

## Live Demo

Sajten publiceras via GitHub Pages: `https://[username].github.io/[repo-name]/`

## Lokal utveckling

```bash
# Starta en lokal HTTP-server
python -m http.server 8000

# Öppna webbläsaren på http://localhost:8000
```

**OBS:** Du måste använda en HTTP-server (inte file://) eftersom webbläsaren behöver hämta test.db via HTTP.

## Databasstruktur

- **13 händelsetyper**: Strejk, Fackföreningsmöte, Politisk manifestation, Lockout, Demonstration, etc.
- **30 platser**: Stockholm, Göteborg, Malmö + historiskt viktiga orter (Norberg, Sundsvall, Kramfors, etc.)
- **2000 händelser**: Distribuerade 1820-1940 med viktad fördelning
- **Svenska aktörer**: LO, SAP, olika fackförbund, folkrörelser

## Återskapa databasen

```bash
# Aktivera virtual environment
source .venv/bin/activate

# Installera dependencies
pip install -e .

# Kör seeder
python src/seed_database.py
```

Detta skapar `test.db` med ny mockdata.

## Licens

Detta projekt är licensierat under **Creative Commons Attribution 4.0 International (CC-BY 4.0)**.

Du är fri att:
- Dela och sprida materialet
- Anpassa och bygga vidare på materialet

Under följande villkor:
- **Erkännande**: Du måste ge lämpligt erkännande, ange en länk till licensen och ange om ändringar gjorts.

Se [LICENSE](LICENSE) för fullständiga villkor eller besök: https://creativecommons.org/licenses/by/4.0/

## Projektets webbplats

Mer information om Contentious Gatherings-projektet: https://www.contentiousgatherings.se/

## Ansvarsfriskrivning

Denna prototyp innehåller **genererad mockdata** och representerar inte verkliga historiska händelser. Data har genererats för att demonstrera dashboardens funktionalitet och använder realistiska svenska ortnamn och organisationsnamn från arbetarrörelsens historia, men alla specifika händelser, datum och relationer är fiktiva.
