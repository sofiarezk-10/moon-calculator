# Moon Observation Analyzer 🌙

A beginner-friendly Python astronomy project that estimates the Moon's phase for a selected date and displays a simple visual representation of the Moon.

## Features

- Accepts a date in `YYYY-MM-DD` format.
- Estimates the Moon's phase using a reference new-moon date and the average length of a lunar cycle.
- Displays a phase name and an estimated lunar age in days.
- Draws an approximate Moon illustration in a desktop window.
- Includes basic date validation and an error message for invalid date input.

## Built With

- **Python**
- **Tkinter** — desktop graphical user interface
- **datetime** — date input and date calculations
- **math** — calculations used for the phase estimate and drawing

The `datetime`, `math`, and `tkinter` modules are imported by the program. `tkinter` is included with many standard Python installations, though some Linux installations may require a separate package.

## How It Works

The program uses **6 January 2000** as a reference new-moon date and an average synodic month of approximately **29.53 days**. It calculates the number of days between the selected date and the reference date, estimates the position in the lunar cycle, and assigns a familiar phase label.

The Moon graphic is a simplified illustration based on the estimated cycle position.

## Scientific Limitations

This is an educational estimate, not a precision astronomical ephemeris.

- The calculation uses an average lunar-cycle length, so the phase and phase label may differ from authoritative astronomical predictions.
- The program does not calculate the Moon's exact position in the sky.
- It does not determine whether the Moon is visible from a particular location or account for local weather.
- The drawn Moon is an approximation, not a photograph or a detailed physical rendering.
- The current version does not yet include a photo-analysis feature or an observation journal.

These limitations are documented so the project's current capabilities are clear. A future version could use a trusted astronomy library or ephemeris for more accurate calculations.

## Requirements

- Python 3
- Tkinter available in your Python installation

No third-party Python packages are currently required by the code.

## How to Run

1. Download or clone this project.
2. Make sure Python 3 is installed.
3. Save the Python program as `moon_analyzer.py`.
4. Open a terminal or Command Prompt in the project folder.
5. Run:

   ```bash
   python moon_analyzer.py
   ```

   On some Windows installations, you may need to use:

   ```bash
   py moon_analyzer.py
   ```

6. Enter a date in `YYYY-MM-DD` format and select **Calculate**.

## Project Structure

```text
Moon-Observation-Analyzer/
├── moon_analyzer.py
├── README.md
└── screenshots/
    ├── main-window.png
    └── phase-result.png
```

The `screenshots/` folder is optional. Add screenshots of your own running application if you want to show the interface in your portfolio.

## What I Practiced

- Organizing a small Python program into functions.
- Working with dates and calculating elapsed days.
- Using conditional logic to assign phase labels.
- Creating a desktop interface with Tkinter.
- Drawing shapes on a Tkinter Canvas.
- Handling invalid user input.

## Future Improvements

- Improve phase accuracy using a reliable astronomy library or ephemeris.
- Add an observation journal with dates and notes.
- Save and review observations.
- Add charts to visualize recorded observations.
- Improve the lunar visualization and add clear information about its approximation.

---
