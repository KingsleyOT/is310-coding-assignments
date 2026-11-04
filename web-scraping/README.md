# Minecraft Wiki Web Scraping Project

## Project Overview

For this assignment, I chose the Minecraft Wiki because Minecraft has different tools with different abilities, and I wanted to understand how they compare. My research question is: **How do Minecraft tools compare in terms of mining efficiency and durability?**

I focused on pickaxes and axes made from seven different materials: wood, stone, copper, iron, diamond, netherite, and gold.

This information could be useful to researchers studying game design, especially how games balance the advantages and disadvantages of different items. It also shows how information created by an online gaming community can be collected and organized into a dataset.

## Data Collection

I created a Python script called `wiki_scraping.py` using `requests` and `BeautifulSoup`.

The script starts with the general Minecraft Wiki Tool page, finds links to the Pickaxe and Axe pages, and visits those pages to collect information from their infoboxes.

For each tool, I collected:

- Tool type (Pickaxe or Axe)
- Tool name and material
- Mining efficiency
- Durability in Java Edition
- Source URL

The script collected 14 records and saved them in `minecraft_tools.csv`.

## Scraping Permissions and Responsible Scraping

Before scraping, I checked the Minecraft Wiki's [robots.txt](https://minecraft.wiki/robots.txt).

The rules do not explicitly prohibit ordinary article pages such as `/w/Tool`, `/w/Pickaxe`, and `/w/Axe` for general crawlers. However, they restrict areas such as API endpoints, special pages, user pages, and certain URL parameters. Some specific automated crawlers are also blocked.

I tested the pages and confirmed that they returned HTTP status 200. My scraper identifies itself through a User-Agent header, checks robots.txt permissions, verifies HTTP responses, and waits two seconds between page requests.

The wiki also asks people who reuse its content to follow its licensing terms. Its copyright information is available at [Weird Gloop Copyrights](https://meta.weirdgloop.org/w/Meta:Copyrights).

## Findings

The data shows that golden tools have the highest listed mining efficiency of 12 but only 32 durability points in Java Edition. Netherite tools have a mining efficiency of 9 and durability of 2,031.

This suggests that faster mining efficiency does not always mean a tool will last longer. Different materials offer different advantages.

## Reflection and Limitations

Although I wanted to understand which Minecraft tools are better, my dataset only measures mining efficiency and durability. These numbers do not tell the whole story. For example, the actual usefulness of a tool also depends on the blocks being mined, whether the tool is appropriate for the task, enchantments, and how easily players can obtain materials. It would be incorrect to conclude that golden tools are the best simply because they have the highest mining efficiency, or that netherite tools are always the best because they last the longest. My dataset is also limited to two types of tools and the information available on the wiki when I scraped it.

## How to Run the Scraper

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

Open `wiki_scraping.py` and replace the placeholder university email in the User-Agent with your own.

Then run:

```bash
python wiki_scraping.py
```

The script creates `minecraft_tools.csv` in the same directory.

## Files

- `wiki_scraping.py` — Python web scraper.
- `minecraft_tools.csv` — Dataset containing 14 tool records.
- `README.md` — Project explanation, methods, findings, and reflection.

## Sources

- [Minecraft Wiki — Tool](https://minecraft.wiki/w/Tool)
- [Minecraft Wiki — Pickaxe](https://minecraft.wiki/w/Pickaxe)
- [Minecraft Wiki — Axe](https://minecraft.wiki/w/Axe)
- [Minecraft Wiki — robots.txt](https://minecraft.wiki/robots.txt)