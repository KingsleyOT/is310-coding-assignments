# AI Chat Log - Command Line Data Curation

## AI Tool Used

ChatGPT (OpenAI)

## Purpose

I used ChatGPT to help develop and troubleshoot a Python command-line application and an HTML interface for collecting soccer player data.

The project is connected to my group's research on Ballon d'Or rankings and estimated market values.

## Relevant Prompts and Responses

### 1. Choosing the Topic

**My prompt:** "okay lets do it in connection to the group project"

**ChatGPT response (summary):** Suggested building a Soccer Player Data Collector using player names, clubs, positions, Ballon d'Or rankings, and estimated market values. Explained that AI-assisted development requires both Python and HTML versions.

### 2. Installing Rich

**My input:** Shared the successful result of testing the Rich library in Anaconda PowerShell.

**ChatGPT response (summary):** Confirmed that Rich was working and provided Python code for `cli_data_entry.py`.

### 3. Creating the Python Application

**My input:** Confirmed that I had saved the Python script.

**ChatGPT response (summary):** Explained how to run the application using `python cli_data_entry.py` and test it by entering two soccer players.

### 4. Troubleshooting the File Location

**My input:** Shared a Python error stating that `cli_data_entry.py` could not be found.

**ChatGPT response (summary):** Suggested searching the repository for the file. After discovering that the script was inside the `Kingsley` folder, provided a PowerShell command to move it into `python-libraries`.

### 5. Testing the Python Application

**My input:** Shared terminal output showing that the program displayed example players and requested additional records.

**ChatGPT response (summary):** Explained how to enter two players and confirm their information.

During testing, I accidentally entered the field labels along with the answers. ChatGPT explained that I should enter only the values requested by each prompt.

I corrected my input and successfully saved the data to `soccer_players.csv`.

### 6. Creating the HTML Application

**My input:** Confirmed that the Python application had saved the CSV file successfully.

**ChatGPT response (summary):** Generated an HTML application with CSS and JavaScript that collects the same five fields, validates required entries, asks users to confirm their information, displays confirmed records, and allows CSV downloads.

### 7. Testing the HTML Application

**My input:** Shared the CSV output produced by the HTML interface.

**ChatGPT response (summary):** Confirmed that the HTML interface successfully exported multiple records and explained the remaining documentation requirements.

### 8. Creating the Documentation

**My input:** Shared the installed Rich version, 13.9.4.

**ChatGPT response (summary):** Provided instructions for creating `requirements.txt` with `rich==13.9.4`.

ChatGPT also drafted a README explaining how to run both applications, comparing their usability and validation choices, and documenting AI assistance.

## What I Changed or Troubleshot

I chose to connect the assignment to my soccer research rather than use the movie example from the course instructions.

I also corrected the Python script's file location and learned how to enter information properly in the terminal without repeating the prompts.

I tested both applications and confirmed that they could produce structured CSV files.

I kept the interfaces simple because the assignment focuses on data entry, confirmation, and saving structured information rather than advanced web development.

## Reflection

AI was useful for generating the initial code and explaining how the different parts worked together.

However, I still needed to create the files, install the required library, run the programs, identify errors, and test the results.

One limitation of the current implementation is that the Python application does not validate numeric fields as strictly as the HTML version.

Overall, the process helped me understand the differences between collecting data through a terminal and collecting it through a browser.

*This document summarizes relevant exchanges rather than reproducing the complete conversation verbatim.*