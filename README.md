India, with 29 million GitHub developer accounts, is closing on the US (35 million) and added more in the past year. How many GitHub developer accounts each country has every quarter since 2020, and how many developers push code in each major programming language. From GitHub's Innovation Graph, updated quarterly.

## What stands out

- **India is catching the US.** India had 29.0 million GitHub developer accounts in mid-2026 and the US 35.1 million. India added 8.5 million in the year, the US 7.9 million; since 2020 India's count has grown sevenfold, the US's 3.6-fold.
- **More developers code in Python and JavaScript in India than in the US.** 908,000 developers in India pushed Python code in the second quarter of 2026, against 746,000 in the US; in early 2020 the US had three times as many as India.
- **Among the fastest growth:** Nigeria's count rose elevenfold since 2020, from 174,000 to 2.0 million; Iraq's, Bangladesh's and Pakistan's about ninefold (among countries with over 50,000 accounts in 2020).

## Data

### data/github-developers.csv

Developer accounts located in each economy (231 countries and territories, plus the EU as a whole) at the end of each quarter from 2020.

### data/github-languages.csv

For the 25 programming languages with most developers in the latest quarter, the number of developers in each economy who pushed code to repositories in that language each quarter.

## Caveats

- **Accounts, not people.** Developers are GitHub accounts, placed by their most frequent IP location; one person can have several, and VPNs distort the location. GitHub excludes bots and spam accounts.
- **Only economies with 100 or more developers** for a metric are reported.
- **Do not add up the language counts**: a developer pushing in several languages, or from several countries, is counted in each.
- **Languages as GitHub classifies them**, including build and configuration file types such as Dockerfile, Makefile and CMake.
- **GitHub only**: developers on other platforms are not counted.

## Source and licence

Source: GitHub Innovation Graph (https://github.com/github/innovationgraph), files developers.csv and languages.csv, downloaded 19 December 2026; economy names from DataHub's country list.

Licence: CC0 1.0 (public domain), as GitHub releases the Innovation Graph.

## Upkeep

Updated quarterly: a GitHub Actions workflow (`.github/workflows/update.yml`) checks the Innovation Graph each month, rebuilds the CSVs when a new quarter appears and commits them after the data gate passes.
