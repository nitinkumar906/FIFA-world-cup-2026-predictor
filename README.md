# 🏆 FIFA World Cup 2026 Predictor

A fun, interactive Python application that predicts the winner between two national football teams for the 2026 World Cup using team ratings, star players, and live recent form.

Built with love while learning Python — clean code, beautiful terminal UI, and smart caching!

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![Rich](https://img.shields.io/badge/Rich-Terminal%20UI-green)

---

## ✨ Features

- Realistic Team Database: Detailed squad lists, attack/defense/midfield ratings, and star players for 9 top teams.
- Smart Prediction Engine: Combines static ratings with weighted live form (last 5 matches).
- Beautiful Terminal Interface: Powered by [Rich](https://github.com/Textualize/rich) — colored panels, tables, and formatted output.
- Live Form Data: Fetches real recent results from a football API with intelligent caching (so you don't burn through API calls).
- Interactive CLI: Pick any two teams and get instant predictions with probability.
- Educational & Well-Organized: Great example of modular Python structure.

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/world-cup-predictor.git
cd world-cup-predictor
```

### 2. Install Dependencies
```bash
pip install rich requests python-dotenv
```

### 3. Get Your API Key
1. Go to [API-Football](https://www.api-football.com/)
2. Sign up and get your free API key
3. Create a `.env` file in the project root:
```env
API_KEY=your_actual_api_key_here
```

### 4. Run the Predictor
```bash
python main.py
```

---

## 📁 Project Structure

```
world-cup-predictor/
├── main.py              # Main interactive script
├── teams.py             # All team data (ratings + squads)
├── predictor.py         # Core prediction logic
├── display.py           # Beautiful UI components using Rich
├── api_stats.py         # API calls + caching logic
├── form_cache.json      # Auto-generated cache (git ignored recommended)
├── .env                 # Your secret API key (never commit this!)
└── README.md
```

---

## 🧠 How It Works

### Team Ratings (teams.py)
Each team has:
- Attack, Midfield, Defense ratings (0-100)
- Star Player
- Full squad by position with current clubs

### Prediction Logic (predictor.py)
1. Calculates a base score using weighted stats:
   - Attack × 1.3
   - Midfield × 1.1
   - Defense × 0.9
2. Fetches recent form (last 5 matches) from the API
3. Adds form bonus to the score
4. Calculates win probability

### Live Form (api_stats.py)
- Uses caching (`form_cache.json`) — first run fetches data, subsequent runs are instant
- Only calls the API when necessary
- Handles Wins (W), Draws (D), Losses (L)

### Display (display.py)
Uses Rich panels and tables to show beautiful side-by-side team comparison with the iconic ⚔️ VS ⚔️

---

## 📊 Available Teams

- England — Jude Bellingham
- Spain — Pedri
- Germany — Florian Wirtz
- Portugal — Bruno Fernandes
- France — Kylian Mbappé
- Argentina — Lionel Messi
- Belgium — Kevin De Bruyne
- Netherlands — Virgil van Dijk
- Brazil — Vinícius Júnior

---

## 🎨 Example Output

When you run the program, you'll see:
- A nice title banner
- Table of all available teams
- Team comparison panels
- Recent form with color coding (🟢 W / 🟡 D / 🔴 L)
- Final prediction with percentage

---

## 💡 Learning Highlights

This project helped me practice:
- Modular code design (`import` from other files)
- Working with dictionaries and nested data
- API integration + JSON handling
- Caching strategies
- Terminal UI with Rich library
- Input validation and user experience
- Environment variables for secrets

---

## 🔧 Future Improvements (Ideas)

- Add more teams
- Head-to-head historical data
- Player-specific impact
- Export predictions to text/PDF
- GUI version (Tkinter or Streamlit)
- Betting odds comparison
- Group stage simulator

---

## ⚠️ Notes

- The API has daily limits — that's why caching is implemented.
- Squads and ratings are based on recent knowledge (as of 2025/2026 season).
- Feel free to tweak ratings in `teams.py` to match your own analysis!

---

## 🤝 Contributing

This is a learning project — contributions and suggestions are welcome!

1. Fork the repo
2. Create a feature branch
3. Make your changes
4. Open a Pull Request

---

## 📜 License

This project is open source and available under the MIT License.

---

Made with ❤️ while learning Python

*Happy predicting! May your favorite team always win... in simulation at least 😉*

---

Star the repo if you enjoyed it! ⭐
