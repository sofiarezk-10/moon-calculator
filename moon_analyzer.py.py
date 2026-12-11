"""Moon Observation Analyzer — beginner-friendly first milestone.

This program estimates the Moon's phase from a reference new-moon date. It is
intended as a learning aid; a future version can use a precision ephemeris.
"""

from datetime import date, datetime
import math
import tkinter as tk
from tkinter import messagebox


# A known new moon in UTC, used as the starting point for the cycle estimate.
REFERENCE_NEW_MOON = date(2000, 1, 6)
SYNODIC_MONTH_DAYS = 29.530588853


def moon_phase(on_date: date) -> tuple[float, str]:
    """Return the estimated cycle fraction and a familiar phase label."""
    days_since_new = (on_date - REFERENCE_NEW_MOON).days
    fraction = (days_since_new / SYNODIC_MONTH_DAYS) % 1
    age = fraction * SYNODIC_MONTH_DAYS

    if age < 1.85 or age >= 27.68:
        name = "New Moon"
    elif age < 5.54:
        name = "Waxing Crescent"
    elif age < 9.22:
        name = "First Quarter"
    elif age < 12.91:
        name = "Waxing Gibbous"
    elif age < 16.60:
        name = "Full Moon"
    elif age < 20.29:
        name = "Waning Gibbous"
    elif age < 23.98:
        name = "Last Quarter"
    else:
        name = "Waning Crescent"
    return fraction, name


def draw_moon(canvas: tk.Canvas, fraction: float) -> None:
    """Draw an approximate illuminated Moon for the chosen cycle fraction."""
    canvas.delete("all")
    x0, y0, diameter = 45, 25, 210
    center = x0 + diameter / 2
    radius = diameter / 2
    canvas.create_oval(x0, y0, x0 + diameter, y0 + diameter,
                       fill="#252c42", outline="#cbd5e1", width=2)

    # The illuminated fraction grows from 0 to 1 and then shrinks.
    waxing = fraction < 0.5
    illumination = (1 - math.cos(2 * math.pi * fraction)) / 2
    limb_width = max(1, diameter * abs(1 - 2 * illumination))
    if illumination >= 0.98:
        canvas.create_oval(
            x0, y0, x0 + diameter, y0 + diameter,
            fill="#f4edcf", outline="#cbd5e1", width=2
        )
        return
    if illumination <= 0.5:
        # Crescent: a thin bright limb plus a curved terminator.
        if waxing:
            canvas.create_arc(x0, y0, x0 + diameter, y0 + diameter,
                              start=90, extent=180, fill="#f4edcf", outline="")
            canvas.create_oval(center - limb_width / 2, y0, center + limb_width / 2,
                               y0 + diameter, fill="#252c42", outline="")
        else:
            canvas.create_arc(x0, y0, x0 + diameter, y0 + diameter,
                              start=270, extent=180, fill="#f4edcf", outline="")
            canvas.create_oval(center - limb_width / 2, y0, center + limb_width / 2,
                               y0 + diameter, fill="#252c42", outline="")
    else:
        # Gibbous: mostly bright with a curved dark edge.
        canvas.create_oval(x0, y0, x0 + diameter, y0 + diameter,
                           fill="#f4edcf", outline="")
        dark_width = max(1, diameter * abs(1 - 2 * illumination))
        dark_x = x0 if waxing else x0 + diameter - dark_width
        canvas.create_oval(dark_x, y0, dark_x + dark_width, y0 + diameter,
                           fill="#252c42", outline="")


def update_result() -> None:
    try:
        selected_date = datetime.strptime(date_entry.get().strip(), "%Y-%m-%d").date()
    except ValueError:
        messagebox.showerror("Check the date", "Enter a date as YYYY-MM-DD, for example 2026-10-09.")
        return

    fraction, name = moon_phase(selected_date)
    age = fraction * SYNODIC_MONTH_DAYS
    result_label.config(text=f"{name}\nEstimated lunar age: {age:.1f} days")
    draw_moon(moon_canvas, fraction)


root = tk.Tk()
root.title("Moon Observation Analyzer — Milestone 1")
root.geometry("370x460")
root.resizable(False, False)
root.configure(bg="#111827")

tk.Label(root, text="Moon Observation Analyzer", font=("Segoe UI", 17, "bold"),
         fg="#f9fafb", bg="#111827").pack(pady=(20, 5))
tk.Label(root, text="Choose a date to estimate the Moon's phase", font=("Segoe UI", 10),
         fg="#cbd5e1", bg="#111827").pack(pady=(0, 12))

date_row = tk.Frame(root, bg="#111827")
date_row.pack()
date_entry = tk.Entry(date_row, font=("Consolas", 12), width=13, justify="center")
date_entry.insert(0, date.today().isoformat())
date_entry.pack(side="left", padx=5)
tk.Button(date_row, text="Calculate", command=update_result, font=("Segoe UI", 10),
          bg="#2563eb", fg="white", activebackground="#1d4ed8", relief="flat").pack(side="left", padx=5)

moon_canvas = tk.Canvas(root, width=300, height=260, bg="#111827", highlightthickness=0)
moon_canvas.pack(pady=(8, 0))
result_label = tk.Label(root, text="", font=("Segoe UI", 14, "bold"),
                        fg="#fef3c7", bg="#111827", justify="center")
result_label.pack(pady=4)
tk.Label(root, text="Approximate phase estimate; local visibility depends on location and weather.",
         font=("Segoe UI", 8), fg="#94a3b8", bg="#111827", wraplength=320).pack(pady=(8, 12))

update_result()
root.mainloop()
