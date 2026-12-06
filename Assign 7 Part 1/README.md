
# Student Grade Analyzer - Assign 7 Part 1

## About My Project

For this assignment, I made a Student Grade Analyzer using Go. I had never worked with Go before this assignment, so this was all pretty new to me.

My program asks someone to enter five grades between 0 and 100. After all five grades are entered, it gives them their average, highest grade, lowest grade, and letter grade.

I also made sure that if someone enters a grade that is not between 0 and 100 or enters letters instead of numbers, the program lets them know they entered something wrong.

## What You Need

- Go
- Visual Studio Code

## How to Run My Program

1. Open the `Assign 7 Part 1` folder in VS Code.
2. Open the terminal.
3. Type the following command:

   ```cmd
   go run main.go
   ```

4. Enter the five grades when asked.
5. The Student Grade Report will show up in the terminal.

## How My Program Works

I used a slice to hold the five grades and a loop so I didn't have to write out the same code for each grade.

I also used separate functions to figure out the average,
highest grade, lowest grade, and letter grade.

This is the grading scale I used for my program:

| Average | Letter Grade |
|---|---|
| 90 and above | A |
| 80 to below 90 | B |
| 70 to below 80 | C |
| 60 to below 70 | D |
| Below 60 | F |

## How I Tested My Program

I wanted to make sure my program worked when entering the
correct information, but I also wanted to see what would
happen if something that was not supposed to be entered, was entered. 

### Test 1 - Entering Valid Grades

For my first test, I entered these five grades:

- 95
- 88
- 92
- 85
- 90

These were the results I got:

```text
Student Grade Report

Average: 90.00
Highest: 95
Lowest: 85
Letter Grade: A
```

Everything came back the way it was supposed to.

### Test 2 - Entering an Invalid Grade

For my second test, I entered 105 as my first grade since
grades are only supposed to be between 0 and 100.

This was the message I got:

```text
Invalid input. Please enter a number between 0 and 100.
```

The program stopped and didn't allow me to continue with
the wrong grade.

### Test 3 - Entering Letters Instead of Numbers

For my last test, I entered abc instead of a number.

I wanted to make sure my program would catch this too.
It gave me the same error message as my second test and
stopped without crashing.


### Test 4 - Sample Grades

For this test, I used the sample grades that were given
to us in the assignment.

- 85
- 92
- 78
- 96
- 89

These were the results I got:

- Average: 88.00
- Highest: 96
- Lowest: 78
- Letter Grade: B

Everything came back the way it was supposed to.

### Test 5 - All Zeros

For this test, I entered zero for all five grades.
I wanted to make sure zero would still be accepted
since it is the lowest grade someone can enter.

These were my results:

- Average: 0.00
- Highest: 0
- Lowest: 0
- Letter Grade: F

### Test 6 - All Hundreds

I did the same thing for this test, but instead of
entering all zeros, I entered 100 for all five grades.

These were my results:

- Average: 100.00
- Highest: 100
- Lowest: 100
- Letter Grade: A

### Test 7 - Entering a Negative Grade

For my last test, I entered -5 as my first grade.

Since I had already tested a grade higher than 100,
I also wanted to see what would happen if I entered
a grade below zero.

I got the same error message as I did with my other
two invalid input tests, and the program stopped.

All seven of my tests ended up working the way they
were supposed to.

## Screenshots
I took screenshots of all seven tests to show that my
program was working.

1. `Valid_Grades_Test.png` - Entering five grades and getting the correct results.
2. `Invalid_Grade_Test.png` - Entering a grade higher than 100.
3. `Non_Numeric_Input_Test.png` - Entering letters instead of a number.
4. `Sample_Grades_Test.png` - Using the sample grades from the assignment.
5. `All_Zeros_Test.png` - Entering zero for all five grades.
6. `All_Hundreds_Test.png` - Entering 100 for all five grades.
7. `Negative_Grade_Test.png` - Entering a grade below zero.

All seven screenshots can be found in my screenshots folder.


## What I Learned
I actually had a little bit of trouble getting Go set up
on my computer at first. Even after installing it, VS Code wasn't recognizing it. Once I got that figured out and completely restarted my computer, I was finally able to start working.

One thing I was curious about going into this assignment
was how Go handles errors compared to C#. I mentioned this in my discussion post before I had even started working with Go, so it was nice to finally see what I had been reading about and how it actually worked.

I also learned how to use slices, loops, and functions in
Go. I am still getting used to how everything is written,
but I feel like things are already starting to make a
little more sense now that I have actually worked with it.

I know I still need more practice, but I am happy that I
was able to get my first Go program up and running. I did have a lot of fun with this assignment. 
