package main

import (
	"fmt"
	"os"

	"github.com/msandeep89/golang-backend-learning/module-01/task-manager/internal/storage"
	"github.com/msandeep89/golang-backend-learning/module-01/task-manager/internal/task"
)

const dataFile = "tasks.json"

func main() {
	if len(os.Args) < 2 {
		printUsage()
		os.Exit(1)
	}

	store := storage.NewJSONStore(dataFile)
	svc := task.NewService(store)

	command := os.Args[1]

	switch command {
	case "add":
		if len(os.Args) < 3 {
			fmt.Println("Usage: task-manager add <title>")
			os.Exit(1)
		}
		title := os.Args[2]
		t, err := svc.Add(title)
		if err != nil {
			fmt.Fprintf(os.Stderr, "Error: %v\n", err)
			os.Exit(1)
		}
		fmt.Printf("✅ Added task #%d: %s\n", t.ID, t.Title)

	case "list":
		tasks, err := svc.List()
		if err != nil {
			fmt.Fprintf(os.Stderr, "Error: %v\n", err)
			os.Exit(1)
		}
		if len(tasks) == 0 {
			fmt.Println("No tasks yet. Add one with: task-manager add <title>")
			return
		}
		fmt.Printf("%-5s %-10s %s\n", "ID", "STATUS", "TITLE")
		fmt.Println("------------------------------")
		for _, t := range tasks {
			status := "⬜ pending"
			if t.Done {
				status = "✅ done   "
			}
			fmt.Printf("%-5d %s %s\n", t.ID, status, t.Title)
		}

	case "done":
		if len(os.Args) < 3 {
			fmt.Println("Usage: task-manager done <id>")
			os.Exit(1)
		}
		id, err := parseID(os.Args[2])
		if err != nil {
			fmt.Fprintf(os.Stderr, "Error: %v\n", err)
			os.Exit(1)
		}
		if err := svc.Complete(id); err != nil {
			fmt.Fprintf(os.Stderr, "Error: %v\n", err)
			os.Exit(1)
		}
		fmt.Printf("✅ Task #%d marked as done\n", id)

	case "delete":
		if len(os.Args) < 3 {
			fmt.Println("Usage: task-manager delete <id>")
			os.Exit(1)
		}
		id, err := parseID(os.Args[2])
		if err != nil {
			fmt.Fprintf(os.Stderr, "Error: %v\n", err)
			os.Exit(1)
		}
		if err := svc.Delete(id); err != nil {
			fmt.Fprintf(os.Stderr, "Error: %v\n", err)
			os.Exit(1)
		}
		fmt.Printf("🗑️  Task #%d deleted\n", id)

	default:
		fmt.Printf("Unknown command: %s\n", command)
		printUsage()
		os.Exit(1)
	}
}

func parseID(s string) (int, error) {
	var id int
	_, err := fmt.Sscanf(s, "%d", &id)
	if err != nil {
		return 0, fmt.Errorf("invalid ID %q: must be a number", s)
	}
	return id, nil
}

func printUsage() {
	fmt.Println(`CLI Task Manager — Module 01 Mini Project

Usage:
  task-manager add <title>     Add a new task
  task-manager list            List all tasks
  task-manager done <id>       Mark a task as done
  task-manager delete <id>     Delete a task`)
}
