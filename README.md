# Expense Tracker

A simple **Tkinter-based expense tracker** in Python that allows users to log their expenses, categorize them, and visualize monthly spending using a pie chart.

## Features

* Add expenses with:

  * Amount
  * Category (Food, Transport, Entertainment, Other)
  * Date
* Save expenses to a CSV file (`expenses.csv`)
* Display a list of all recorded expenses
* Visualize monthly expenses by category with a **pie chart**

## Requirements

* Python 3.x
* `tkinter` (usually included with Python)
* `matplotlib` for plotting charts

Install dependencies via pip if needed:

```bash
pip install matplotlib
```

## Usage

1. Run the script:

```bash
python expense_tracker.py
```

2. **Add Expense**:

   * Enter the **amount**.
   * Select a **category** from the dropdown.
   * Enter the **date** in `YYYY-MM-DD` format.
   * Click **Add Expense**. The entry will appear in the list and be saved in `expenses.csv`.

3. **Show Monthly Chart**:

   * Click **Show Monthly Chart** to see a pie chart representing the distribution of expenses by category.

## File Structure

* `expense_tracker.py` – Main application script
* `expenses.csv` – Stores all expense records in the format:

```
Date, Category, Amount
2025-11-08, Food, 12.50
2025-11-08, Transport, 5.00
```

## Notes

* The application appends new expenses to `expenses.csv` each time.
* Pie chart shows the **total expenses per category** (aggregated from the CSV).
* Ensure the date is in `YYYY-MM-DD` format for consistency.

## Screenshots
![Expense Tracker Main Window](Screenshot.png)

## License

This project is open-source and free to use.
