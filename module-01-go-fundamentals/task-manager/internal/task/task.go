package task

import (
	"fmt"
	"time"
)

// Task represents a single to-do item.
// Go structs are like classes without inheritance.
type Task struct {
	ID        int       `json:"id"`
	Title     string    `json:"title"`
	Done      bool      `json:"done"`
	CreatedAt time.Time `json:"created_at"`
}

// Repository is an interface — any type that implements these methods
// can be used as a store. This is how Go achieves dependency injection.
type Repository interface {
	Load() ([]Task, error)
	Save(tasks []Task) error
}

// Service holds the business logic for managing tasks.
// It depends on Repository (interface), not a concrete type.
type Service struct {
	repo Repository
}

// NewService creates a Service with the given repository.
func NewService(repo Repository) *Service {
	return &Service{repo: repo}
}

// Add creates a new task with the given title.
func (s *Service) Add(title string) (Task, error) {
	if title == "" {
		return Task{}, fmt.Errorf("title cannot be empty")
	}

	tasks, err := s.repo.Load()
	if err != nil {
		return Task{}, err
	}

	newID := nextID(tasks)
	t := Task{
		ID:        newID,
		Title:     title,
		Done:      false,
		CreatedAt: time.Now(),
	}
	tasks = append(tasks, t)

	if err := s.repo.Save(tasks); err != nil {
		return Task{}, err
	}
	return t, nil
}

// List returns all tasks.
func (s *Service) List() ([]Task, error) {
	return s.repo.Load()
}

// Complete marks the task with the given ID as done.
func (s *Service) Complete(id int) error {
	tasks, err := s.repo.Load()
	if err != nil {
		return err
	}

	for i, t := range tasks {
		if t.ID == id {
			tasks[i].Done = true
			return s.repo.Save(tasks)
		}
	}
	return fmt.Errorf("task #%d not found", id)
}

// Delete removes the task with the given ID.
func (s *Service) Delete(id int) error {
	tasks, err := s.repo.Load()
	if err != nil {
		return err
	}

	filtered := make([]Task, 0, len(tasks))
	found := false
	for _, t := range tasks {
		if t.ID == id {
			found = true
			continue
		}
		filtered = append(filtered, t)
	}

	if !found {
		return fmt.Errorf("task #%d not found", id)
	}
	return s.repo.Save(filtered)
}

// nextID returns max existing ID + 1.
func nextID(tasks []Task) int {
	max := 0
	for _, t := range tasks {
		if t.ID > max {
			max = t.ID
		}
	}
	return max + 1
}
