package main

import (
	"fmt"
	"math"
)

// Calculate the average grade.
func calculateAverage(grades []float64) float64 {
	total := 0.0

	for _, grade := range grades {
		total += grade
	}

	return total / float64(len(grades))
}

// Find the highest grade.
func findHighest(grades []float64) float64 {
	highest := grades[0]

	for _, grade := range grades {
		if grade > highest {
			highest = grade
		}
	}

	return highest
}

// Find the lowest grade.
func findLowest(grades []float64) float64 {
	lowest := grades[0]

	for _, grade := range grades {
		if grade < lowest {
			lowest = grade
		}
	}

	return lowest
}

// Determine the letter grade based on the average.
func getLetterGrade(average float64) string {
	if average >= 90 {
		return "A"
	} else if average >= 80 {
		return "B"
	} else if average >= 70 {
		return "C"
	} else if average >= 60 {
		return "D"
	}

	return "F"
}

func main() {
	fmt.Println("Welcome to my Student Grade Analyzer!")
	fmt.Println("Enter five grades between 0 and 100:")
	fmt.Println()

	grades := []float64{}

	// Collect five grades and check for invalid input.
	for i := 1; i <= 5; i++ {
		var grade float64

		fmt.Printf("Enter grade %d: ", i)
		_, err := fmt.Scan(&grade)

		if err != nil || math.IsNaN(grade) || grade < 0 || grade > 100 {
			fmt.Println("Invalid input. Please enter a number between 0 and 100.")
			return
		}

		grades = append(grades, grade)
	}

	average := calculateAverage(grades)
	highest := findHighest(grades)
	lowest := findLowest(grades)
	letterGrade := getLetterGrade(average)

	// Display the final grade report.
	fmt.Println()
	fmt.Println("==============================")
	fmt.Println("     Student Grade Report")
	fmt.Println("==============================")
	fmt.Printf("Average: %.2f\n", average)
	fmt.Printf("Highest: %g\n", highest)
	fmt.Printf("Lowest: %g\n", lowest)
	fmt.Printf("Letter Grade: %s\n", letterGrade)
	fmt.Println("==============================")
}
