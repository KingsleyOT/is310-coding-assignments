# Soccer Player Data Collector

## Project Overview

For this assignment, I created two applications that allow users to collect and save information about professional soccer players. The project connects to my group's research on Ballon d'Or rankings and estimated player market values.

Both applications collect five pieces of information:

- Player name
- Club
- Playing position
- Ballon d'Or ranking
- Estimated market value in euros

The goal is to make it easier to enter, review, and organize soccer player information in a structured CSV format.

## Python CLI Application

The Python application is called `cli_data_entry.py`. It runs in the terminal and uses the Rich library to display formatted tables.

When the program starts, it displays two example soccer players. It then asks the user to enter two additional players.

After each entry, the program displays the information and asks the user to confirm that it is correct. If the user selects no, they can enter the information again.

Once both entries are confirmed, the program saves the records to `soccer_players.csv` and displays the full file path.

### Installation

Make sure Python is installed.

Open a terminal in the `python-libraries` folder and install the required library:

```bash
python -m pip install -r requirements.txt
```

### Running the Python Application

Run:

```bash
python cli_data_entry.py
```

Follow the prompts to enter two players and confirm their information.

The resulting CSV file will be saved in the same folder as the script.

## HTML Application

The HTML application is called `index.html`.

It provides a web-based form for entering the same five fields used in the Python application.

To run it, open `index.html` in a web browser. No additional installation is required.

Users can enter player information, review it in a confirmation dialog, and add confirmed records to a table.

After entering at least two records, users can download their data as `soccer_players_web.csv`.

## Comparing the Two Interfaces

The Python CLI is straightforward and works well for someone who is comfortable using a terminal. The Rich library makes the data easier to read by displaying it in tables. However, users must enter information one field at a time, and correcting mistakes means repeating the entry.

The HTML interface is easier for someone who is not familiar with programming. All the fields are visible at once, so users can review and change their answers before confirming. The table also makes it easier to see previously entered records.

I made slightly different validation choices for the two interfaces. Both require users to complete every field, but the HTML version also uses number inputs to restrict rankings and market values to nonnegative numbers, with rankings starting at 1. The Python version currently checks that fields are not empty but does not enforce numeric values.

For my cultural material, I think the HTML interface is more suitable for general users because it is easier to navigate and does not require terminal experience. The Python version is still useful for quickly collecting structured data in a programming environment.

## AI Assistance

I used ChatGPT to help develop both applications and troubleshoot problems during testing.

AI helped generate the initial Python and HTML code, organize the data-entry process, implement confirmation steps, and create CSV exports.

During testing, I encountered a file-location problem because I had initially saved `cli_data_entry.py` in the wrong folder. I moved it into `python-libraries` and successfully ran the application.

I also tested the HTML interface by entering multiple soccer players and downloading the resulting CSV.

I kept the design relatively simple instead of adding unnecessary features such as databases, accounts, or advanced visualizations.

The relevant AI-assisted development conversation is documented in `ai-chat-log.md`.

## Files Included

- `cli_data_entry.py` - Python terminal application
- `index.html` - HTML, CSS, and JavaScript application
- `requirements.txt` - Python dependencies
- `soccer_players.csv` - sample output from the Python application
- `soccer_players_web.csv` - sample output from the HTML application, if included
- `ai-chat-log.md` - documentation of AI assistance
- `README.md` - project explanation and instructions

## Limitations

The applications collect user-entered information rather than automatically verifying it against official soccer databases.

Market values and Ballon d'Or rankings may change or refer to different years. Users should therefore verify their information before using the resulting records for research.

The Python application also requires exactly two new records per run, while the HTML interface allows users to enter more records.

Future improvements could include stronger numeric validation in Python, duplicate detection, and a field identifying the year associated with each ranking or market value.