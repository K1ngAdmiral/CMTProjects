import streamlit as st

st.set_page_config(page_title="CMT Student Portal", page_icon="client_black.png")

st.title("Welcome to CMT Student Portal")
st.write("Welcome to our Student Portal, here you can sign up and choose for various things while submitting the appropriate information needed.")
st.write("Our campus is based in Cape Town!")

st.success("Success!")
st.error("Error! Error! Error!")
st.warning("Unsuccessful!")
st.info("Fun fact :) Milk")

hobby = st.selectbox('Select a hobby', ["Gaming", "Reading", "Music", "Sleeping"])
st.write("You have selected", hobby, "as a hobby.")

hobby2 = st.multiselect("Select your hobbies: ", ["Cooking", "Golf", "Singing", "Photography"])
if hobby2:
    st.write("You've selected:", ", ".join(hobby2), "as hobbies.")

if st.button("Send", type="primary"):
    st.write("Message sent.")

name = st.text_input("Enter a name: ")
if st.button("Submit name") and name:
    st.write(f"Hello Mr {name}")

age = st.number_input("Enter age", min_value=0, max_value=120, step=1)
if st.button("Submit age"):
    st.write(f"Your age is {age}")

comment = st.text_area("Comment here!")
if comment:
    st.write(comment)
