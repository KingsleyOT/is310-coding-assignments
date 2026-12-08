import requests
import json
from pathlib import Path

WIKIPEDIA_API = "https://en.wikipedia.org/w/api.php"
OPEN_LIBRARY_API = "https://openlibrary.org/search.json"

HEADERS = {
    "User-Agent": "KingsleyOT-IS310/1.0 (educational research; https://github.com/KingsleyOT)"
}

BOOK_TITLE = "The Lord of the Rings"
AUTHOR = "J. R. R. Tolkien"


def get_data(url, params):
    try:
        response = requests.get(
            url,
            params=params,
            headers=HEADERS,
            timeout=20
        )

        print(f"Status code: {response.status_code}")

        if response.status_code != 200:
            print("Request failed.")
            return None

        return response.json()

    except (requests.RequestException, ValueError) as error:
        print(f"Error: {error}")
        return None


def get_wikipedia_data():
    params = {
        "action": "query",
        "titles": BOOK_TITLE,
        "prop": "extracts",
        "exintro": 1,
        "explaintext": 1,
        "redirects": 1,
        "format": "json"
    }

    data = get_data(WIKIPEDIA_API, params)

    if not data:
        return None

    print("\nWIKIPEDIA API RESPONSE")
    print(json.dumps(data, indent=2))

    pages = data.get("query", {}).get("pages", {})

    for page in pages.values():
        if "missing" not in page:
            return {
                "title": page.get("title"),
                "page_id": page.get("pageid"),
                "description": page.get("extract"),
                "source": "Wikipedia",
                "source_url": "https://en.wikipedia.org/wiki/The_Lord_of_the_Rings"
            }

    return None


def get_open_library_data(title):
    params = {
        "title": title,
        "author": AUTHOR,
        "fields": "key,title,author_name,first_publish_year,edition_count,language",
        "limit": 10
    }

    data = get_data(OPEN_LIBRARY_API, params)

    if not data:
        return None

    print("\nOPEN LIBRARY API RESPONSE")
    print(json.dumps(data, indent=2))

    for book in data.get("docs", []):
        book_title = book.get("title", "")
        authors = book.get("author_name", [])

        if (
            book_title.casefold() == title.casefold()
            and any("tolkien" in name.lower() for name in authors)
        ):
            return {
                "title": book_title,
                "authors": authors,
                "first_publish_year": book.get("first_publish_year"),
                "edition_count": book.get("edition_count"),
                "languages": book.get("language", []),
                "work_id": book.get("key"),
                "source": "Open Library",
                "source_url": "https://openlibrary.org" + book.get("key", "")
            }

    print("No matching book was found.")
    return None


def main():
    print("GETting Culture Across APIs")
    print(f"Research topic: {BOOK_TITLE}")

    wikipedia = get_wikipedia_data()

    # Use the Wikipedia title to search Open Library.
    search_title = wikipedia["title"] if wikipedia else BOOK_TITLE

    open_library = get_open_library_data(search_title)

    if wikipedia and open_library:
        match_status = "Matched by title and expected author"
    else:
        match_status = "Incomplete or unsuccessful match"

    combined_data = {
        "research_topic": BOOK_TITLE,
        "match_status": match_status,
        "wikipedia": wikipedia,
        "open_library": open_library
    }

    print("\nCOMBINED ITEM DATA")
    print(json.dumps(combined_data, indent=2))

    output_path = Path(__file__).resolve().parent / "wikipedia_openlibrary_data.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(combined_data, file, indent=2, ensure_ascii=False)

    print(f"\nData saved to: {output_path}")


if __name__ == "__main__":
    main()