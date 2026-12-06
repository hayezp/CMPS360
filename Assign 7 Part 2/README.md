# Conference Ticket Booking System - Assign 7 Part 2

## About My Project

For the second part of this assignment, I made a Conference Ticket Booking System using Go. Since I had already worked with Go in Part 1, I felt a little better going into this assignment.

My program welcomes everyone to the Bison Up Conference and lets them know that there are 50 tickets available. It also shows the three different sessions that I chose for my conference.

The program asks someone to enter their first name, last name, email address, and how many tickets they would like to book.

Once someone books their tickets, the program lets them know how many tickets are still available and asks if they would like to make another reservation.

When there are no more tickets available or the user is done making reservations, the program shows a summary of all the bookings that were made.

## What You Need

- Go
- Visual Studio Code

## How to Run My Program

1. Open the `Assign 7 Part 2` folder in VS Code.
2. Open the terminal.
3. Type the following command:

   ```cmd
   go run main.go
   ```

4. Enter the information when asked.
5. Enter y if you would like to make another reservation or n if you are done.
6. The final booking summary will show up in the terminal.

## Conference Sessions

These are the three sessions I decided to go with for my conference:

- Introduction to Go
- Web Development
- Cybersecurity

## How My Program Works

I used an array to hold the three different conference sessions and a struct to keep each customer's information together.

I also used a slice to keep track of everyone who booked tickets. I wanted the program to remember the previous customers instead of losing their information every time someone else made a reservation.

I used a loop so I didn't have to restart the program every time I wanted to book more tickets.

Just like I did in Part 1, I also used separate functions. This time, I used them to collect the customer's information, check for errors, and display the bookings and final summary.

## How I Tested My Program

Just like in Part 1, I wanted to make sure my program worked when entering the correct information, but I also wanted to see what would happen if something that was not supposed to be entered was entered.

### Test 1 - Multiple Bookings

For my first test, I made two different reservations.

- Page Hayes - 3 tickets
- Sarah Smith - 5 tickets

I wanted to see if the program would remember my information after I made a reservation for someone else.

These were the results I got:

- Total bookings: 2
- Tickets sold: 8
- Tickets remaining: 42

Both names showed up in the final booking summary, and everything came back the way it was supposed to.

### Test 2 - Requesting Too Many Tickets

For my second test, I tried to book 55 tickets since I knew there were only 50 available.

This was the message I got:

```text
Error: not enough tickets available.
```

The program did not allow me to book the tickets, and there were still 50 tickets available.

### Test 3 - Invalid Email Address

For this test, I entered an email address without the @ symbol.

This was the message I got:

```text
Error: invalid email address.
```

The program caught the mistake and did not allow me to make a reservation.

### Test 4 - Invalid Name

For this test, I entered P instead of Page for my first name.

This was the message I got:

```text
Error: first and last names must contain at least two characters.
```

I wanted to make sure my program would catch this too. No reservation was made, and there were still 50 tickets available.

### Test 5 - Booking Zero Tickets

For this test, I entered zero when I was asked how many tickets I wanted to book.

This was the message I got:

```text
Error: you must book at least one ticket.
```

The program did not make a reservation.

### Test 6 - Booking Negative Tickets

Since I had already tested what would happen if I entered zero, I also wanted to see what would happen if I entered a negative number.

I entered -5 and got the same error message as my previous test.

I wanted to make sure that entering a negative number would not end up adding more tickets to the conference. There were still 50 tickets available after this test.

### Test 7 - Invalid Ticket Input

For this test, I wanted to see what would happen if the information entered for the number of tickets was not a valid whole number.

This was the message I got:

```text
Error: please enter a whole number for your tickets.
```

The program caught the mistake without crashing, and no reservation was made.

### Test 8 - Sold-Out Conference

For my last test, I decided to book all 50 tickets at once.

I was curious to see if the program would still ask me if I wanted to make another reservation even though there were no tickets left.

Instead, it let me know that all the tickets had been sold and went right to the final booking summary.

These were the results I got:

- Total bookings: 1
- Tickets sold: 50
- Tickets remaining: 0

All eight of my tests ended up working the way they were supposed to.

## Screenshots

I took screenshots of all eight tests to show that my program was working.

1. `Multiple_Bookings_Test.png` - Making two different reservations and getting the final booking summary.
2. `Too_Many_Tickets_Test.png` - Trying to book 55 tickets.
3. `Invalid_Email_Test.png` - Entering an email address without the @ symbol.
4. `Invalid_Name_Test.png` - Entering only one character for my first name.
5. `Zero_Tickets_Test.png` - Trying to book zero tickets.
6. `Negative_Tickets_Test.png` - Entering a negative number of tickets.
7. `Non_Numeric_Tickets_Test.png` - Entering invalid information for the number of tickets.
8. `Sold_Out_Test.png` - Booking all 50 tickets.

All eight screenshots can be found in my screenshots folder.

## What I Learned

I definitely felt a little more comfortable going into this assignment than I did with Part 1. It was also nice not having to go through all the trouble I had yesterday trying to get Go to work on my computer.

One thing that was different about this assignment was having to keep track of more than one person's information. I got to work with structs, arrays, and slices and see how they all worked together.

I did get a little confused when I switched from using fmt.Scan to bufio.Scanner. I actually ended up entering my full name where I was only supposed to enter my first name, which threw off the rest of the information I was entering. Once I realized what I was doing wrong, it made a lot more sense.

I also got some more practice with how Go handles errors. Since this was something I was curious about when I wrote my discussion post, I am glad I got to work with it in both parts of this assignment.

I wasn't too sure how I was going to feel about working with Go since we had spent so much time working with C#, but I actually had a lot of fun with these two assignments. I know I still need more practice, but I feel a lot more comfortable with Go now than I did when I first started.