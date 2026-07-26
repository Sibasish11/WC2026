# WC2026 — FIFA World Cup Historical Match Data (1930–2022)

Scraped historical FIFA World Cup match data from Wikipedia, covering every tournament from **1930 to 2022**.

The dataset includes fixtures, results, and team information (home & away) for all matches across 22 World Cups.

## Dataset

| File | Description |
|------|-------------|
| `world_cup_matches_1930_2022.csv` | Complete match data from 1930–2022 |
| `world_cup_2014_results.csv` | Sample / intermediate results for 2014 |

### Columns

| Column | Description |
|--------|-------------|
| `Year` | World Cup year |
| `Home Team` | Home / first-listed team |
| `Score` | Final score (includes a.e.t. where applicable) |
| `Away Team` | Away / second-listed team |

**Sample rows:**

```csv
Year,Home Team,Score,Away Team
1930,France,4–1,Mexico
1930,Argentina,1–0,France
1930,Uruguay,4–2,Argentina
2014,Germany,1–0(a.e.t.),Argentina
2022,Argentina,3–3(a.e.t.),France
```

## Project Structure

```
WC2026/
├── main.py                          # Web scraping script
├── page.html                        # Saved Wikipedia page (optional)
├── world_cup_matches_1930_2022.csv  # Full historical dataset
├── world_cup_2014_results.csv       # 2014 sample data
└── LICENSE                          # MIT License
```

## How the Data Was Collected

The script (`main.py`) scrapes the official Wikipedia pages for each FIFA World Cup:

```
https://en.wikipedia.org/wiki/{year}_FIFA_World_Cup
```

It extracts match information from the `footballbox` elements using:

- **requests** – HTTP requests
- **BeautifulSoup** – HTML parsing
- **pandas** – DataFrame creation & CSV export

A short delay is added between requests to be respectful to Wikipedia’s servers.

## Setup & Usage

### 1. Clone the repository

```bash
git clone https://github.com/Sibasish11/WC2026.git
cd WC2026
```

### 2. Install dependencies

```bash
pip install pandas requests beautifulsoup4 lxml
```

### 3. Run the scraper (optional)

```bash
python main.py
```

This will re-scrape all tournaments and overwrite `world_cup_matches_1930_2022.csv`.

> **Note:** The CSV files are already included, so you can use the data directly without running the scraper.

## Use Cases

- Historical analysis of World Cup results
- Feature engineering for match prediction models
- Studying home/away performance trends
- Building dashboards or visualizations
- Training data for machine learning projects related to the 2026 World Cup

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

**Author:** [Sibasish Padhihari](https://github.com/Sibasish11)

Data source: [Wikipedia – FIFA World Cup](https://en.wikipedia.org/wiki/FIFA_World_Cup)
