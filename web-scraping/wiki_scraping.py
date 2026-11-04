
import csv
import re
import time
from pathlib import Path
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://minecraft.wiki"
ROBOTS_URL = f"{BASE_URL}/robots.txt"

# Replace the email with your actual university email.
USER_AGENT = "is310-course-scraper/1.0 (student project; YOUR_NETID@illinois.edu)"
HEADERS = {"User-Agent": USER_AGENT}

TOOL_TYPES = ["Pickaxe", "Axe"]
OUTPUT_FILE = Path(__file__).parent / "minecraft_tools.csv"

robot_parser = RobotFileParser()

robots_response = requests.get(
    ROBOTS_URL,
    headers=HEADERS,
    timeout=15
)
robots_response.raise_for_status()

robot_parser.parse(robots_response.text.splitlines())


def get_page(url):
    """Download a permitted page, checking the HTTP status."""
    if not robot_parser.can_fetch(USER_AGENT, url):
        print(f"Blocked by robots.txt: {url}")
        return None

    try:
        time.sleep(2)
        response = requests.get(url, headers=HEADERS, timeout=20)

        if response.status_code != 200:
            print(f"HTTP {response.status_code}: {url}")
            return None

        if "Just a moment" in response.text[:1000]:
            print(f"Page requires additional verification: {url}")
            return None

        print(f"Retrieved: {url}")
        return BeautifulSoup(response.text, "html.parser")

    except requests.RequestException as error:
        print(f"Request failed: {error}")
        return None


def get_tool_links():
    """First level: discover tool pages from the Tool article."""
    soup = get_page(f"{BASE_URL}/w/Tool")
    if soup is None:
        return []

    content = soup.select_one("#mw-content-text")
    if content is None:
        print("Could not locate article content.")
        return []

    links = []

    for tool in TOOL_TYPES:
        expected_path = f"/w/{tool}"

        for anchor in content.select("a[href]"):
            if anchor.get("href", "").split("#")[0] == expected_path:
                links.append((tool, urljoin(BASE_URL, expected_path)))
                break
        else:
            print(f"No article link found for {tool}.")

    return links


def extract_labeled_values(row):
    """Match numeric values to names in image titles or alt text."""
    values = {}

    if row is None:
        return values

    for item in row.select("li"):
        image = item.select_one("img")
        if image is None:
            continue

        
        label_element = image.find_parent(attrs={"title": True})
        label = (
            label_element.get("title", "")
            if label_element
            else image.get("alt", "")
        ).strip().rstrip(":")

        # Convert ItemSprite labels into readable tool names.
        if label.startswith("ItemSprite "):
            sprite_name = label.split(":", 1)[0]
            sprite_name = sprite_name.replace("ItemSprite ", "")
            sprite_name = sprite_name.replace(".png", "")
            label = sprite_name.replace("-", " ").title()


        # Remove image and reference text before reading the number.
        item_copy = BeautifulSoup(str(item), "html.parser")
        for element in item_copy.select("img, sup"):
            element.decompose()

        text = item_copy.get_text(" ", strip=True)
        match = re.search(r"\b\d+(?:\.\d+)?\b", text)

        if label and match:
            values[label] = float(match.group())

    return values


def scrape_tool(tool_type, url):
    """Second level: extract information from an individual tool page."""
    soup = get_page(url)
    if soup is None:
        return []

    infobox = soup.select_one(".infobox")
    if infobox is None:
        print(f"No infobox found for {tool_type}.")
        return []

    efficiency = {}
    durability = {}

    for row in infobox.select("tr"):
        heading = row.find("th")
        if heading is None:
            continue

        heading_text = heading.get_text(" ", strip=True).lower()

        if heading_text == "mining efficiency":
            efficiency = extract_labeled_values(row)

        elif heading_text == "durability":
            # The first list is Java Edition; later lists may be Bedrock.
            java_list = row.select_one("td ul")
            if java_list:
                durability = extract_labeled_values(java_list)

    results = []

    for name, speed in efficiency.items():
        if name not in durability:
            print(f"Missing Java durability for {name}; skipping.")
            continue

        results.append({
            "tool_type": tool_type,
            "tool_name": name,
            "mining_efficiency": speed,
            "java_durability": int(durability[name]),
            "source_url": url,
        })

    return results


def main():
    if "ko52@illinois.edu" in USER_AGENT:
        print("Please replace YOUR_NETID with your university email first.")
        return

    print("Minecraft Wiki Tool Research")
    print("Question: How do tool efficiency and durability compare?")

    tool_links = get_tool_links()

    if not tool_links:
        print("No tool links found. No CSV was created.")
        return

    all_records = []

    for tool_type, url in tool_links:
        all_records.extend(scrape_tool(tool_type, url))

    if not all_records:
        print("No data extracted. No CSV was created.")
        return

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "tool_type",
                "tool_name",
                "mining_efficiency",
                "java_durability",
                "source_url",
            ],
        )
        writer.writeheader()
        writer.writerows(all_records)

    print(f"\nSaved {len(all_records)} records.")
    print(f"CSV location: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
    main()
