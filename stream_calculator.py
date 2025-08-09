import streamlit as st

st.title("Calculator")
num1 = st.number_input("Enter first numner:")
num2 = st.number_input("Enter second numner:")
operation = st.selectbox("Operation:",["Add","Subtract","Divide","Multiply"])

if st.button("Submit"):
    st.subheader("Result")

    if num1 and num2:
        if (operation == "Add"):
            result = num1+num2
            st.write(f"Your result is {result}")
        elif (operation == "Divide"):
            result = num1/num2
            st.write(f"Your result is {result}")
        elif (operation == "Multiply"):
            result = num1*num2
            st.write(f"Your result is {result}")    
        else:
            result = num1-num2
            st.write(f"Your result is {result}")
    else:
        st.warning("Please provide two values to continue")
