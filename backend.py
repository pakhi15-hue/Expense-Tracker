expenses = []

def add_expense(name, expense_date, amount, category):
    dic1 = {
        "Date": str(expense_date),
        "Name": name,
        "Amount": amount,
        "Category": category
    }
    expenses.append(dic1)

def display_expenses():
    return expenses
       
def calculate_total():
    total =  0
    for i in expenses:
        a = i["Amount"]
        total += a
    return total

def delete_expense(index):
    if 1 <= index <= len(expenses):
        expenses.pop(index-1)
        return True
    else:
        return False


def category_totals():
    totals = {}
    for e in expenses:
        cat = e["Category"]
        totals[cat] = totals.get(cat, 0) + e["Amount"]
    return totals

    
