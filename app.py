
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# COMPACT DARK PURPLE DESIGN
st.markdown("""
<style>

/* Main page */
.stApp {
    background-color: #10101A;
    color: #FFFFFF;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 1rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 100%;
}

/* Reduce vertical gaps */
div[data-testid="stVerticalBlock"] {
    gap: 1rem;
}

h1 {
    font-size: 30px !important;
    margin-bottom: 0 !important;
    color: #FFFFFF !important;
}

h2, h3, h4 {
    color: #FFFFFF !important;
    margin-top: 0.3rem !important;
    margin-bottom: 0.3rem !important;
}

p {
    color: #E0DFEC;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #191927;
    border-right: 1px solid #35354B;
}

[data-testid="stSidebar"] * {
    color: #F1F0FA !important;
}

/* Captions */
[data-testid="stCaptionContainer"] p {
    color: #C2C0D3 !important;
    margin-bottom: 0 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #292443, #222237);
    padding: 18px;
    border-radius: 13px;
    border: 1px solid #514477;
    min-height: 115px;
}

[data-testid="stMetricLabel"] {
    color: #D5CFF0 !important;
    font-size: 14px !important;
}

[data-testid="stMetricValue"] {
    color: #C4A7FF !important;
    font-size: 23px !important;
    font-weight: 700 !important;
}

/* Input labels */
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stDateInput label {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background-color: #252538 !important;
    color: #FFFFFF !important;
    border: 1px solid #62518B !important;
}

/* Dropdown */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #252538 !important;
    color: #FFFFFF !important;
    border-color: #62518B !important;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background: #7952D6;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    background: #9B72F2;
    color: #FFFFFF !important;
}

/* Form */
[data-testid="stForm"] {
    background-color: #1B1B2B;
    border: 1px solid #39394F;
    border-radius: 12px;
    padding: 15px;
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #44445D;
    border-radius: 9px;
}

/* Alerts */
[data-testid="stAlert"] {
    background-color: #252538;
    color: #FFFFFF;
    border-radius: 9px;
}

/* Dividers */
hr {
    border-color: #39394F !important;
    margin: 0.7rem 0 !important;
}

/* Progress */
.stProgress > div > div > div {
    background-color: #A78BFA;
}

/* Remove excess header space */
header[data-testid="stHeader"] {
    background: transparent;
    height: 2rem;
}
/* Purple dropdown and date input styling */
div[data-baseweb="select"] > div {
    background-color: #252538 !important;
    border: 1px solid #7952D6 !important;
    color: white !important;
}

div[data-baseweb="select"] span {
    color: white !important;
}

div[data-baseweb="popover"] {
    background-color: #252538 !important;
}

div[data-baseweb="menu"] {
    background-color: #252538 !important;
}

div[data-baseweb="menu"] * {
    color: white !important;
}

div[data-testid="stDateInput"] input {
    background-color: #252538 !important;
    color: white !important;
    border: 1px solid #7952D6 !important;
}

/* Transaction history table */
[data-testid="stDataFrame"] {
    background-color: #1B1B2B !important;
    border: 1px solid #7952D6 !important;
}

/* Delete transaction dropdown */
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #252538 !important;
    color: white !important;
    border: 1px solid #7952D6 !important;
}
/* Transaction Type, Category and Select Transaction */
[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #252538 !important;
    border: 1px solid #7952D6 !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] * {
    color: #FFFFFF !important;
}

/* Dropdown options */
[data-baseweb="popover"] {
    background-color: #252538 !important;
}

[data-baseweb="menu"] {
    background-color: #252538 !important;
}

[data-baseweb="menu"] [role="option"] {
    background-color: #252538 !important;
    color: #FFFFFF !important;
}

[data-baseweb="menu"] [role="option"]:hover {
    background-color: #49366F !important;
}

/* Date input */
[data-testid="stDateInput"] input {
    background-color: #252538 !important;
    color: #FFFFFF !important;
    border: 1px solid #7952D6 !important;
    border-radius: 6px !important;
}

/* Transaction History table */
[data-testid="stDataFrame"] {
    background-color: #1B1B2B !important;
    border: 1px solid #7952D6 !important;
    border-radius: 9px !important;
}
</style>
""", unsafe_allow_html=True)


