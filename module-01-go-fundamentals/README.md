# Module 01 — Go Fundamentals

## What you will learn
- Go syntax: variables, types, constants, functions
- Structs and methods (Go's alternative to classes)
- Interfaces — how Go achieves polymorphism and dependency injection
- Error handling — Go returns errors as values, no exceptions
- Packages and modules (`go mod init`, `go mod tidy`)
- Basic project structure using the `internal/` convention

## Mini-project
A CLI task manager that stores tasks in a JSON file.
Commands: `add`, `list`, `done`, `delete`.

---

## Theory

### 1. Variables and Types
```go
// Three ways to declare variables
var name string = "Sandeep"   // explicit type
var age = 30                   // type inferred
city := "Bangalore"            // shorthand (inside functions only)

// Constants
const maxTasks = 100
```

### 2. Structs — Go's version of a class
```go
type Task struct {
    ID    int
    Title string
    Done  bool
}

// Create an instance
t := Task{ID: 1, Title: "Buy milk", Done: false}
fmt.Println(t.Title) // Buy milk
```

### 3. Methods — functions attached to a struct
```go
// (t Task) means this method belongs to the Task type
func (t Task) String() string {
    status := "pending"
    if t.Done {
        status = "done"
    }
    return fmt.Sprintf("[%s] %s", status, t.Title)
}
```

### 4. Interfaces — define behaviour, not data
```go
// Any type that has Load() and Save() methods satisfies Repository
type Repository interface {
    Load() ([]Task, error)
    Save(tasks []Task) error
}

// JSONStore satisfies Repository (no explicit "implements" keyword needed)
type JSONStore struct { filePath string }
func (s *JSONStore) Load() ([]Task, error) { ... }
func (s *JSONStore) Save(tasks []Task) error { ... }
```

### 5. Error handling — errors are values
```go
// Functions return (result, error) — caller must handle it
func divide(a, b float64) (float64, error) {
    if b == 0 {
        return 0, fmt.Errorf("cannot divide by zero")
    }
    return a / b, nil
}

result, err := divide(10, 0)
if err != nil {
    fmt.Println("Error:", err)
    return
}
fmt.Println(result)
```

### 6. Slices — Go's dynamic array
```go
tasks := []Task{}                    // empty slice
tasks = append(tasks, Task{ID: 1})   // add element

// Filter a slice (remove element by ID)
filtered := make([]Task, 0, len(tasks))
for _, t := range tasks {
    if t.ID != idToRemove {
        filtered = append(filtered, t)
    }
}
```

### 7. Packages and modules
```bash
go mod init github.com/yourname/project   # creates go.mod
go mod tidy                               # install/clean dependencies
go run main.go                            # run without building
go build -o task-manager .               # build a binary
go test ./...                             # run all tests
```

---

## Project Structure
```
module-01-go-fundamentals/
├── README.md                    ← you are here
└── task-manager/
    ├── main.go                  ← entry point, CLI arg parsing
    ├── go.mod                   ← module definition
    ├── README.md                ← purpose + how to run
    └── internal/
        ├── task/
        │   ├── task.go          ← Task struct, Service, Repository interface
        │   └── task_test.go     ← unit tests
        └── storage/
            └── json_store.go    ← JSONStore: reads/writes tasks.json
```

> **Why `internal/`?** Packages inside `internal/` can only be imported by
> code in the parent directory. It's Go's way of marking code as private to the module.
