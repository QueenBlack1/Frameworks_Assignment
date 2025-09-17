import sys
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CORD-19 Metadata Analysis")
st.write("COVID-19 research papers")

try:
    df = pd.read_csv("https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge?resource=download&select=metadata.csv")
except:
    
    df = pd.DataFrame({
        "title": ["Sample Paper " + str(i) for i in range(1, 21)],
        "publish_time": ["2020-01-01", "2020-02-01", "2020-03-01", "2021-01-01"] * 5,
        "journal": ["Journal A", "Journal B", "Journal C", "Journal D", "Journal E"] * 4
    })

df["2022-06-02"] = pd.to_datetime(df["2022-06-02"], errors="coerce")
df["2022"] = df["2022-06-02"].dt.year

if "journal" in df.columns:("title, abstract, publish_time, authors, journal, sources_x")
    df["journal"] = df["journal"].fillna("Unknown Journal")

def new_func():
    year_range = st.slider("Select year range", 2019, 2022, (2020, 2021))
    return year_range

year_range = new_func()
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

st.subheader("Sample Papers")
st.write(filtered[["title", "journal", "publish_time"]].head(10))

st.subheader("Publications by Year")
year_counts = filtered["year"].value_counts().sort_index()
fig, ax = plt.subplots()
ax.bar(year_counts.index, year_counts.values, color="skyblue")
ax.set_xlabel("Year")  
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

st.subheader("Top 5 Journals")
if len(filtered) > 0 and "journal" in filtered.columns:
    top_journals = filtered["journal"].value_counts().head(5)
    fig, ax = plt.subplots()
    ax.barh(top_journals.index, top_journals.values, color="lightcoral")
    ax.set_xlabel("Number of Papers")
    ax.set_ylabel("Journal")
    st.pyplot(fig)
else:
    st.write("No journal data available in the filtered dataset")
