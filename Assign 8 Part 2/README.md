# Page's Coffee Co.
## Assignment 8 Part 2 - Data Analytics and Dashboard Development

### About My Dashboard

For the second part of this assignment, I decided to continue working with Page's Coffee Co. and make a sales dashboard to go along with my coffee ordering system.

I created my own fictional sales data using the same coffees, sizes, extras, and prices from the first part of this assignment. My dataset contains 35 records and seven columns, covering a week of coffee sales.

My dashboard allows someone to see how the coffee shop is doing, which coffees are selling the best, and how sales have changed throughout the week. I also wanted someone to be able to filter through the data based on the type of coffee, whether it was hot or iced, and the size, to see this specific sales data as well. 

I thought it would be fun to give my dashboard a coffee shop theme as well, which is why I chose the color scheme to remind me of espresso. 

### How to Run My Dashboard

Open the terminal in Visual Studio Code from the assignment folder.

Install the libraries if they are not already installed:

`python -m pip install pandas streamlit altair`

To run my dashboard, enter:

`python -m streamlit run coffee_dashboard.py`

The dashboard will open in a web browser.

### Testing

I did a few different tests to make sure everything on my dashboard was working the way I wanted it to.

I checked my sales totals, charts, and data table. I also tested each of my filters to make sure the information on my dashboard changed depending on what I selected.

I wanted to see what would happen if nothing was selected, so I also made sure my dashboard would display a message instead of running into an error.

### Screenshots

#### Sales Overview
![Sales Overview](screenshots/Sales_Overview.png)

#### Sales Analysis
![Sales Analysis](screenshots/Sales_Analysis.png)

#### Hot vs. Iced Coffee Sales
![Hot vs. Iced Coffee Sales](screenshots/Hot_vs_Iced_Sales.png)

#### Sales Data Table
![Sales Data Table](screenshots/Sales_Data_Table.png)

#### Iced Coffee Filter
![Iced Coffee Filter](screenshots/Iced_Coffee_Filter.png)

#### Empty Filter Validation
![Empty Filter Validation](screenshots/Empty_Filter_Validation.png)

### Reflection

For the second part of this assignment, I decided to stick with Page's Coffee Co. since I had so much fun with my first assignment part. I thought it would be interesting to make something that could be used on the other side of the business.

I had not really thought about how much could be done with sales data using Python. I learned how to use Pandas to go through my data, calculate different totals, and group things together. I could see how this would make things a lot easier for someone who is working with a lot more data than what I had created for this assignment.

When I was deciding what to include in my dashboard, I thought about what I would want to know if I actually had my own coffee shop. I wanted to see how much money I was making, how many coffees I was selling, how much someone was spending per coffee on average, and which coffee was selling the best. I also wanted to have different charts so that the information would be easier to look at and understand.

Something I found interesting was that there were only three more iced coffees sold than hot coffees in my fictional sales data, but there was quite a difference in how much money they brought in. I also found that Saturday was my best day for sales.

I did have a little bit of trouble getting everything to look the way I wanted it to. Some things were getting cut off, but once I moved some things around and changed how my charts were displayed, it looked a lot better than what it did at first.

I think I had more fun making my coffee ordering system in part one of the assignment, but I did really enjoy getting to see the sales side of things. After working on this assignment, I can see even more how useful Python could be if I decided to go into sales or to help develop something for a business regarding their sales. Being able to look at information like this could make it a lot easier for a business to know what they need to keep in stock and when they might need more employees working.