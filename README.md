# Chrome Dino Game Bot

A simple Python script that automatically plays the Chrome Dino offline game using pixel detection.

---

## Overview
The script takes screenshots of the game area and checks pixel colors to detect obstacles such as cactus or birds.
When an obstacle is detected the program presses the spacebar to make the dinosaur jump.

---

## Features
- Automatic obstacle detection
- Pixel-based screen analysis
- Automated jumping using keyboard input

---

## Tech Stack
- Python
- PyAutoGUI (automation)
- Pillow (image processing)

---

## Project Structure
```
chrome-dino-game-bot/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## What I Practiced
- Screen automation with PyAutoGUI
- Image pixel analysis
- Writing simple automation scripts in Python

---

## How to Run

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/VaclavBenda/chrome-dino-game-bot.git
cd chrome-dino-game-bot
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the script:

```bash
python main.py
```

4. Switch to the Dino game window and the bot will start playing automatically.

---

## Future Improvements
- Better obstacle detection
- Speed-based jump timing
- Performance optimization