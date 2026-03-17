import streamlit as st

# QUESTION 1
st.title("Welcome GUI App")
st.write("This is my first graphical interface")

# QUESTION 2
name = st.text_input("Enter your name")

if name:
    st.write("Hello, " + name + "!")

if st.button("Click Me"):
    st.write("Button clicked!")

num1 = st.number_input("Number 1")
num2 = st.number_input("Number 2")

if st.button("Add Numbers"):
    st.write("Sum =", num1 + num2)

if st.checkbox("Show Greeting"):
    st.write("Have a nice day!")

st.write("----------------------------------")

st.header("Mini App")

name2 = st.text_input("Enter your name for mini app")
num3 = st.number_input("Enter number 1")
num4 = st.number_input("Enter number 2")

submit = st.button("Submit")

greet = st.checkbox("Show Greeting (Mini App)")

if submit:
    result = num3 + num4
    st.write("Hello, " + name2 + "!")
    st.write("The sum of your numbers is " + str(result) + ".")

if greet:
    st.write("Have a nice day!")