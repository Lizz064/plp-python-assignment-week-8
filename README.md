Report of the Cord-19 Research Explorer.
Description: The purpose of the project is to create a research explorer on COVID-19.


1. Project Overview

The present project entails the analysis of the CORD-19 dataset to investigate the metadata of COVID-19 research and publication pattern. The dataset comprises of the paper titles, abstracts, authors, journals, publication dates and the source information.

2. Introduction: Data Loading and Exploration.

Dataset Loaded: `metadata.csv`
First Rows: The first 5 rows are shown to check the content.
Datatype Shape: After cleaning, the dataset had 19061 rows and 21 columns.
Types of column: Mixed (text, datetime, numeric).
Missing Values: addressed in key columns (title, journal, publish time).

3. Data Cleaning

changed publish time to date.
Took out year of publish time.
Added missing titles of No Title.
Reconciled missing journals with Unknown Journal.
Added column of abstract words count.
Rows that have been dropped and have no publish time.

 4. Analysis and Visualization of Data.
Publications Over Time Counted papers by year.
Top Journals: Number of papers: Top 10 journals.
Abstract Analysis: The average count of abstract words calculated.
Sample Data: Rows of sample to be verified.

5. Streamlit Application
Interactive Elements: Years slider to filter papers.
Visualizations Included:**
Bar chart of number of publications each year.
Top 10 journals chart.
Summary statistics display.
Sample Data Table: Shows filtered papers according to year selection.

6. Summary Statistics
 Total Papers: 8,854
 Unique Journals: 1,725
 The average length of the abstracts is 184.96 words.

7. Reflection

Problems encountered were processing of large databases memory and lack of value.
Overview Learned how to clean, analyze and visualize real-world datasets.
Acquired knowledge of Streamlit in interactive data presentation.

8. Conclusion

CORD-19 Research Explorer gives an opportunity to the users to interactively explore the trends in COVID-19 research. The visualizations and statistics will give information about the patterns and key journals of publication, and the content of the papers.


