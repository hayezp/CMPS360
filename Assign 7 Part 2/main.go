package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

const conferenceName = "Bison Up Conference"
const conferenceTickets = 50

type Booking struct {
	FirstName string
	LastName  string
	Email     string
	Tickets   int
}

// Read information entered by the customer.
func readInput(scanner *bufio.Scanner, prompt string) (string, bool) {
	fmt.Print(prompt)

	if !scanner.Scan() {
		return "", false
	}

	return strings.TrimSpace(scanner.Text()), true
}

// Collect the customer's booking information.
func getBooking(scanner *bufio.Scanner) (Booking, error) {
	var customer Booking
	var ok bool

	customer.FirstName, ok = readInput(scanner, "Enter your first name: ")
	if !ok {
		return customer, fmt.Errorf("input ended")
	}

	customer.LastName, ok = readInput(scanner, "Enter your last name: ")
	if !ok {
		return customer, fmt.Errorf("input ended")
	}

	customer.Email, ok = readInput(scanner, "Enter your email address: ")
	if !ok {
		return customer, fmt.Errorf("input ended")
	}

	ticketInput, ok := readInput(scanner, "How many tickets would you like? ")
	if !ok {
		return customer, fmt.Errorf("input ended")
	}

	tickets, err := strconv.Atoi(ticketInput)

	if err != nil {
		return customer, fmt.Errorf("please enter a whole number for your tickets")
	}

	customer.Tickets = tickets

	return customer, nil
}

// Check the customer's information before booking.
func validateBooking(customer Booking, remainingTickets int) error {
	if len(customer.FirstName) < 2 || len(customer.LastName) < 2 {
		return fmt.Errorf("first and last names must contain at least two characters")
	}

	emailParts := strings.Split(customer.Email, "@")

	if len(emailParts) != 2 ||
		emailParts[0] == "" ||
		emailParts[1] == "" ||
		strings.ContainsAny(customer.Email, " \t") {
		return fmt.Errorf("invalid email address")
	}

	if customer.Tickets <= 0 {
		return fmt.Errorf("you must book at least one ticket")
	}

	if customer.Tickets > remainingTickets {
		return fmt.Errorf("not enough tickets available")
	}

	return nil
}

// Display all current bookings.
func displayBookings(bookings []Booking) {
	fmt.Println("\nCurrent Bookings:")

	if len(bookings) == 0 {
		fmt.Println("No bookings have been made.")
	}

	for i, customer := range bookings {
		fmt.Printf("%d. %s %s - %d tickets\n",
			i+1, customer.FirstName, customer.LastName, customer.Tickets)
	}
}

// Display the final conference booking summary.
func displaySummary(bookings []Booking, remainingTickets int) {
	fmt.Println("\n================================")
	fmt.Println("    Conference Booking Summary")
	fmt.Println("================================")
	fmt.Printf("Total bookings: %d\n", len(bookings))
	fmt.Printf("Tickets sold: %d\n", conferenceTickets-remainingTickets)
	fmt.Printf("Tickets remaining: %d\n", remainingTickets)

	displayBookings(bookings)

	fmt.Println("\nThank you for visiting the Bison Up Conference!")
}

func main() {
	remainingTickets := conferenceTickets
	bookings := []Booking{}
	scanner := bufio.NewScanner(os.Stdin)

	sessions := [3]string{
		"Introduction to Go",
		"Web Development",
		"Cybersecurity",
	}

	fmt.Printf("Welcome to the %s!\n", conferenceName)
	fmt.Printf("Available tickets: %d\n", remainingTickets)

	fmt.Println("\nConference Sessions:")

	for i, session := range sessions {
		fmt.Printf("%d. %s\n", i+1, session)
	}

	// Continue booking until the customer exits or tickets sell out.
	for remainingTickets > 0 {
		fmt.Println("\nLet's book your tickets!")

		customer, err := getBooking(scanner)

		if err != nil {
			fmt.Printf("Error: %s.\n", err)

			if err.Error() == "input ended" {
				break
			}
		} else {
			err = validateBooking(customer, remainingTickets)

			if err != nil {
				fmt.Printf("Error: %s.\n", err)
			} else {
				// Save the booking and update the available tickets.
				bookings = append(bookings, customer)
				remainingTickets -= customer.Tickets

				fmt.Printf("\nThank you, %s %s, for booking with us!\n",
					customer.FirstName, customer.LastName)

				fmt.Printf("Confirmation email address: %s\n", customer.Email)
				fmt.Printf("Tickets booked: %d\n", customer.Tickets)
				fmt.Printf("Remaining tickets: %d\n", remainingTickets)

				displayBookings(bookings)
			}
		}

		// Stop accepting bookings if all tickets are sold.
		if remainingTickets == 0 {
			fmt.Println("\nAll tickets have been sold!")
			break
		}

		// Ask if another booking should be made.
		answer, ok := readInput(scanner, "\nBook another reservation? (y/n): ")

		for ok && !strings.EqualFold(answer, "y") &&
			!strings.EqualFold(answer, "n") {
			answer, ok = readInput(scanner, "Please enter y or n: ")
		}

		if !ok || strings.EqualFold(answer, "n") {
			break
		}
	}

	displaySummary(bookings, remainingTickets)
}
