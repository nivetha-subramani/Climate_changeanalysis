import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Title of the app
st.title("🌍 Climate Change Impact Analysis")

# Upload dataset
uploaded_file = st.file_uploader("Upload Climate Dataset (CSV)", type=["csv"])
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("✅ Dataset Uploaded Successfully!")

    # Show dataset preview
    st.subheader("📊 Dataset Preview")
    st.dataframe(df.head())

    # Dataset Info
    st.subheader("📈 Dataset Summary")
    st.write(df.describe())

    # Select column for visualization
    st.subheader("📉 Climate Data Visualization")
    column = st.selectbox("Select a column to visualize", df.columns)

    if df[column].dtype in ['int64', 'float64']:
        fig, ax = plt.subplots()
        sns.lineplot(x=df.index, y=df[column], ax=ax)
        ax.set_title(f"{column} Trend Over Time")
        st.pyplot(fig)

    # Correlation heatmap
    st.subheader("🔗 Correlation Heatmap")
    fig, ax = plt.subplots(figsize=(8,6))
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm", ax=ax)
    st.pyplot(fig)

    # Future Scope / ML Model (Dummy for now)
    st.subheader("🤖 Future Prediction Model")
    st.info("You can integrate ML models here (like rainfall prediction, temperature forecasting, etc.)")
else:
    st.warning("⚠️ Please upload a dataset to start analysis.")
