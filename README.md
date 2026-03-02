## Indian Expense Tracker 🇮🇳
A lightweight, local-first personal finance manager built with Streamlit and Pandas. Designed for Indian users to track daily expenses in Rupees (₹) with manual data entry, real-time visuals, and Excel reporting.

## Features
Manual Data Entry: Simple form to add expenses with Date, Category, and Description.
Indian Rupee Support: All calculations and visuals are pre-set to ₹ (INR).
Dynamic Visuals: Auto-generating bar charts and metrics for category-wise spending.
Data Management: View all transactions in a clean table with the ability to Delete specific entries by ID.
Budget Alerts: Built-in logic to warn you when you exceed category limits (e.g., Food, Transport).
Professional Exports: Generate and download Excel (.xlsx) and CSV reports instantly.

## Tech Stack

Language: Python 3.14
Framework: Streamlit (Web UI)
Data Handling: Pandas
Excel Engine: XlsxWriter

## Getting Started
1. Clone the Repository
Bash
git clone https://github.com/your-username/indian-expense-tracker.git
cd indian-expense-tracker
2. Install Dependencies
Make sure you have Python installed, then run:

## Bash
pip install streamlit pandas xlsxwriter
3. Run the App
Bash
streamlit run expense_tracker.py

## Project Structure
expense_tracker.py: The main application logic and UI.
requirements.txt: List of Python packages required.
README.md: Documentation for the project.

## Usage Guide
Add Expense: Fill out the form at the top and click "Save Transaction."
View & Analyze: Scroll down to see the "Spending Analysis" and bar charts.
Delete: If you make a mistake, find the ID of the row in the table, enter it in the delete box, and click "Delete."
Export: Click the "Download Excel Report" button to save your data for external use.
