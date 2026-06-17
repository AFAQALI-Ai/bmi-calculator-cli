# BMI Calculator CLI

A terminal-based BMI calculator written in Python. You enter your height and weight, it gives you your BMI and category. Nothing fancy — just clean, working code.

---

## What It Does

- Calculates your BMI from height and weight
- Tells you if you're underweight, normal, overweight, or obese
- Has a built-in unit converter so you can enter height in feet/inches or CM (your choice)
- Shows a clean report at the end with all your inputs and result

---

## Features

- Height input in CM or feet/inches (converter built in)
- BMI formula: `weight(kg) / height(m)²`
- Category output based on WHO BMI ranges
- Clean terminal UI with a loading animation
- No dependencies — pure Python, works anywhere

---

## How It Works

1. You pick whether you want to convert height units or enter CM directly
2. You enter your weight, age, and gender
3. The script calculates your BMI
4. It prints a formatted report

That's it. The logic is split into small functions so it's easy to read and extend.

---

## Installation

No packages to install. Just make sure you have Python 3.7 or newer.

```bash
git clone https://github.com/yourusername/bmi-calculator-cli.git
cd bmi-calculator-cli
```

---

## How to Run

```bash
python main.py
```

---

## Example

```
==================================================
         🧮  BMI CALCULATOR CLI
==================================================

  Unit Converter (optional)
  ------------------------------
  1. Feet/Inches → CM
  2. CM → Feet/Inches
  3. Skip (enter CM directly)

  Choice (1/2/3): 1
  Feet: 5
  Inches: 9
  ✔  Converted: 175.26 cm
  Weight (kg): 72
  Age: 22
  Gender (M/F): M

  Calculating...

==================================================
             📊  BMI REPORT
==================================================
  Age      : 22
  Gender   : M
  Height   : 175.26 cm
  Weight   : 72.0 kg
  ----------------------------------------------
  BMI      : 23.4 kg/m²
  Result   : Normal
==================================================
```

---

## BMI Categories (WHO Standard)

| BMI Range     | Category     |
|---------------|--------------|
| Below 18.5    | Underweight  |
| 18.5 – 24.9   | Normal       |
| 25.0 – 29.9   | Overweight   |
| 30.0 and above| Obese        |

---

## Project Structure

```
bmi-calculator-cli/
├── main.py           # All the code
├── requirements.txt  # (empty — no dependencies)
└── README.md
```

---

## Things I'd Add Later

- Weight input in lbs with auto-conversion
- Save results to a text file or CSV
- Option to track BMI over time
- Colorized terminal output using `colorama`
- Basic input validation with error messages

---

## License

MIT — use it however you want.
