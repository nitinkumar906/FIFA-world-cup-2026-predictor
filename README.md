# 🏆 FIFA World Cup 2026 Predictor

## 📖 About the Project
The FIFA World Cup 2026 Predictor is a modular, Python-based Command Line Interface (CLI) application. It allows users to browse a database of international football teams, view their core statistics (Attack, Defense, Midfield) and star players, and simulate a head-to-head match between two chosen nations. 

The application features a fully custom algorithmic prediction engine that calculates weighted win probabilities based on team stats, all presented in a beautifully styled, interactive terminal UI.

## ⚙️ Features
* **Interactive UI:** Built using the `rich` Python library for dynamic tables, side-by-side data panels, and color-coded terminal outputs.
* **Modular Architecture:** Clean separation of concerns across multiple files (`main.py`, `teams.py`, `display.py`, `predictor.py`).
* **Input Validation:** Robust error handling that prevents duplicate team selections and invalid inputs.

## 🚀 How to Run the Application

**1. Install the required libraries**
This project relies on the `rich` library to render the UI. Install it via your terminal:
```bash
pip install rich


(Note: If you are on Windows and this fails, try python -m pip install rich)


Project by :- Nitin Kanathiya