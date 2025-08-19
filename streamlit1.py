import streamlit as st
import pandas as pd
import seaborn as sns

#1 title and subheader
st.title("Data Analysis")
st.subheader("Data Analysis Using Python and Streamlit")

#2 Upload Dataset
upload = st.file_uploader("Upload Your Dataset in CSV format")
if upload is not None:
    data = pd.read_csv(upload)

#3 Show Dataset
if upload is not None:
    if st.checkbox("Preview Dataset"):
        if st.button("Head"):
            st.write(data.head())
        if st.button("Tail"):
            st.write(data.tail())
            
            
#4 Check Datatype of Each Column
if upload is not None:
    if st.checkbox("DataType of Each Column"):
        st.text("DataTypes")
        st.write(data.dtypes)
        
#5.find shape of our dataset(Number of rows and no of columns)
if upload is not None:
    data_shape = st.radio("What dimension you want to chec",('Rows','Columns'))
    
    if data_shape == 'Rows':
        st.text("Number of rows")
        st.write(data.shape[0])
    if data_shape == 'Columns':
        st.text("Number of Columns")
        st.write(data.shape[1])
    
    
#6 find null values in the Dataset 
if upload is not None:
    test = data.isnull().values.any()
    if test == True:
        if st.checkbox("Null value in the Dataset"):
            sns.heatmap(data.isnull())
            st.pyplot()
    else:
        st.success("Congractulation you have no missing values.")
        
        
#7 find duplicate values in the dataset
if upload is not None:
    test = data.duplicated().any()
    if test == True:
        st.warning("This dataset contains some duplicate values")
        dup = st.selectbox("Do you want to remove duplicate values?",\
                           ("Select One","Yes","No"))
        
        if dup == "Yes":
            data = data.drop_duplicates()
            st.text("Duplicate values are removed.")
        if dup == "No":
            st.text("Ok no problem")
            
            
#8 Get overall statistics
if upload is not None:
    if st.checkbox("Summary of the dataset"):
        st.write(data.describe(include = 'all'))
        

#9 About section
if st.button("About App"):
    st.text("Built with Streamlit")
    st.text("Thanks to streamlit")
    
#10 OWNER
if st.checkbox("OWNER"):
    st.success("MADE BY  'GAURAV KUMAR'")
        