# DATABASE
conn = sqlite3.connect("expenses.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    amount REAL,
    category TEXT,
    date TEXT,
    description TEXT
)
""")
conn.commit()


# SIDEBAR
st.sidebar.title("💰 Smart Tracker")
st.sidebar.caption("PERSONAL FINANCE DASHBOARD")
st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    ["Dashboard", "Add Transaction", "Transaction History"]
)

st.sidebar.divider()
st.sidebar.caption("Smart Expense Tracker v1.0")


# LOAD DATA
df = pd.read_sql_query("SELECT * FROM transactions", conn)


# DASHBOARD
if page == "Dashboard":

    st.title("Financial Dashboard")
    st.caption("Your money overview, all in one place.")

    income = df[df["type"] == "Income"]["amount"].sum()
    expenses = df[df["type"] == "Expense"]["amount"].sum()
    savings = income - expenses
    savings_rate = savings / income * 100 if income > 0 else 0

    # FOUR SUMMARY CARDS
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Income", f"₹{income:,.2f}")
    col2.metric("Total Expenses", f"₹{expenses:,.2f}")
    col3.metric("Total Savings", f"₹{savings:,.2f}")
    col4.metric("Savings Rate", f"{savings_rate:.1f}%")

    # ANALYTICS
    st.subheader("Financial Analytics")

    expense_df = df[df["type"] == "Expense"].copy()

    chart1, chart2 = st.columns(2, gap="small")

    with chart1:

        st.markdown("### Category-wise Expenses")

        if not expense_df.empty:

            category_data = expense_df.groupby("category")["amount"].sum()

            fig, ax = plt.subplots(figsize=(5, 3.3))
            fig.patch.set_facecolor("#222237")
            ax.set_facecolor("#222237")

            ax.pie(
                category_data,
                labels=category_data.index,
                autopct="%1.1f%%",
                startangle=90,
                textprops={"color": "white", "fontsize": 9},
                wedgeprops={"width": 0.42, "edgecolor": "#222237"}
            )

            ax.axis("equal")
            fig.tight_layout(pad=0.5)
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

        else:
            st.info("Add expenses to view category-wise analysis.")

    with chart2:

        st.markdown("### Monthly Expenses")

        if not expense_df.empty:

            expense_df["date"] = pd.to_datetime(
                expense_df["date"], errors="coerce"
            )
            expense_df = expense_df.dropna(subset=["date"])

            if not expense_df.empty:

                expense_df["month"] = expense_df["date"].dt.strftime("%b %Y")
                monthly_data = expense_df.groupby("month")["amount"].sum()

                fig, ax = plt.subplots(figsize=(5, 3.3))
                fig.patch.set_facecolor("#222237")
                ax.set_facecolor("#222237")

                ax.bar(
                    monthly_data.index,
                    monthly_data.values,
                    color="#A78BFA",
                    width=0.55
                )

                ax.set_ylabel("Amount (₹)", color="white", fontsize=9)
                ax.tick_params(axis="x", colors="white", rotation=25, labelsize=8)
                ax.tick_params(axis="y", colors="white", labelsize=8)

                ax.spines["bottom"].set_color("#77778C")
                ax.spines["left"].set_color("#77778C")
                ax.spines["top"].set_visible(False)
                ax.spines["right"].set_visible(False)

                ax.grid(axis="y", alpha=0.2, color="white")
                fig.tight_layout(pad=0.5)

                st.pyplot(fig, use_container_width=True)
                plt.close(fig)

            else:
                st.info("No valid monthly expense data available.")

        else:
            st.info("Add expenses to view monthly analysis.")

    # SAVINGS SUMMARY
    st.subheader("Savings Summary")

    if income > 0:

        st.write(f"**Your total savings: ₹{savings:,.2f}**")
        st.progress(min(max(savings_rate / 100, 0.0), 1.0))
        st.caption(f"Savings rate: {savings_rate:.1f}%")

    else:
        st.info("Add income to calculate your savings.")


# ADD TRANSACTION
elif page == "Add Transaction":

    st.title("Add New Transaction")
    st.caption("Record your income and expenses.")

    with st.form("transaction_form"):

        col1, col2 = st.columns(2, gap="small")

        with col1:

            transaction_type = st.selectbox(
                "Transaction Type",
                ["Income", "Expense"]
            )

            amount = st.number_input(
                "Amount (₹)",
                min_value=1.0,
                step=100.0
            )

            category = st.selectbox(
                "Category",
                [
                    "Salary", "Food", "Travel", "Shopping",
                    "Education", "Bills", "Entertainment", "Other"
                ]
            )

        with col2:

            transaction_date = st.date_input("Date")
            description = st.text_input(
                "Description",
                placeholder="Enter transaction details"
            )

        submitted = st.form_submit_button(
            "Add Transaction",
            use_container_width=True
        )

    if submitted:

        cursor.execute("""
            INSERT INTO transactions
            (type, amount, category, date, description)
            VALUES (?, ?, ?, ?, ?)
        """, (
            transaction_type,
            amount,
            category,
            str(transaction_date),
            description
        ))

        conn.commit()
        st.success("Transaction saved successfully!")
        st.rerun()


# TRANSACTION HISTORY
elif page == "Transaction History":

    st.title("Transaction History")
    st.caption("View and manage your financial records.")

    if not df.empty:

        display_df = df.sort_values(
            "date", ascending=False
        ).reset_index(drop=True)

        display_df.insert(
            0, "Transaction No.", range(1, len(display_df) + 1)
        )

        st.dataframe(
            display_df.drop(columns=["id"]),
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Delete Transaction")

        id_to_label = {
            int(row["id"]): f"Transaction {i + 1}"
            for i, row in enumerate(display_df.to_dict("records"))
        }

        selected_id = st.selectbox(
            "Select Transaction",
            options=list(id_to_label.keys()),
            format_func=lambda x: id_to_label[x]
        )

        if st.button("Delete Transaction"):

            cursor.execute(
                "DELETE FROM transactions WHERE id = ?",
                (selected_id,)
            )

            conn.commit()
            st.success("Transaction deleted successfully!")
            st.rerun()

        st.subheader("Export Transactions")

        export_df = display_df.drop(columns=["id"])

        csv = export_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Transactions as CSV",
            data=csv,
            file_name="my_transactions.csv",
            mime="text/csv"
        )

    else:
        st.info("No transactions yet. Add your first transaction!")


# FOOTER
st.divider()
st.caption("Smart Expense Tracker | Personal Finance Dashboard")

conn.close()
