# 📈 Stock Tracker

A Python-based stock tracker that fetches real-time market data via API to monitor stock prices for your favorite companies.

> **Note:** Is README mein API aur interface ke baare mein assumptions li gayi hain (yfinance + command-line). Agar aap ne koi aur API ya GUI/Web interface use ki hai, to woh sections edit kar lein.

---

## ✨ Features

- Fetch real-time stock prices using a live market API
- Track multiple stocks at once
- Display key stock info (current price, change %, volume, etc.)
- Simple and lightweight — no heavy frameworks required
- Easy to extend with more features (charts, alerts, etc.)

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **API:** [yfinance](https://pypi.org/project/yfinance/) (or replace with Alpha Vantage / Finnhub if you used a different one)
- **Libraries:** `requests`, `yfinance`, `pandas` (adjust based on your actual imports)

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/altafhussain21466-prog/stock-tracker.git
   cd stock-tracker
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   If you don't have a `requirements.txt` yet, create one with:
   ```
   yfinance
   requests
   pandas
   ```

---

## 🔑 API Setup

If your project uses an API that requires a key (e.g., Alpha Vantage, Finnhub):

1. Sign up at the API provider's website and get a free API key.
2. Create a `.env` file in the project root:
   ```
   API_KEY=your_api_key_here
   ```
3. Load it in your script using `python-dotenv`:
   ```bash
   pip install python-dotenv
   ```

> If you're using **yfinance**, no API key is needed — it works out of the box.

---

## ▶️ Usage

Run the script from the terminal:

```bash
python stock_tracker.py
```

Example prompt/output:
```
Enter stock symbol: AAPL
Current Price: $214.32
Change: +1.25%
Volume: 45,231,000
```

*(Adjust this section based on your actual script's input/output.)*

---

## 📁 Project Structure

```
stock-tracker/
│
├── stock_tracker.py      # Main script
├── requirements.txt      # Python dependencies
├── .env                  # API keys (not committed to Git)
├── .gitignore
└── README.md
```

---

## 🚀 Future Improvements

- Add GUI using Tkinter or a web dashboard with Flask
- Add historical price charts
- Add price alert notifications (email/SMS)
- Store tracked stocks in a database

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
