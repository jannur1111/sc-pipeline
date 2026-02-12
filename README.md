# Supply Chain analytiikka – demo

Tämä GIT repository sisältää demon toimitusketjun analytiikasta, jossa tarkastellaan jakelutoimitusten onnistumista tietyllä ajanjaksolla. Demossa käytetyt teknologiat: Python, SQL, Snowflake, DBT, Github ja lopuksi tehty pieni raportti PowerBI:llä. 

README -tiedoston lopusta löytyy screenshot dashboardista, repon docs/ kansioon lisätty:
- .pdf tiedosto dashboardista
- screenshot Snowflakesta

Demon tarkoituksena on demonstroida pienellä mittakaavalla nykyaikaisia data engineering- ja analytics engineering parhaita käytäntöjä sekä näyttää, miten suht helposti Python generoidulla raakadatalla DBT:n ja Snowflaken avulla saadaan muodostettua raportointia liiketoimintatarpeisiin. 

---

## Arkkitehtuurin yleiskuva

Demo noudattaa modernia ELT- ja medallion-arkkitehtuuria:

**Python → Snowflake (bronze) → dbt (silver & gold) → Power BI**

### Kerrokset

- **Lähdedata (Python generoitu)**
  - Generoidaan Python scriptillä demoon haluttu lähdedata
  - Datan lataus Snowflaken pronssitauluihin

- **Bronze**
  - Raakadatan tallennus
  - Rakenteet vastaavat lähdejärjestelmiä

- **Silver**
  - Datan puhdistusta, standardisointia ja rikastusta
  - Liiketoimintasääntöjen soveltaminen
  - Yhdenmukaistetut dimensiot

- **Gold**
  - Raportointivalmiit fakta- ja dimensiomallit
  - Star scheemaan perustuva rakenne
  - KPI laskentaa ja rikastusta SLA mittareilla

---

## Projektin rakenne
```
.
├── docs/                   # Screenshotit: PowerBI dashboard, Snowflake
├── data/
│   ├── source_data_gen.py  # Generoidaan python scriptillä haluttu lähdedata .csv tiedostoihin
│   ├── snowflake_load.py   # Lähdedatan lataus Snowflakeen, yhdistetään Snowflakeen, ladataan .csv tiedostot Snowflaken pronssitauluihin
│   └── .csv tiedostot      # Demossa käytetty lähdedata (generoitu)
├── dbt/
│   ├── models/
│   │   ├── bronze/         # Lähdemäärittelyt
│   │   ├── silver/         # Putsatut ja standardoidut mallit, lisätty hieman liiketoimintalogiikkaa
│   │   └── gold/           # Raportointivalmiit faktat ja dimensiot kultatasolle
│   └── schema.yml          # Dokumentaatiota ja dbt-testit
└── README.md
```