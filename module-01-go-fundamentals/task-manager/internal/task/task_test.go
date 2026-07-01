package task_test

import (
	"fmt"
	"testing"

	"github.com/msandeep89/golang-backend-learning/module-01/task-manager/internal/task"
)

// mockRepo is an in-memory repository used for testing.
// It satisfies the task.Repository interface without touching the filesystem.
type mockRepo struct {
	tasks []task.Task
	err   error
}

func (m *mockRepo) Load() ([]task.Task, error) {
	return m.tasks, m.err
}

func (m *mockRepo) Save(tasks []task.Task) error {
	if m.err != nil {
		return m.err
	}
	m.tasks = tasks
	return nil
}

func newService(tasks []task.Task) *task.Service {
	return task.NewService(&mockRepo{tasks: tasks})
}

// --- Add ---

func TestAdd(t *testing.T) {
	tests := []struct {
		name      string
		title     string
		wantErr   bool
		wantID    int
		wantTitle string
	}{
		{"valid title", "Buy groceries", false, 1, "Buy groceries"},
		{"empty title", "", true, 0, ""},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			svc := newService(nil)
			got, err := svc.Add(tc.title)
			if (err != nil) != tc.wantErr {
				t.Fatalf("Add() error = %v, wantErr %v", err, tc.wantErr)
			}
			if !tc.wantErr {
				if got.ID != tc.wantID {
					t.Errorf("got ID %d, want %d", got.ID, tc.wantID)
				}
				if got.Title != tc.wantTitle {
					t.Errorf("got title %q, want %q", got.Title, tc.wantTitle)
				}
				if got.Done {
					t.Error("new task should not be done")
				}
			}
		})
	}
}

func TestAdd_IDAutoIncrements(t *testing.T) {
	svc := newService(nil)
	for i := 1; i <= 3; i++ {
		got, err := svc.Add(fmt.Sprintf("Task %d", i))
		if err != nil {
			t.Fatalf("Add() unexpected error: %v", err)
		}
		if got.ID != i {
			t.Errorf("expected ID %d, got %d", i, got.ID)
		}
	}
}

// --- List ---

func TestList_Empty(t *testing.T) {
	svc := newService(nil)
	tasks, err := svc.List()
	if err != nil {
		t.Fatalf("List() unexpected error: %v", err)
	}
	if len(tasks) != 0 {
		t.Errorf("expected 0 tasks, got %d", len(tasks))
	}
}

func TestList_ReturnsTasks(t *testing.T) {
	existing := []task.Task{
		{ID: 1, Title: "Task A"},
		{ID: 2, Title: "Task B"},
	}
	svc := newService(existing)
	tasks, err := svc.List()
	if err != nil {
		t.Fatalf("List() unexpected error: %v", err)
	}
	if len(tasks) != 2 {
		t.Errorf("expected 2 tasks, got %d", len(tasks))
	}
}

// --- Complete ---

func TestComplete(t *testing.T) {
	existing := []task.Task{
		{ID: 1, Title: "Task A", Done: false},
	}
	svc := newService(existing)

	if err := svc.Complete(1); err != nil {
		t.Fatalf("Complete() unexpected error: %v", err)
	}

	tasks, _ := svc.List()
	if !tasks[0].Done {
		t.Error("expected task to be marked done")
	}
}

func TestComplete_NotFound(t *testing.T) {
	svc := newService(nil)
	err := svc.Complete(99)
	if err == nil {
		t.Error("expected error for non-existent task, got nil")
	}
}

// --- Delete ---

func TestDelete(t *testing.T) {
	existing := []task.Task{
		{ID: 1, Title: "Task A"},
		{ID: 2, Title: "Task B"},
	}
	svc := newService(existing)

	if err := svc.Delete(1); err != nil {
		t.Fatalf("Delete() unexpected error: %v", err)
	}

	tasks, _ := svc.List()
	if len(tasks) != 1 {
		t.Errorf("expected 1 task after delete, got %d", len(tasks))
	}
	if tasks[0].ID != 2 {
		t.Errorf("expected remaining task ID=2, got %d", tasks[0].ID)
	}
}

func TestDelete_NotFound(t *testing.T) {
	svc := newService(nil)
	err := svc.Delete(99)
	if err == nil {
		t.Error("expected error for non-existent task, got nil")
	}
}
