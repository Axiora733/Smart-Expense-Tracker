# Smart Expense Tracker
A personal finance management web application built using Python and Streamlit. Track income, expenses, and savings through an interactive dashboard with visual financial analytics.
## Live Demo
[Open Smart Expense Tracker](https://smart-expense-tracker-mafwqfsrdryrs5jcgynwuc.streamlit.app/)
## Features
- **Financial Dashboard** – View total income, expenses, savings, and savings rate.
- **Add Transactions** – Record income and expenses with category, date, and description.
- **Expense Analytics** – Visualize category-wise expenses using a doughnut chart.
- **Monthly Analysis** – Track monthly expenses with bar charts.
- **Transaction History** – View and manage previous transactions.
- **Delete Transactions** – Remove unwanted records.
- **CSV Export** – Download transaction records.
- **Savings Summary** – Monitor your savings and savings rate.
- **Dark Purple Theme** – Clean and modern user interface.
## Technologies Used
- Python
- Streamlit
- Pandas
- Matplotlib
- SQLite
## Project Structure
```text
Smart-Expense-Tracker/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── requirements.txt
├── expenses.db
└── README.md
```
## Installation and Setup
1. Clone the repository:
```bash
git clone https://github.com/Axiora733/Smart-Expense-Tracker.git
```
2. Navigate to the project folder:
```bash
cd Smart-Expense-Tracker
```
3. Install dependencies:

```bash
pip install -r requirements.txt
```
4. Run the application:

```bash
streamlit run app.py
```
5. Open the local URL displayed in your terminal.
## Database
The application uses SQLite to store transaction records, including income, expenses, categories, dates, and descriptions.
## Future Improvements
- Monthly budget planning
- Savings goals
- Advanced financial reports
- Downloadable PDF reports
## Author
**Axiora733**
GitHub: [Axiora733](https://github.com/Axiora733)
---
*Smart Expense Tracker – Manage your money smarter.*
