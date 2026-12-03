<div align="center">

# 🐍 Matopeli

**Klassinen matopeli Pythonilla ja PySide6:lla**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/PySide6-Qt%206-41CD52?logo=qt&logoColor=white)
![Platform](https://img.shields.io/badge/alusta-Windows-0078D6?logo=windows&logoColor=white)

*TITE25 OHPE -kurssin harjoitustyö*

</div>

---

## 📖 Sisällys

- [Kuvaus](#-kuvaus)
- [Ominaisuudet](#-ominaisuudet)
- [Asennus](#-asennus)
- [Pelaaminen](#-pelaaminen)
- [Pelimekaniikka](#-pelimekaniikka)
- [Projektin rakenne](#-projektin-rakenne)
- [Koodin rakenne](#-koodin-rakenne)
- [Kehityshistoria](#-kehityshistoria)
- [Tunnetut rajoitukset](#-tunnetut-rajoitukset)

---

## 🎯 Kuvaus

Matopelissä ohjataan matoa ruudukolla ja syödään omenoita. Jokainen omena kasvattaa matoa ja tuo pisteen. Peli päättyy, jos mato törmää pelialueen reunaan tai omaan häntäänsä. Mitä enemmän pisteitä, sitä nopeammin mato liikkuu.

Projekti on toteutettu kurssin harjoitustyönä, ja ominaisuudet on lisätty vaiheittain GitHubin issueiden, feature-haarojen ja pull requestien avulla.

## ✨ Ominaisuudet

| | Ominaisuus | Kuvaus |
|---|---|---|
| 🏁 | **Aloitusruutu** | Peli alkaa mistä tahansa näppäimestä |
| 🍎 | **Omenat** | Ilmestyvät satunnaiseen vapaaseen ruutuun |
| 📏 | **Kasvava mato** | Mato pitenee jokaisesta syödystä omenasta |
| 🔢 | **Pistelasku** | Pisteet näkyvät vasemmassa yläkulmassa |
| ⚡ | **Vaikeustasot** | Nopeus kasvaa 10 % joka viidennen pisteen kohdalla |
| 💀 | **Game Over** | Törmäys seinään tai itseensä päättää pelin |
| 🔁 | **Uusi peli** | Uusi peli alkaa näppäimen painalluksella |
| 🔊 | **Äänet** | Lyhyt piippaus syödessä, pidempi pelin päättyessä |
| 🎨 | **Grafiikka** | Pyöreä, hännästä kapeneva mato silmineen ja kielineen; varrellinen ja lehdellinen omena |

## 🛠 Asennus

### Vaatimukset

- **Python 3.10+** (kehitetty Python 3.13:lla)
- **PySide6**
- **Windows** – äänet käyttävät Windowsin `winsound`-moduulia

### Vaiheet

```bash
# 1. Kloonaa repositorio
git clone https://github.com/haverimiku/tite25_ohpe.git
cd tite25_ohpe

# 2. (Valinnainen) Luo ja aktivoi virtuaaliympäristö
python -m venv .venv
.venv\Scripts\activate

# 3. Asenna riippuvuudet
pip install PySide6

# 4. Käynnistä peli
python matopeli.py
```

## 🎮 Pelaaminen

| Näppäin | Toiminto |
|:---:|---|
| <kbd>←</kbd> | Käänny vasemmalle |
| <kbd>→</kbd> | Käänny oikealle |
| <kbd>↑</kbd> | Käänny ylös |
| <kbd>↓</kbd> | Käänny alas |
| mikä tahansa | Aloita peli / uusi peli Game Overin jälkeen |

> 💡 **Vinkki:** Mato ei voi kääntyä suoraan vastakkaiseen suuntaan, joten et voi vahingossa törmätä omaan kaulaasi.

## ⚙️ Pelimekaniikka

| Asetus | Arvo |
|---|---|
| Pelialue | 20 × 15 ruutua |
| Ruudun koko | 20 px |
| Aloitusnopeus | 300 ms / askel |
| Nopeutus | −10 % viiveestä joka 5 pisteen välein (5, 10, 15, …) |
| Madon aloituspituus | 3 palaa |
| Syöntiääni | 800 Hz, 200 ms |
| Game Over -ääni | 1000 Hz, 500 ms |

Pelialueen kokoa voi muuttaa tiedoston alussa olevilla vakioilla:

```python
CELL_SIZE = 20    # ruudun koko pikseleinä
GRID_WIDTH = 20   # ruutuja vaakasuunnassa
GRID_HEIGHT = 15  # ruutuja pystysuunnassa
```

## 📁 Projektin rakenne

```
tite25_ohpe/
├── matopeli.py   # Pelin koko lähdekoodi
├── taskit.txt    # Kurssin tehtävänannot (#1–#11)
└── README.md     # Tämä tiedosto
```

## 🧩 Koodin rakenne

Peli on toteutettu yhtenä `SnakeGame`-luokkana, joka perii Qt:n `QGraphicsView`-luokan. Pelisilmukkaa ajaa `QTimer`.

| Metodi | Tehtävä |
|---|---|
| `__init__` | Luo näkymän ja ajastimen, näyttää aloitusruudun |
| `init_screen` | Piirtää aloitustekstin |
| `start_game` | Alustaa madon, ruuan, pisteet ja nopeuden |
| `keyPressEvent` | Käsittelee pelin aloituksen ja suunnanvaihdot |
| `update_game` | Liikuttaa matoa, tarkistaa törmäykset ja syömisen |
| `spawn_food` | Arpoo omenalle vapaan ruudun |
| `print_game` | Piirtää koko pelitilanteen uudelleen |
| `draw_snake` | Piirtää madon rungon, pään, silmät ja kielen |
| `draw_food` | Piirtää omenan liukuvärillä, varrella ja lehdellä |

## 📜 Kehityshistoria

Ominaisuudet on toteutettu tiedoston [`taskit.txt`](taskit.txt) tehtävien mukaisessa järjestyksessä:

| # | Tehtävä | Tila |
|:---:|---|:---:|
| 1 | Pelialueen rajat | ✅ |
| 2 | Syötävien pallojen lisäys | ✅ |
| 3 | Ruuan syönti | ✅ |
| 4 | Pistelaskenta | ✅ |
| 5 | Madon kasvatus | ✅ |
| 6 | Aloitusruutu | ✅ |
| 7 | Game Over -teksti | ✅ |
| 8 | Vaikeustason kasvatus | ✅ |
| 9 | Uuden pelin aloitus | ✅ |
| 10 | Äänet | ✅ |
| 11 | Värit | ✅ |
| – | Paranneltu grafiikka | ✅ |

## ⚠️ Tunnetut rajoitukset

- **Vain Windows:** `winsound` ei ole saatavilla macOS:llä tai Linuxilla, joten peli ei käynnisty niillä sellaisenaan.
- **Ei pause-toimintoa** eikä parhaan tuloksen tallennusta.

---

<div align="center">

Tehty osana **TITE25 OHPE** -kurssia 🎓

</div>
