# Reflection: GitHub Copilot Data Cleaning Project

## What Copilot Generated

For this project, I used GitHub Copilot to help generate parts of my Python data cleaning script. I prompted Copilot by writing comments above my functions that explained what each function should do. The main functions that Copilot helped generate were the ones for handling missing values and removing invalid rows. Copilot suggested pandas-based solutions that converted columns to numeric values and filtered out incorrect rows, which gave me a strong starting point.

## What I Modified

Although Copilot provided useful code suggestions, I still had to modify the logic to better match my dataset and assignment requirements. I changed how missing values were handled so that rows with missing prices or quantities were dropped instead of filled. I also added logic to automatically detect which columns represented price and quantity by searching the column names for keywords. In addition, I adjusted variable names and simplified conditions so that the code was easier to read and understand.

## What I Learned About Data Cleaning

This project helped me understand how important data cleaning is before any real data analysis can happen. Even small problems like extra spaces in product names, missing prices, or negative quantities can completely change analysis results. I learned how to use pandas functions like `to_numeric`, `dropna`, and boolean filtering to clean real-world data.

## What I Learned About Using Copilot

Using GitHub Copilot showed me that it is a powerful tool for speeding up coding, but it is not perfect. Copilot was great for generating common pandas patterns, but it did not understand the full context of my assignment or dataset. I had to carefully review every suggestion and make changes to ensure the logic made sense.

## Overall Takeaway

This project helped me improve both my Python skills and my understanding of how to use AI tools responsibly. I learned that Copilot works best as a coding assistant rather than a replacement for thinking.
