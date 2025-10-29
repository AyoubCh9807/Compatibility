# 💫 Character Compatibility Oracle

A fun, AI-powered desktop app built with **PySide6** (Qt for Python) and **scikit-learn** that predicts how compatible two characters (or people 😉) are based on their **age difference**, **shared interests**, **alignment**, and **personality traits**.

---

## 🧠 Features

- 🌈 **Interactive UI** with glowing card effects and soft shadows  
- ⚡ **Machine Learning (Decision Tree Regressor)** trained on example character pairs  
- 🧍‍♀️🧍‍♂️ Compare *yourself* with fictional characters (or anyone you like)  
- 🔮 Dynamic compatibility messages like:
  - 💖 *A new romance is gonna begin!*
  - 💞 *Best friends forever <3*
  - ⚔️ *Enemies.*

---

## 🖼️ App Layout

+--------------------------------------------------+

Character Compatibility Oracle
Character Name: [__________]
Your Name: [__________]
Character Age: [] Your Age: []
Shared Interests: [__]
Character Alignment: [Hero/Villain]
Your Alignment: [Hero/Villain]
Character Personality: [Savage/Nice/... ]
Your Personality: [Optimistic/... ]
✨ Check Compatibility ✨
--------------------------------------------------
💞 Best friends forever <3
Match Score: 82.0%
+--------------------------------------------------+

---

## 🧩 Tech Stack

| Component | Description |
|------------|-------------|
| 🐍 **Python 3.10+** | Core language |
| 🎨 **PySide6** | UI (Qt for Python) |
| 🔢 **scikit-learn** | ML model (DecisionTreeRegressor) |
| 📊 **pandas** | Data handling |
| 💅 **QSS (Qt Stylesheet)** | Custom UI styling |

---

## ⚙️ Installation

### 1. Clone the repo
```bash
git clone https://github.com/your-username/compatibility-oracle.git
cd compatibility-oracle
```
2. Create a virtual environment (optional but recommended)
```
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows
```
3. Install dependencies
```
pip install -r requirements.txt
```
If you don’t have a requirements.txt yet, create one:
```
txt
Copy code
pandas
scikit-learn
PySide6
```
4. Run the app
```python main.py```
🎨 Styling (Optional)
You can edit the styles.qss file to customize colors, shadows, and animations.
Example snippet:

```
#formCard {
    background: #23233a;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 0 20px rgba(75, 75, 123, 0.4);
}

QPushButton {
    background-color: #6d63ff;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: bold;
    transition: all 0.3s ease;
}
QPushButton:hover {
    transform: scale(1.05);
    background-color: #817aff;
}
```
💡 How It Works
The app uses a small training dataset of sample character pairs and their compatibility scores.

It extracts both categorical (names, alignments, personalities) and numeric (age diff, shared interests) features.

These are passed through a ColumnTransformer that encodes categorical data and merges it with numeric ones.

A DecisionTreeRegressor model predicts a score between 0 and 1.

The result animates in the UI with a glow effect and a friendly message.

🚀 Future Ideas
🤖 Use a neural net for more complex relationship patterns

🧬 Import/export compatibility data

🎭 Add character presets and random pairing generator

💾 Store previous compatibility checks

🪪 License
MIT License © 2025
Made with 💜 by [Your Name]

🌟 Fun Tip
Try comparing yourself to your favorite anime, game, or movie character —
the results might surprise you 😏
