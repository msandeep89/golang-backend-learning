# Task Manager CLI — Module 01 Mini Project

## Purpose
This is the hands-on mini-project for **Module 01: Go Fundamentals**.

It demonstrates the core Go concepts you need before building APIs:
structs, interfaces, error handling, slices, and package organisation.
The task manager is intentionally simple so the focus stays on the language,
not the business logic.

---

## What is Implemented

### Commands
| Command | Description | Example |
|---------|-------------|---------|
| `add <title>` | Add a new task | `task-manager add "Buy groceries"` |
| `list` | List all tasks with status | `task-manager list` |
| `done <id>` | Mark a task as completed | `task-manager done 1` |
| `delete <id>` | Remove a task permanently | `task-manager delete 2` |

### Key Go Concepts Used
| Concept | Where |
|---------|-------|
| Struct with JSON tags | `task.Task` in `internal/task/task.go` |
| Interface | `task.Repository` — decouples storage from logic |
| Error as return value | Every function returns `(result, error)` |
| Slice operations | `append`, `range`, filtering in `Service` |
| `encoding/json` | `json.Marshal` / `json.Unmarshal` in `JSONStore` |
| `os` package | `os.ReadFile`, `os.WriteFile`, `os.Args` |
| Table-driven tests | `task_test.go` — Go's idiomatic test pattern |

### Architecture
```
main.go  →  task.Service  →  task.Repository (interface)
                                    ↑
                             storage.JSONStore (concrete)
```
`Service` only knows about the `Repository` interface — it never imports `storage`.
This means you could swap JSON storage for a database later without changing any business logic.

### Storage
Tasks are saved to `tasks.json` in the current directory. Example:
```json
[
  {
    "id": 1,
    "title": "Buy groceries",
    "done": false,
    "created_at": "2026-07-01T09:30:00Z"
  }
]
```

---

## How to Run

**Build and run**
```bash
cd module-01-go-fundamentals/task-manager

# Run directly
go run main.go add "Learn Go interfaces"
go run main.go list
go run main.go done 1
go run main.go delete 1

# Or build a binary first
go build -o task-manager .
./task-manager add "Buy groceries"
./task-manager list
```

**Run the tests**
```bash
go test ./...
```

**Run tests with coverage**
```bash
go test ./... -cover
```

---

## Sample Output

```
$ go run main.go add "Learn Go"
✅ Added task #1: Learn Go

$ go run main.go add "Build REST API"
✅ Added task #2: Build REST API

$ go run main.go list
ID    STATUS     TITLE
------------------------------
1     ⬜ pending  Learn Go
2     ⬜ pending  Build REST API

$ go run main.go done 1
✅ Task #1 marked as done

$ go run main.go list
ID    STATUS     TITLE
------------------------------
1     ✅ done    Learn Go
2     ⬜ pending  Build REST API

$ go run main.go delete 2
🗑️  Task #2 deleted
```
