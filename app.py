import streamlit as st 
import numpy as np 
from model import train 

# title 
st.title("hello world ai app")
st.subheader("a simple regression model")

#train model
model=train()
 
#SIDEBAR
st.sidebar.header("input features ")
input_value=st.sidebar.slider ("selcet value of x ",1,10,1)
#prediction 
input_array=np.array([[input_value]])
prediction = model.predict(input_array)

#display result
st.write(f"### input value :{input_value }")
st.write(f"### output value :{prediction[0]:.2f}")

