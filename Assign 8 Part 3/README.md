# Page's Coffee Co.
## Assignment 8 Part 3 - Web Scraping and Real-World Data Collection

### About My Program

For this last part of the assignment, I decided to continue working with Page's Coffee Co. and create a Coffee Market Analyzer.

My program now is able to collect actual coffee price data from a website and organizes all of the information using Pandas. I decided to focus on coffee prices from January 2020 through December 2024.

My program collects 60 monthly records containing four data fields. It calculates the average coffee price, the highest and lowest prices, and how much the price of coffee changed over those five years.

I also wanted my program to automatically export the information into a CSV file so that it could be used later.

### Data Source

U.S. Retail Coffee Prices - DataHub

https://datahub.io/core/us-coffee-prices

The dataset uses information from the U.S. Bureau of Labor Statistics.

My program retrieves the publicly available CSV file directly from the website rather than extracting information from HTML.

The prices used in my calculations are real retail coffee prices, not wholesale prices. The inflation-adjusted prices in the dataset are expressed in October 2026 dollars.

### How to Run My Program

Open the terminal in Visual Studio Code from the assignment folder.

Install the libraries if they are not already installed:

`python -m pip install requests pandas`

To run my program, enter:

`python coffee_market.py`

The program will display the collected data and calculations in the terminal and automatically create a file named `coffee_market_data.csv`.

An internet connection is needed to retrieve the data.

### Testing

I did a few different tests to make sure my program was working the way I wanted it and needed it to.

I made sure my program could successfully retrieve all of the information from the website, organize the data, do the calculations, and export everything into a CSV file.

I also wanted to see what would happen if my program couldn't connect to the website. I temporarily disconnected from Wi-Fi and ran my program to make sure it would display an error message.

### Screenshots

#### Successful Data Collection
![Successful Data Collection](screenshots/Successful_Data_Collection.png)

#### Coffee Market Analysis
![Coffee Market Analysis](screenshots/Coffee_Market_Analysis.png)

#### Exported Coffee Data
![Exported Coffee Data](screenshots/Exported_Coffee_Data.png)

#### Connection Error
![Connection Error](screenshots/Connection_Error.png)

### Reflection

For my last part of this module's assignments, I decided to stick with Page's Coffee Co. I thought it would be interesting to work with some actual coffee data after creating my own sales data for my second assignment, and to keep my theme going of a coffee shop. 

From what I have learned, web scraping is a way of using a program to collect information from a website rather than having to go through and collect all of that information yourself. For my program, I used Requests to get the information from the website and Pandas to organize my data and do my calculations. The website I used already had the data available in a CSV file, so I didn't have to work with the HTML itself, which was really nice. 

Something I hadn't really thought about before was that just because information is available online doesn't mean you are allowed to collect and use it. I think this is something developers need to be aware of, especially when it comes to copyright, privacy, and respecting the rules of a website. It is always best to make sure you are able to collect and use it before doing so. 

I felt like this assignment was a little more simple and to the point compared to the other two parts of the assignments. I had a little bit of trouble getting my data to display nicely in my terminal, but I was able to get that figured out.

I thought it was interesting to see just how much the price of coffee had gone up over the years. From January 2020 to December 2024, retail coffee prices went up by 62.34%. It gave me a better idea of some of the things I would have to take into consideration if I actually owned a coffee shop. I could see how being able to automatically collect this kind of information could help someone make decisions for their business and save them a lot of time.

I really enjoyed working with Python this week. I had a lot of fun coming up with my coffee ordering system and getting to play around with the styling of my dashboard. I think one of the things I like most about Python is how different all three of my assignments were, even though they all had to do with my little coffee shop. I still really like C# and Go, but I think Python is something I would like to spend more time working with, especially if I decided to go into sales. But I think for any furture career that I choose, learning and knowing Python, could help with so many things. 