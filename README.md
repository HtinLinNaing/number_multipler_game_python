# Number Multiplier Game

A simple Python game where you enter numbers and try to find a relationship where one number is a multiple of another.

## How to Play

1. **Enter a Multiplier**: Start by entering a multiplier value (any whole number)
2. **Enter Numbers**: Input at least 5 numbers one by one
3. **Check Status**: After each number, the game checks if a victory condition is met
4. **Finish**: Once you've entered at least 5 numbers, you can type 'stop' to end or continue adding more numbers
5. **Results**: The game displays whether you've achieved victory (found a number that equals another number × multiplier)

## Victory Condition

You win when the game finds two different numbers in your list where:
```
number[i] = number[j] × multiplier
```

For example:
- Multiplier: 2
- Numbers: 5, 10, 3, 20, 4
- Victory: Because 10 = 5 × 2 and 20 = 10 × 2

## Features

- Real-time score tracking
- Victory detection with current score display
- Input validation for whole numbers only
- Minimum of 5 numbers required before you can stop

## Usage

```bash
python number_multipler_game.py
```

Follow the on-screen prompts to play.

---

## License

This project is private and intended for personal use only. Unauthorized access, modification, or distribution is prohibited.

## Author

Htin Lin Naing
