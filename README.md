# 🎮 3D Tic-Tac-Toe

An interactive 3D Tic-Tac-Toe web app built entirely with **Python, NumPy, Plotly, and Streamlit**—no HTML, CSS, or JavaScript required. Rotate and zoom the 3D board with your cursor, play two-player matches with live score tracking, and enjoy a custom dark-green and crimson theme.

## 🔗 Links

- **Live App:** [tic-tac-toe-designed-by-rishi-aditya.streamlit.app](https://tic-tac-toe-designed-by-rishi-aditya.streamlit.app)
- **GitHub Repository:** [rishi82719-crypto/tic_tac_toe_game](https://github.com/rishi82719-crypto/tic_tac_toe_game)

## ✨ Features

- **Interactive 3D Board:** Drag to rotate and scroll to zoom a raised 3D board with glossy red **X** crosses and emerald **O** rings rendered via Plotly 3D.
- **NumPy Game Engine:** Uses a 3×3 integer grid (`1`, `-1`, `0`) with `np.sum()` and `np.trace()` for win and draw detection.
- **Winning Highlights & Scoreboard:** Automatically highlights the winning tiles, tracks X wins, O wins, and draws using Streamlit session state, and launches celebration balloons on a win.
- **Custom Theme:** Styled with a dark-green and red palette via `.streamlit/config.toml`.
- **100% Python:** Clean, beginner-friendly single-script web interface with a 1–9 move pad and one-click round/score resets.

## 🛠️ Tech Stack

- **Python**
- **NumPy** — board state and win/draw logic
- **Plotly** — interactive 3D mesh and surface rendering
- **Streamlit** — web UI, session state, and hosting

## 📁 Project Structure

```text
tic_tac_toe_game/
├── .streamlit/
│   └── config.toml      # Custom dark-green and red Streamlit theme
├── final.py             # Streamlit 3D web app (main entry point)
├── main.py              # Original terminal/console Tic-Tac-Toe script
├── requirements.txt     # Python dependencies (streamlit, numpy, plotly)
└── README.md            # Project documentation
```

## 🚀 Run Locally

1. **Clone the repository**
   ```bash
   git clone [https://github.com/rishi82719-crypto/tic_tac_toe_game.git](https://github.com/rishi82719-crypto/tic_tac_toe_game.git)
   cd tic_tac_toe_game
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the 3D Streamlit app**
   ```bash
   streamlit run final.py
   ```
   *(To run the original console version instead, use `python main.py`.)*

## ☁️ Deployment

Deployed on **Streamlit Community Cloud** directly from the `main` branch with `final.py` as the main file path. Any push to `main` typically updates the live app automatically.

## 👤 Credits

Designed by **Aditya Raj** ([rishi82719-crypto](https://github.com/rishi82719-crypto)).
