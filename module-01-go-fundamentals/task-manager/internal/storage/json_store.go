package storage

import (
	"encoding/json"
	"os"

	"github.com/msandeep89/golang-backend-learning/module-01/task-manager/internal/task"
)

// JSONStore persists tasks to a JSON file on disk.
type JSONStore struct {
	filePath string
}

// NewJSONStore creates a new JSONStore backed by the given file.
func NewJSONStore(filePath string) *JSONStore {
	return &JSONStore{filePath: filePath}
}

// Load reads all tasks from the JSON file.
// Returns an empty slice if the file doesn't exist yet.
func (s *JSONStore) Load() ([]task.Task, error) {
	data, err := os.ReadFile(s.filePath)
	if os.IsNotExist(err) {
		return []task.Task{}, nil
	}
	if err != nil {
		return nil, err
	}

	var tasks []task.Task
	if err := json.Unmarshal(data, &tasks); err != nil {
		return nil, err
	}
	return tasks, nil
}

// Save writes all tasks to the JSON file, overwriting any existing content.
func (s *JSONStore) Save(tasks []task.Task) error {
	data, err := json.MarshalIndent(tasks, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(s.filePath, data, 0644)
}
