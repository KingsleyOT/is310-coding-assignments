# GETting Culture Across APIs

## Project Overview

For this assignment, I used the Wikipedia MediaWiki Action API and the Open Library API to collect information about *The Lord of the Rings* by J.R.R. Tolkien. I chose Open Library because I wanted to see how a digital book catalog represents the same cultural work differently from an online encyclopedia.

## API Comparison

Both APIs allowed me to retrieve public information without creating an account or using an API key. Wikipedia expects developers to identify their applications through a descriptive User-Agent, while Open Library allows one request per second by default and three per second for properly identified requests. Wikipedia also limits requests based on usage and server capacity. Both APIs returned structured JSON, but the information was organized differently. Wikipedia provided a detailed description of the book, while Open Library provided information about its author, publication year, editions, and languages. I connected the two datasets using the book's title and author, although this method may not always work because titles can vary between editions and translations. Wikipedia is supported by the nonprofit Wikimedia Foundation, while Open Library is a project of the nonprofit Internet Archive. Both depend on funding and community contributions, meaning changes to their services could affect future research. Another limitation is cultural representation. Popular Western books like *The Lord of the Rings* are well documented, while lesser-known works, oral traditions, and books from underrepresented communities may receive less coverage. This shows that even publicly available APIs reflect decisions about what knowledge is collected and preserved.

## Files

- `getting_culture.py` — Python script that retrieves and connects data from both APIs.
- `wikipedia_openlibrary_data.json` — Collected and combined book data.
- `README.md` — Project explanation and API comparison.

## How to Run

Install the required Python library:

```bash
pip install requests
```

Run the script:

```bash
python getting_culture.py
```

## Sources

- Wikipedia API: https://www.mediawiki.org/wiki/API:Main_page
- Open Library API: https://openlibrary.org/developers/api
- Wikipedia User-Agent Policy: https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy