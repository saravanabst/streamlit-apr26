import streamlit as st

st.title("My first streamlit app")
st.header("_Streamlit_ is :blue[STREAMLIT APP]")
st.write("This is my first streamlit app, I am learning how to use streamlit to create web apps for machine learning projects.")
st.write("Streamlit is a great tool for creating interactive web apps for machine learning projects. It allows you to quickly create and deploy web apps without having to worry about the underlying infrastructure.")
st.write("In this app, I will be using streamlit to create a simple web app that allows users to input their name and get a personalized greeting.")
name = st.text_input("Saravanakumar Kannan")
agree = st.checkbox("I agree with SK")
if agree:
    st.write("Great!")

import streamlit as st

genre = st.radio(
    "What's your favorite movie genre",
    ["Comedy", "Drama", "Documentary"])

if genre == "Comedy":
    st.write("You selected comedy And you are a fun person")

elif genre == "Drama":
    st.write("You selected drama And you are a emotional person")

else:st.write("You selected documentary And you are a curious person")

number1 = st.number_input("Insert a number")
number2 = st.number_input("Insert another number")

if st.button("Add"):
    st.write("The SUM of the numbers is ", number1 + number2)

   