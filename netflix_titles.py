import pandas as pd
import os
# We'll use this to check our current directory

# --- 1. Load the data ---
# NOTE: Make sure the netflix_titles.csv file is in the SAME folder
# as where you save this Python file.
df = pd.read_csv('netflix_titles.csv')

# --- 2. Display the data ---
# We'll print the first 5 rows to confirm it loaded
print("--- First 5 Rows of the Dataset ---")
print(df.head())

# --- 3. Check the shape (rows and columns) ---
print("\n--- Dataset Shape (Rows, Columns) ---")
print(df.shape)

# Print a summary of the DataFrame, including the data types and non-null counts
print("\n--- Summary of Data Types and Non-Null Counts ---")
df.info()

# Print the total count of missing (null) values for each column
print("\n--- Count of Missing Values per Column ---")
print(df.isnull().sum())


# Create a list of columns that need to have their missing values filled
columns_to_fill = ['director', 'cast', 'country', 'date_added', 'rating', 'duration']

# Use the fillna() method to replace all missing values (NaN) in those columns with 'Unknown'
# The inplace=True argument modifies the DataFrame directly
df[columns_to_fill] = df[columns_to_fill].fillna('Unknown')

# For verification, let's run the check again to see if the counts are now zero
print("\n--- Verification: Missing Values After Cleaning ---")
print(df.isnull().sum())

# Use the value_counts() method on the 'type' column to count
# the occurrences of 'Movie' and 'TV Show'.
content_counts = df['type'].value_counts()

# Print the results
print("\n--- Distribution of Movies vs. TV Shows ---")
print(content_counts)

# Calculate and print the percentage for better context
total_titles = len(df)
movie_percent = (content_counts['Movie'] / total_titles) * 100
tv_show_percent = (content_counts['TV Show'] / total_titles) * 100

print(f"\nTotal Titles: {total_titles}")
print(f"Movies make up: {movie_percent:.2f}% of the library.")
print(f"TV Shows make up: {tv_show_percent:.2f}% of the library.")

# Create a list of all countries, splitting the comma-separated entries
# 1. Filter out the 'Unknown' entries first
# 2. Use str.split(',') to separate the countries
# 3. Use .explode() to put each country on its own row
# 4. Use str.strip() to remove any leading/trailing spaces
country_data = df[df['country'] != 'Unknown']['country'].str.split(',', expand=True).stack()
country_data = country_data.str.strip()

# Now, use value_counts() to get the counts for the top 10
top_countries = country_data.value_counts().head(10)

# Print the results
print("\n--- Top 10 Most Frequent Producing Countries ---")
print(top_countries)

# Check how many duplicate rows exist BEFORE removal
print(f"Number of duplicate rows found: {df.duplicated().sum()}")

# Remove duplicate rows. By default, it keeps the first occurrence.
# The 'inplace=True' modifies the DataFrame 'df' directly.
df.drop_duplicates(inplace=True)

# Verify the result
print(f"Number of rows after removing duplicates: {len(df)}")

# Display current column names for reference
print("Original Columns:", df.columns.tolist())

# Create a mapping of old names to new, clean names
column_mapping = {
    'show_id': 'show_id',
    'type': 'type',
    'title': 'title',
    'director': 'director',
    'cast': 'cast',
    'country': 'country',
    'date added': 'date_added',
# Remove space, use underscore
    'release_year': 'release_year',
    'rating': 'rating',
    'duration': 'duration',
    'listed_in': 'genre',
# Rename to a more intuitive 'genre'
    'description': 'description'
}

# Rename the columns using the mapping
df.rename(columns=column_mapping, inplace=True)

# Display new column names
print("New Columns:", df.columns.tolist())

# Display a few unique rating values BEFORE standardization
print("Ratings BEFORE standardization:", df['rating'].unique()[:5])

# Standardize the 'rating' column: remove leading/trailing spaces and make all lowercase
df['rating'] = df['rating'].str.strip().str.lower()

# Display a few unique rating values AFTER standardization
print("Ratings AFTER standardization:", df['rating'].unique()[:5])

# NOTE: For columns like 'country' or 'director', advanced standardization 
# (e.g., correcting 'U.S.A.' to 'United States') requires a dictionary lookup 
# or custom logic, which is more complex than a beginner step.

import matplotlib.pyplot as plt 
import seaborn as sns          

# Set the style for better looking plots
sns.set_style("whitegrid")

# --- BAR CHART CODE ---
# Create a figure and an axis for the plot
plt.figure(figsize=(10, 7)) 

sns.barplot(x=top_countries.values, y=top_countries.index, palette="viridis")

# Add a title and labels
plt.title('Top 10 Producing Countries on Netflix', fontsize=16)
plt.xlabel('Number of Titles', fontsize=12)
plt.ylabel('Country', fontsize=12)

# --- PIE CHART CODE ---
# This uses the 'content_counts' variable from Step 4

plt.figure(figsize=(8, 8))
plt.pie(content_counts, 
        labels=content_counts.index, 
        autopct='%1.1f%%', 
        startangle=90, 
        colors=['#E50914', '#221F1F'], 
        wedgeprops={'edgecolor': 'black'})
plt.title('Netflix Content Distribution (Movies vs. TV Shows)', fontsize=14)

# --- THE CRITICAL FIX FOR IDLE ---
# We ONLY call plt.show() once, after ALL figures have been defined.
# If you run it immediately after the first chart, it can sometimes block the second.
# Remove the two plt.show() calls from before and ONLY use this one at the end.
plt.show()


# normal comment