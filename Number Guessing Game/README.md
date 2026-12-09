# 🎮 Number Guessing Game

A simple and interactive **Python command-line game** where the computer randomly selects a number between 1 and 10, and the player tries to guess it.

Get instant hints after every incorrect guess and see how many attempts you need to find the correct number!

---

## ✨ Features

- 🎲 **Random Number Generation** – The computer selects a random number between 1 and 10.
- ⬆️ **Higher / Lower Hints** – Get a hint when your guess is too low or too high.
- 🔢 **Attempt Counter** – Tracks the number of guesses made.
- 🏁 **Automatic Game Completion** – The game ends when you guess the correct number.

## 🛠️ Tech Stack

- **Language:** Python
- **Module:** `random` (Python standard library)

## 📁 Project Structure

```text
Number Guessing Game/
│
└── Number Guessing Game.py
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Open the project directory

```bash
cd "Number Guessing Game"
```

### 3. Run the game

Make sure Python is installed, then execute:

```bash
python "Number Guessing Game.py"
```

## 🎯 How to Play

1. Run the Python file.
2. Enter a number between **1 and 10** when prompted.
3. Follow the hint:
   - **"Go a little higher."** — Your guess is below the secret number.
   - **"Go a little lower."** — Your guess is above the secret number.
4. Keep guessing until you find the correct number.
5. The game displays the total number of attempts when you win.

### Example Gameplay

```text
Take a guess between 1 and 10 : - 4
Oops, Go a little higher.

Take a guess between 1 and 10 : - 8
Oops, Go a little lower.

Take a guess between 1 and 10 : - 6
You have guessed the right number and you took total 3 tries.
```

*Example output is illustrative; the secret number is generated randomly each time.*

## 🧠 What I Learned

- Using Python's `random` module.
- Generating random integers with `random.randint()`.
- Taking user input with `input()`.
- Applying conditional statements (`if`, `elif`, `else`).
- Using a `while` loop to repeat a task.
- Tracking attempts with a counter.
- Using f-strings to display dynamic output.

## 🔧 Possible Improvements

The current version is intentionally simple. Some ideas for future development:

- Add input validation for non-numeric values.
- Reject guesses outside the 1–10 range.
- Add difficulty levels with different number ranges.
- Allow the player to restart the game.
- Add a maximum number of attempts.

## 🏭 Industry Relavency

This project is primarily a **beginner Python learning exercise**, not a production-ready application.

It demonstrates core programming fundamentals, but a production-quality game would need input validation, clearer game-state handling, automated tests, and a more polished user experience.

The current implementation is useful for understanding basic Python logic and control flow.

## 👨‍💻 Author

**Rohit Jha**

- GitHub: [@Rohit-coder-py](https://github.com/Rohit-coder-py)
- LinkedIn: [Connect on LinkedIn](https://linkedin.com/in/rohit-jha-ai/)

---

⭐ If you find this project useful, consider giving the repository a star!
