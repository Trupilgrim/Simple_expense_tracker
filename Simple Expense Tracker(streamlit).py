import streamlit as st

import pandas as pd

if "expenses" not in st.session_state:
    st.session_state.expenses= []

if "expense_id" not in st.session_state:
    st.session_state.expense_id =1



class Expense:
    def __init__(self,expense_id, date, amount,description, category):
        self.expense_id = expense_id
        self.date= date
        self.amount =amount
        self.description =description
        self.category = category
      
    
    def to_dict(self):
        return{
            "ID":self.expense_id,
            "Date":self.date,
            "Amount": self.amount,
            "Description": self.description,
            "Category": self.category
        }





st.title("Welcome to your Expense Tracker")

st.subheader("Enter expense")



with st.form(key ="expense"):
    expense_id = st.session_state.expense_id
    date= st.date_input("Enter Date")
    amount = st.number_input("Enter the amount")
    description = st.text_area("Enter Expense Description")
    category = st.text_input("Enter the category")

    submit_button = st.form_submit_button(label="Log expense")
    if submit_button:
        if amount == 0: 
            st.warning("Please input amount") 
        if description  == "":
            st.warning("Please Enter Description/Category")

        if category == "":
            st.warning("Please Enter Description/Category")
        
        else:
            expense = Expense(expense_id, date,amount, description, category)
            st.session_state.expenses.append(expense)
            st.session_state.expense_id +=1
            
       
   



list_expenses =[]

total =0

with st.form(key ="deletion_form"):
        selected_id = int(st.number_input("Enter id to delete expense", min_value=0,step =1))
        submit_button = st.form_submit_button(label="delete")
        if submit_button:
            match = False
            for expense in st.session_state.expenses:
                        st.write(expense.expense_id)
                        if selected_id == expense.expense_id:
                            st.session_state.expenses.remove(expense)
                            match = True
                            break
            if match == False:
                        st.write("ID not found, Re-Enter")


for expense in st.session_state.expenses:
    total+= expense.amount
    expense_dict = expense.to_dict()
    list_expenses.append(expense_dict)


df = pd.DataFrame(list_expenses)
editable_df = st.data_editor(df)
st.write(f"You have spent ${total}")



       


 

                

if st.button("Clear Expenses"):
    st.session_state.expenses = []
    st.session_state.expense_id = 1





