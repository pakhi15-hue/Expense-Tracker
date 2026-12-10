import streamlit as st
from backend import add_expense, display_expenses, calculate_total, delete_expense, category_totals
from datetime import date

st.set_page_config(
    page_title= "Expense Tracker",
    page_icon= "🤑",
    layout= "wide",
    initial_sidebar_state= "auto"
)

st.title("Expense Tracker")

data = display_expenses()

with st.container(border=True):

    tab1, tab2, tab3 = st.tabs(["Add", "View", "Delete"])

    with tab1:
        categories =  ["Food & Drinks", "Transport", "Travel", "Clothes", "Utility", "Makeup & Skincare", "Hygiene"]
        col1, col2 = st.columns([1,2])
        with col1:
            with st.form("add form", clear_on_submit=True):
                name = st.text_input("Enter expense name:", placeholder="For eg. Lunch at cafe")
                expense_date = st.date_input("Date:", value=date.today())
                amount = st.number_input("Enter price:", min_value=0.0, step=1.0, format="%.1f" )
                category = st.selectbox("Select category:", categories)
                submitted = st.form_submit_button("Add expense")

            if submitted:
                if name.strip() == "" or amount <= 0:
                    st.error("Please enter a valid name or amount")
                else: 
                    add_expense(name, expense_date, amount, category)
                    st.success("Expense added successfully")
        with col2:
            st.subheader("Recent Expenses")
            if len(data)==0:
                st.write("Nothing added yet.")
            else:
                for e in reversed(data[-3:]):
                    with st.container(border=True):
                        st.markdown(f"**{e['Name']}** · ₹{e['Amount']:,.1f}")
                        st.caption(f"{e['Date']} · {e['Category']}")

    with tab2:
        total = calculate_total()
        st.subheader("Your Expenses")

        col3, col4 = st.columns(2)
        with col3:
            st.metric("Total Spending", f"₹{total:,.2f}")
        with col4:
            st.metric("Expenses",len(data))

        if len(data) == 0:
            st.write("No expenses recorded.")
        else:
            st.dataframe(data, use_container_width=True)
            totals = category_totals()
            chart_data = {
                "Category": list(totals.keys()),
                "Amount": list(totals.values())
            }
            st.subheader("Spending by Category")
            st.bar_chart(chart_data, x="Category", y="Amount")

    with tab3:
        if len(data) != 0:
            labels = []
            for n, e in enumerate(data, start=1):
                labels.append(f"{n}. {e['Name']} (₹{e['Amount']:,.2f}, {e['Date']})")

            choice = st.selectbox("Select which expense to delete-", labels)
            ind = labels.index(choice) + 1

            if st.button("Delete"):
                st.session_state.message = "Expense deleted successfully!"
                delete_expense(ind)
                st.rerun()

        else:
            st.write("No expense to delete.")

        if "message" in st.session_state:
            st.success(st.session_state.message)
            del st.session_state.message

