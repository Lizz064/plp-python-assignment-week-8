# streamlit_app.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud

# ----------------------
# Title
# ----------------------
st.title("📊 CORD-19 COVID-19 Research Data Explorer")
st.write("Simple exploration of COVID-19 research papers (sample of 5000 rows)")

# ----------------------
# Part 1: Load Data Sample
# ----------------------
@st.cache_data
def load_data(sample_size=5000):
    df = pd.read_csv('../data/metadata.csv', low_memory=False, nrows=sample_size)
    return df

df = load_data()
st.success(f"✅ Loaded a sample of {len(df)} rows")
st.dataframe(df.head(5))

# ----------------------
# Part 2: Data Cleaning & Preparation
# ----------------------
important_cols = ['title', 'abstract', 'publish_time', 'journal', 'authors', 'source_x']

# Drop rows with missing title or publish_time
df_clean = df.dropna(subset=['title', 'publish_time']).copy()
df_clean['abstract'] = df_clean['abstract'].fillna('')
df_clean['journal'] = df_clean['journal'].fillna('Unknown')
df_clean['authors'] = df_clean['authors'].fillna('Unknown')
df_clean['source_x'] = df_clean['source_x'].fillna('Unknown')

# Convert publish_time to datetime
df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')
df_clean = df_clean.dropna(subset=['publish_time'])

# Extract year
df_clean['year'] = df_clean['publish_time'].dt.year

# Abstract word count
df_clean['abstract_word_count'] = df_clean['abstract'].apply(lambda x: len(str(x).split()))

st.write("### Sample of cleaned data")
st.dataframe(df_clean.head(5))

# ----------------------
# Part 3: Data Analysis & Visualization
# ----------------------
st.header("📊 Data Analysis & Visualization")

# Papers by Publication Year
st.subheader("📅 Papers by Publication Year")
year_counts = df_clean['year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Top Journals
st.subheader("🏛 Top Journals Publishing COVID-19 Research")
top_journals = df_clean['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Most Frequent Words in Titles
st.subheader("📝 Most Frequent Words in Titles")
titles = df_clean['title'].dropna().tolist()
words = " ".join(titles).lower().split()
stopwords = set(["the","and","of","in","on","for","with","a","to","by","an"])
words = [w for w in words if w not in stopwords]
word_counts = Counter(words)
most_common = word_counts.most_common(20)
st.write(pd.DataFrame(most_common, columns=["Word", "Count"]))

# Word Cloud of Titles
st.subheader("☁️ Word Cloud of Paper Titles")
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(" ".join(words))
plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
st.pyplot(plt)

# Distribution of Papers by Source
st.subheader("🔖 Distribution of Paper Counts by Source")
source_counts = df_clean['source_x'].value_counts()
st.bar_chart(source_counts)

# ----------------------
# Part 4: Interactivity
# ----------------------
st.header("⚡ Interactive Filters")

# Year Range Slider
year_min = int(df_clean['year'].min())
year_max = int(df_clean['year'].max())
selected_years = st.slider("Select publication year range:", year_min, year_max, (year_min, year_max))

# Filter by selected years
df_filtered = df_clean[(df_clean['year'] >= selected_years[0]) & (df_clean['year'] <= selected_years[1])]

# Journal Dropdown
journals = ['All'] + sorted(df_clean['journal'].dropna().unique().tolist())
selected_journal = st.selectbox("Select Journal:", journals)
if selected_journal != 'All':
    df_filtered = df_filtered[df_filtered['journal'] == selected_journal]

# Source Dropdown
sources = ['All'] + sorted(df_clean['source_x'].dropna().unique().tolist())
selected_source = st.selectbox("Select Source:", sources)
if selected_source != 'All':
    df_filtered = df_filtered[df_filtered['source_x'] == selected_source]

st.write(f"Showing {len(df_filtered)} papers after filters")

# Update charts with filtered data
st.subheader("📅 Papers by Publication Year (Filtered)")
year_counts_filtered = df_filtered['year'].value_counts().sort_index()
st.bar_chart(year_counts_filtered)

st.subheader("🏛 Top Journals (Filtered)")
top_journals_filtered = df_filtered['journal'].value_counts().head(10)
st.bar_chart(top_journals_filtered)

st.subheader("🔖 Distribution of Papers by Source (Filtered)")
source_counts_filtered = df_filtered['source_x'].value_counts()
st.bar_chart(source_counts_filtered)

# ----------------------
# Part 5: Documentation & Reflection
# ----------------------
st.header("📝 Summary & Reflection")

st.subheader("Key Insights")
st.markdown("""
- Most COVID-19 research papers in the sample were published between 2019 and 2020.
- Top journals include *BMC Infect Dis*, *Crit Care*, *Emerg Infect Dis*, and *Front Immunol*.
- Titles often contain words like 'COVID', 'SARS-CoV-2', 'infection', and 'vaccine'.
- PMC is the most common source in the dataset.
""")

st.subheader("Reflections")
st.markdown("""
- Loading the full dataset required sampling due to memory constraints.
- Cleaning missing values and standardizing dates was critical for analysis.
- Interactive filters make it easy to explore subsets of data by year, journal, or source.
- Visualization helps identify trends, popular journals, and word patterns in paper titles.
""")


