# GitHub Profile & Repository Health Analyzer

A Python CLI tool that fetches live GitHub repository data using the GitHub REST API, analyzes profile metrics and repository quality using OOP, and exports a structured JSON report.

## Features
- Fetches live public repository data via GitHub REST API
- Calculates total stars, language breakdown, and top 3 repositories
- Computes a Repository Quality Score using OOP (`Repository` class)
- Exports the final summary to a `<username>_report.json` file

## How to Run
1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python main.py`

 ##  Technologies Used
- Python
- GitHub REST API
- JSON
- Object-Oriented Programming (OOP)

