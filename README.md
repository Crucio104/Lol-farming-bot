# League of Legends Bot

Automated bot for League of Legends that uses YOLO object detection to identify and attack minions in the mid lane. The bot can detect game objects including cannons, champions, mages, melee minions, and trigger towers, then executes predefined combat strategies.

## Features

- Real-time screen detection using YOLOv11
- Automatic minion farming in mid lane
- Minion targeting and prioritization based on proximity
- Champion position tracking
- Skill execution automation
- Level up automation
- Tower threat detection and evasion
- Emergency exit mechanism

## Training Scope

This bot has been trained exclusively for farming minions in the mid lane of League of Legends. It is designed to:

- Detect minions in mid lane positioning
- Prioritize minion targets based on distance and threat level
- Execute level-up sequences
- Evade tower threats in mid lane

The model is not optimized for other lanes (top, bot, jungle) or for champion combat scenarios beyond basic tower evasion.

## Requirements

- Python 3.8+
- League of Legends client running (mid lane games)
- A trained YOLOv11 model (best.pt)
- Windows OS (for pyautogui and keyboard support)
- 1920x1080 screen resolution (or adjust coordinates accordingly)

## Model Download

- Scarica il file `best.pt` da: https://huggingface.co/Crucio104/Lol-bot — questo è il link dove trovare il modello `best.pt`

## Installation

1. Clone the repository

```bash
git clone https://github.com/Crucio104/lol-bot.git
cd lol-bot
```

2. Create a virtual environment

```bash
python -m venv venv
source venv/Scripts/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Place your trained model file (best.pt) in the project directory

## Usage

1. Launch League of Legends and start a mid lane game
2. Position your champion in the mid lane
3. Run the bot

```bash
python Lol-bot.py
```

4. Press 0 to stop the bot at any time (FAILSAFE enabled)

**Note:** The bot is optimized for mid lane farming. Using it in other lanes or situations may result in unexpected behavior.

## Configuration

Edit the following constants in `Lol-bot.py` to customize behavior:

- `champ_center = (875, 500)`: Champion position on screen
- `x = 506, y = 728`: Right-click attack position
- `skill_queue = ["k", "l", "m", "n"]`: Skill level-up order
- Confidence threshold: `conf = 0.4`

## Model Classes

The YOLO model recognizes the following object classes:

- 0: Cannon minion
- 1: Champion
- 2: Mage minion
- 3: Melee minion
- 4: Triggered tower

## Disclaimer

This bot is for educational purposes only. Use at your own risk. Automated gameplay may violate League of Legends Terms of Service. The author assumes no responsibility for any consequences.

## Credits

Development and implementation by Crucio104

## License

MIT License - See LICENSE file for details
