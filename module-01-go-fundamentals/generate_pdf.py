"""
Generates Module 01 - Go Fundamentals learning guide PDF.
Run: python3 generate_pdf.py
Output: Go_Fundamentals_Module01.pdf
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER

OUTPUT = "Go_Fundamentals_Module01.pdf"
PAGE_W, PAGE_H = A4

# ── Colours ──────────────────────────────────────────────────────────────────
CYAN       = colors.HexColor("#00ADB5")
DARK       = colors.HexColor("#1a1a2e")
LIGHT_GRAY = colors.HexColor("#f4f4f4")
MID_GRAY   = colors.HexColor("#cccccc")
CODE_BG    = colors.HexColor("#1e1e2e")
CODE_FG    = colors.HexColor("#cdd6f4")
GREEN      = colors.HexColor("#a6e3a1")
YELLOW     = colors.HexColor("#f9e2af")
PINK       = colors.HexColor("#f38ba8")
BLUE       = colors.HexColor("#89b4fa")
ORANGE     = colors.HexColor("#fab387")

# ── Styles ────────────────────────────────────────────────────────────────────
base = getSampleStyleSheet()

def S(name, **kw):
    return ParagraphStyle(name, **kw)

TITLE = S("Title2",
    fontName="Helvetica-Bold", fontSize=28, textColor=colors.white,
    alignment=TA_CENTER, spaceAfter=6)

SUBTITLE = S("Subtitle2",
    fontName="Helvetica", fontSize=13, textColor=CYAN,
    alignment=TA_CENTER, spaceAfter=4)

H1 = S("H1",
    fontName="Helvetica-Bold", fontSize=18, textColor=CYAN,
    spaceBefore=18, spaceAfter=6, borderPad=0)

H2 = S("H2",
    fontName="Helvetica-Bold", fontSize=13, textColor=DARK,
    spaceBefore=12, spaceAfter=4)

H3 = S("H3",
    fontName="Helvetica-Bold", fontSize=11, textColor=colors.HexColor("#444"),
    spaceBefore=8, spaceAfter=3)

BODY = S("Body2",
    fontName="Helvetica", fontSize=10, textColor=colors.HexColor("#222"),
    leading=15, spaceAfter=6)

CODE = S("Code",
    fontName="Courier", fontSize=9, textColor=CODE_FG,
    backColor=CODE_BG, leading=13,
    leftIndent=10, rightIndent=10, spaceBefore=6, spaceAfter=6,
    borderPad=8)

NOTE = S("Note",
    fontName="Helvetica-Oblique", fontSize=9, textColor=colors.HexColor("#555"),
    backColor=colors.HexColor("#fffde7"), leftIndent=12, rightIndent=12,
    spaceBefore=4, spaceAfter=8, borderPad=6)

BULLET = S("Bullet2",
    fontName="Helvetica", fontSize=10, textColor=colors.HexColor("#222"),
    leading=15, leftIndent=16, spaceAfter=3, bulletIndent=6)

TABLE_HEADER = S("TH",
    fontName="Helvetica-Bold", fontSize=9, textColor=colors.white, alignment=TA_CENTER)

TABLE_CELL = S("TC",
    fontName="Helvetica", fontSize=9, textColor=DARK, leading=13)

TABLE_CODE = S("TCode",
    fontName="Courier", fontSize=8, textColor=DARK, leading=12)


# ── Helpers ───────────────────────────────────────────────────────────────────

def h1(text):
    return [HRFlowable(width="100%", thickness=2, color=CYAN, spaceAfter=4),
            Paragraph(text, H1)]

def h2(text): return Paragraph(text, H2)
def h3(text): return Paragraph(text, H3)
def body(text): return Paragraph(text, BODY)
def note(text): return Paragraph(f"<b>Note:</b> {text}", NOTE)
def space(n=8): return Spacer(1, n)

def code(text):
    # Escape XML special chars, preserve indentation via non-breaking spaces
    escaped = (text
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("  ", "&nbsp;&nbsp;"))
    lines = escaped.split("\n")
    joined = "<br/>".join(lines)
    return Paragraph(joined, CODE)

def bullet(text):
    return Paragraph(f"&bull;&nbsp;&nbsp;{text}", BULLET)

def info_table(rows, col_widths=None):
    """Two-column key/value style table."""
    data = [[Paragraph(k, S("k", fontName="Helvetica-Bold", fontSize=9, textColor=DARK)),
             Paragraph(v, TABLE_CODE)] for k, v in rows]
    t = Table(data, colWidths=col_widths or [5*cm, 11*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), LIGHT_GRAY),
        ("GRID", (0, 0), (-1, -1), 0.5, MID_GRAY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, LIGHT_GRAY]),
        ("PADDING", (0, 0), (-1, -1), 6),
    ]))
    return t

def concept_table(headers, rows, col_widths=None):
    """General table with header row."""
    header_row = [Paragraph(h, TABLE_HEADER) for h in headers]
    def safe(c):
        text = str(c).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        return Paragraph(text, TABLE_CODE)
    body_rows = [[safe(c) for c in row] for row in rows]
    data = [header_row] + body_rows
    t = Table(data, colWidths=col_widths)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DARK),
        ("GRID", (0, 0), (-1, -1), 0.5, MID_GRAY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT_GRAY]),
        ("PADDING", (0, 0), (-1, -1), 6),
    ]))
    return t

# ── Cover page ────────────────────────────────────────────────────────────────

def cover():
    cover_bg = Table(
        [[Paragraph("Go Fundamentals", TITLE)],
         [Paragraph("Module 01 — Backend API Learning Series", SUBTITLE)],
         [space(8)],
         [Paragraph("A self-contained guide to Go syntax, structs, interfaces,<br/>"
                    "error handling, and the CLI Task Manager mini-project.", SUBTITLE)],
         [space(20)],
         [Paragraph("By Sandeep &nbsp;|&nbsp; 2026", S("author",
             fontName="Helvetica", fontSize=11, textColor=colors.white,
             alignment=TA_CENTER))],
        ],
        colWidths=[PAGE_W - 4*cm]
    )
    cover_bg.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), DARK),
        ("BOX", (0, 0), (-1, -1), 3, CYAN),
        ("PADDING", (0, 0), (-1, -1), 30),
        ("TOPPADDING", (0, 0), (-1, 0), 60),
    ]))
    return [space(60), cover_bg, PageBreak()]


# ── TOC ───────────────────────────────────────────────────────────────────────

def toc():
    items = [
        ("1", "What is Go?", "3"),
        ("2", "Setting Up — go mod", "3"),
        ("3", "Variables & Types", "4"),
        ("4", "Functions & Multiple Return Values", "5"),
        ("5", "Structs & Methods", "6"),
        ("6", "Interfaces", "7"),
        ("7", "Error Handling", "8"),
        ("8", "Slices & Maps", "9"),
        ("9", "Goroutines & Channels (Intro)", "10"),
        ("10", "Mini-Project: CLI Task Manager", "11"),
        ("11", "Code Walkthrough", "12"),
        ("12", "Running the Project", "15"),
        ("13", "Quick Reference Cheat Sheet", "16"),
    ]
    rows = [[Paragraph(f"{n}. {title}", TABLE_CODE),
             Paragraph(pg, S("pg", fontName="Helvetica", fontSize=9,
                             alignment=TA_CENTER))]
            for n, title, pg in items]
    t = Table(rows, colWidths=[13*cm, 2*cm])
    t.setStyle(TableStyle([
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, LIGHT_GRAY]),
        ("GRID", (0, 0), (-1, -1), 0.3, MID_GRAY),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, -1), (-1, -1), 1, CYAN),
    ]))
    return [*h1("Table of Contents"), space(6), t, PageBreak()]


# ── Sections ──────────────────────────────────────────────────────────────────

def section_what_is_go():
    return [
        *h1("1. What is Go?"),
        body("Go (also called Golang) is an open-source programming language created at Google in 2009. "
             "It is designed for building fast, reliable, and scalable backend services."),
        space(6),
        concept_table(
            ["Feature", "What it means for you"],
            [
                ["Statically typed", "Types are checked at compile time — fewer runtime bugs."],
                ["Compiled", "Go compiles to a single binary. No JVM, no runtime to install."],
                ["Garbage collected", "Memory is managed for you — no malloc/free like C."],
                ["Built-in concurrency", "Goroutines make concurrent code simple and cheap."],
                ["Fast compilation", "Large projects compile in seconds, not minutes."],
                ["Opinionated formatting", "gofmt formats all Go code the same way — no style debates."],
            ],
            col_widths=[5*cm, 10*cm]
        ),
        space(8),
        note("If you know Java or Kotlin, Go will feel familiar but simpler. "
             "There are no classes, no inheritance, and no exceptions."),
    ]


def section_go_mod():
    return [
        *h1("2. Setting Up — go mod"),
        body("Every Go project starts with a module. A module is a collection of packages "
             "with a name (module path) and a version file called <b>go.mod</b>."),
        space(4),
        h2("Create a new module"),
        code("""\
# Create your project folder
mkdir my-project && cd my-project

# Initialise the Go module (use your GitHub path as convention)
go mod init github.com/yourname/my-project

# This creates go.mod:
# module github.com/yourname/my-project
# go 1.22"""),
        space(4),
        h2("Essential go commands"),
        concept_table(
            ["Command", "Purpose"],
            [
                ["go mod init <name>", "Create a new module (run once per project)"],
                ["go mod tidy", "Install missing packages, remove unused ones"],
                ["go run main.go", "Compile and run without saving a binary"],
                ["go build -o app .", "Build a binary named 'app'"],
                ["go test ./...", "Run all tests in all packages"],
                ["go fmt ./...", "Format all Go files (run before every commit)"],
                ["go vet ./...", "Check for common mistakes"],
            ],
            col_widths=[5.5*cm, 9.5*cm]
        ),
    ]


def section_variables():
    return [
        *h1("3. Variables & Types"),
        body("Go is statically typed — every variable has a type that is set at compile time. "
             "Unlike Python or JavaScript, you cannot assign a string to an int variable."),
        space(4),
        h2("Declaring variables"),
        code("""\
package main

import "fmt"

func main() {
    // Method 1: explicit type
    var name string = "Sandeep"
    var age  int    = 30

    // Method 2: type inferred from value
    var city = "Bangalore"

    // Method 3: shorthand (only inside functions)
    country := "India"

    fmt.Println(name, age, city, country)
    // Output: Sandeep 30 Bangalore India
}"""),
        space(4),
        h2("Basic types"),
        concept_table(
            ["Type", "Size", "Example", "Zero value"],
            [
                ["int", "64-bit on 64-bit OS", "42, -7", "0"],
                ["float64", "64-bit", "3.14, -0.5", "0.0"],
                ["string", "UTF-8 bytes", '"hello"', '""'],
                ["bool", "1 byte", "true, false", "false"],
                ["byte", "alias for uint8", "0x41 ('A')", "0"],
            ],
            col_widths=[3*cm, 3.5*cm, 4*cm, 4.5*cm]
        ),
        space(4),
        h2("Constants"),
        code("""\
const MaxTasks = 100          // untyped constant
const Pi float64 = 3.14159   // typed constant

// iota — auto-incrementing integer constant
type Status int
const (
    Pending  Status = iota  // 0
    Done                    // 1
    Deleted                 // 2
)"""),
        note("The zero value is what Go sets when you declare a variable without assigning. "
             "int → 0, string → \"\", bool → false, pointer → nil."),
    ]


def section_functions():
    return [
        *h1("4. Functions & Multiple Return Values"),
        body("Go functions are first-class — you can pass them as arguments and return them. "
             "A key Go feature: functions can return multiple values, which is how error handling works."),
        space(4),
        h2("Basic function"),
        code("""\
func add(a int, b int) int {
    return a + b
}

// Shorthand when params have the same type
func multiply(a, b int) int {
    return a * b
}"""),
        space(4),
        h2("Multiple return values"),
        code("""\
// Returns (result, error) — the standard Go pattern
func divide(a, b float64) (float64, error) {
    if b == 0 {
        return 0, fmt.Errorf("cannot divide by zero")
    }
    return a / b, nil  // nil means "no error"
}

func main() {
    result, err := divide(10, 2)
    if err != nil {
        fmt.Println("Error:", err)
        return
    }
    fmt.Println(result) // 5
}"""),
        space(4),
        h2("Variadic functions"),
        code("""\
// Accept any number of int arguments
func sum(nums ...int) int {
    total := 0
    for _, n := range nums {
        total += n
    }
    return total
}

fmt.Println(sum(1, 2, 3, 4)) // 10"""),
        note("The underscore _ is used to discard values you don't need. "
             "Go gives a compile error if you declare a variable and never use it."),
    ]


def section_structs():
    return [
        *h1("5. Structs & Methods"),
        body("Go does not have classes. Instead it uses <b>structs</b> (data) and <b>methods</b> "
             "(functions attached to a struct). This achieves the same goal with less complexity."),
        space(4),
        h2("Defining a struct"),
        code("""\
// Task is the struct used in our CLI Task Manager
type Task struct {
    ID        int       `json:"id"`
    Title     string    `json:"title"`
    Done      bool      `json:"done"`
    CreatedAt time.Time `json:"created_at"`
}

// Create instances
t1 := Task{ID: 1, Title: "Learn Go", Done: false}
t2 := Task{Title: "Build API"}  // unset fields get zero values"""),
        space(4),
        h2("Struct tags"),
        body("The backtick annotations (e.g. <font name='Courier'>`json:\"id\"`</font>) are "
             "<b>struct tags</b>. They tell the <font name='Courier'>encoding/json</font> package "
             "what key name to use when serialising to/from JSON."),
        code("""\
t := Task{ID: 1, Title: "Buy milk", Done: false}

// Marshal to JSON
data, _ := json.Marshal(t)
fmt.Println(string(data))
// {"id":1,"title":"Buy milk","done":false,"created_at":"..."}"""),
        space(4),
        h2("Methods"),
        code("""\
// (t Task) is the receiver — like 'self' in Python or 'this' in Kotlin
func (t Task) IsComplete() bool {
    return t.Done
}

// Pointer receiver — use when you need to MODIFY the struct
func (t *Task) Complete() {
    t.Done = true
}

t := Task{Title: "Read docs"}
fmt.Println(t.IsComplete()) // false
t.Complete()
fmt.Println(t.IsComplete()) // true"""),
        note("Use a pointer receiver (*Task) when the method needs to modify the struct. "
             "Use a value receiver (Task) when it only reads data."),
    ]


def section_interfaces():
    return [
        *h1("6. Interfaces"),
        body("An interface defines a set of method signatures. Any type that implements "
             "those methods automatically satisfies the interface — no explicit 'implements' "
             "keyword needed. This is called <b>implicit interface satisfaction</b>."),
        space(4),
        h2("Defining and implementing an interface"),
        code("""\
// Repository defines what a storage layer must be able to do
type Repository interface {
    Load() ([]Task, error)
    Save(tasks []Task) error
}

// JSONStore satisfies Repository because it has both methods
type JSONStore struct {
    filePath string
}

func (s *JSONStore) Load() ([]Task, error) {
    // read from file...
}

func (s *JSONStore) Save(tasks []Task) error {
    // write to file...
}"""),
        space(4),
        h2("Why interfaces matter"),
        body("In our Task Manager, <b>Service</b> depends on the <b>Repository interface</b>, "
             "not on JSONStore directly. This means:"),
        bullet("In production: pass JSONStore (reads/writes a real file)"),
        bullet("In tests: pass a mockRepo (uses in-memory slice, no file I/O)"),
        bullet("In the future: swap JSONStore for a database without touching Service"),
        space(4),
        code("""\
// Service only knows about the interface
type Service struct {
    repo Repository  // could be JSONStore, mockRepo, PostgresRepo...
}

func NewService(repo Repository) *Service {
    return &Service{repo: repo}
}

// Usage in main.go
store := storage.NewJSONStore("tasks.json")
svc := task.NewService(store)  // pass JSONStore

// Usage in tests
mock := &mockRepo{}
svc := task.NewService(mock)   // pass mock"""),
        note("This pattern is called Dependency Injection. It is the foundation of "
             "testable, modular Go code."),
    ]


def section_errors():
    return [
        *h1("7. Error Handling"),
        body("Go has no exceptions. Functions signal failure by returning an error as the last "
             "return value. The caller <b>must</b> check it. This makes error handling explicit "
             "and impossible to accidentally ignore (unlike try/catch which can be skipped)."),
        space(4),
        h2("The error interface"),
        code("""\
// error is a built-in interface with one method
type error interface {
    Error() string
}

// Create errors two ways:
import "errors"
import "fmt"

err1 := errors.New("something went wrong")
err2 := fmt.Errorf("task #%d not found", id)  // with formatting"""),
        space(4),
        h2("Returning and checking errors"),
        code("""\
func (s *Service) Complete(id int) error {
    tasks, err := s.repo.Load()
    if err != nil {
        return err  // wrap and return — let caller decide what to do
    }

    for i, t := range tasks {
        if t.ID == id {
            tasks[i].Done = true
            return s.repo.Save(tasks)  // return Save's error directly
        }
    }
    return fmt.Errorf("task #%d not found", id)  // custom error
}

// Caller:
if err := svc.Complete(5); err != nil {
    fmt.Fprintln(os.Stderr, "Error:", err)
    os.Exit(1)
}"""),
        space(4),
        h2("Sentinel errors — check for a specific error type"),
        code("""\
var ErrNotFound = errors.New("not found")

func (s *Service) Delete(id int) error {
    // ...
    if !found {
        return ErrNotFound
    }
}

// Caller can check for the specific error
err := svc.Delete(99)
if errors.Is(err, ErrNotFound) {
    fmt.Println("That task does not exist")
}"""),
    ]


def section_slices():
    return [
        *h1("8. Slices & Maps"),
        h2("Slices — dynamic arrays"),
        code("""\
// Declare
tasks := []Task{}                    // empty slice
names := []string{"Alice", "Bob"}   // with values

// Append
tasks = append(tasks, Task{ID: 1, Title: "Buy milk"})

// Iterate
for i, t := range tasks {
    fmt.Printf("%d: %s\\n", i, t.Title)
}

// Filter — remove element by ID
filtered := make([]Task, 0, len(tasks))
for _, t := range tasks {
    if t.ID != idToRemove {
        filtered = append(filtered, t)
    }
}
tasks = filtered"""),
        space(4),
        h2("Maps — key/value store"),
        code("""\
// Declare
ages := map[string]int{}
ages["Sandeep"] = 30

// Check if key exists
age, ok := ages["Sandeep"]
if !ok {
    fmt.Println("key not found")
}

// Delete
delete(ages, "Sandeep")

// Iterate
for name, age := range ages {
    fmt.Printf("%s is %d\\n", name, age)
}"""),
        note("Maps in Go are not ordered. The iteration order is random on purpose. "
             "If you need a consistent order, sort the keys first."),
    ]


def section_goroutines():
    return [
        *h1("9. Goroutines & Channels (Intro)"),
        body("Go's killer feature is cheap concurrency. A <b>goroutine</b> is a lightweight "
             "thread managed by the Go runtime. You can run thousands of them simultaneously. "
             "This module only covers the basics — Module 05+ will use them in the API context."),
        space(4),
        h2("Starting a goroutine"),
        code("""\
func greet(name string) {
    fmt.Println("Hello,", name)
}

func main() {
    go greet("Sandeep")  // runs concurrently — add 'go' keyword
    go greet("Alice")

    time.Sleep(100 * time.Millisecond) // wait for goroutines to finish
}"""),
        space(4),
        h2("Channels — communicate between goroutines"),
        code("""\
func sum(nums []int, result chan int) {
    total := 0
    for _, n := range nums {
        total += n
    }
    result <- total  // send result into channel
}

func main() {
    nums := []int{1, 2, 3, 4, 5}
    ch := make(chan int)

    go sum(nums, ch)

    total := <-ch  // receive from channel (blocks until value arrives)
    fmt.Println(total) // 15
}"""),
        note("In the CLI Task Manager we don't use goroutines — they become important "
             "in Module 02 onwards when handling concurrent HTTP requests."),
    ]


def section_mini_project():
    return [
        *h1("10. Mini-Project: CLI Task Manager"),
        body("The CLI Task Manager brings together all the concepts from this module "
             "into a real, working program."),
        space(4),
        h2("What it does"),
        concept_table(
            ["Command", "Example", "What happens"],
            [
                ["add <title>", "task-manager add \"Buy groceries\"", "Creates task, saves to tasks.json"],
                ["list", "task-manager list", "Reads tasks.json, prints formatted table"],
                ["done <id>", "task-manager done 1", "Finds task by ID, sets Done=true, saves"],
                ["delete <id>", "task-manager delete 2", "Removes task from slice, saves"],
            ],
            col_widths=[3*cm, 6.5*cm, 6.5*cm]
        ),
        space(6),
        h2("Project structure"),
        code("""\
task-manager/
├── main.go                         ← entry point
├── go.mod                          ← module definition
└── internal/
    ├── task/
    │   ├── task.go                 ← Task struct, Service, Repository interface
    │   └── task_test.go            ← 9 unit tests
    └── storage/
        └── json_store.go           ← reads/writes tasks.json"""),
        space(4),
        body("The <b>internal/</b> directory marks packages as private to this module. "
             "External projects cannot import them — Go enforces this at compile time."),
        space(4),
        h2("Architecture"),
        code("""\
main.go
  └── parses os.Args
  └── creates storage.JSONStore
  └── creates task.Service(store)
  └── calls svc.Add() / svc.List() / svc.Complete() / svc.Delete()

task.Service
  └── business logic only
  └── depends on task.Repository (interface)

storage.JSONStore   implements task.Repository
  └── Load()  → os.ReadFile → json.Unmarshal → []Task
  └── Save()  → json.MarshalIndent → os.WriteFile"""),
    ]


def section_code_walkthrough():
    return [
        *h1("11. Code Walkthrough"),
        h2("task.go — The Task struct and Repository interface"),
        code("""\
package task

import (
    "fmt"
    "time"
)

// Task holds all data for a single to-do item.
// Struct tags (json:"...") control JSON serialisation keys.
type Task struct {
    ID        int       `json:"id"`
    Title     string    `json:"title"`
    Done      bool      `json:"done"`
    CreatedAt time.Time `json:"created_at"`
}

// Repository is the interface any storage backend must implement.
// Service only depends on this interface — not on any concrete type.
type Repository interface {
    Load() ([]Task, error)
    Save(tasks []Task) error
}

// Service holds the business logic.
type Service struct {
    repo Repository
}

func NewService(repo Repository) *Service {
    return &Service{repo: repo}
}"""),
        space(6),
        h2("Service.Add() — adding a new task"),
        code("""\
func (s *Service) Add(title string) (Task, error) {
    if title == "" {
        return Task{}, fmt.Errorf("title cannot be empty")
    }

    tasks, err := s.repo.Load()  // load existing tasks
    if err != nil {
        return Task{}, err
    }

    t := Task{
        ID:        nextID(tasks),  // max existing ID + 1
        Title:     title,
        Done:      false,
        CreatedAt: time.Now(),
    }
    tasks = append(tasks, t)  // add to slice

    if err := s.repo.Save(tasks); err != nil {  // persist
        return Task{}, err
    }
    return t, nil  // return created task and nil error (success)
}"""),
        space(6),
        h2("json_store.go — reading and writing the JSON file"),
        code("""\
package storage

import (
    "encoding/json"
    "os"
    "github.com/.../internal/task"
)

type JSONStore struct {
    filePath string
}

func NewJSONStore(filePath string) *JSONStore {
    return &JSONStore{filePath: filePath}
}

func (s *JSONStore) Load() ([]task.Task, error) {
    data, err := os.ReadFile(s.filePath)
    if os.IsNotExist(err) {
        return []task.Task{}, nil  // first run — no file yet, return empty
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

func (s *JSONStore) Save(tasks []task.Task) error {
    data, err := json.MarshalIndent(tasks, "", "  ")  // pretty print
    if err != nil {
        return err
    }
    return os.WriteFile(s.filePath, data, 0644)  // 0644 = rw-r--r--
}"""),
        space(6),
        h2("task_test.go — testing with a mock repository"),
        code("""\
// mockRepo satisfies task.Repository using an in-memory slice.
// No file system, no side effects — tests run fast and in isolation.
type mockRepo struct {
    tasks []task.Task
}

func (m *mockRepo) Load() ([]task.Task, error) { return m.tasks, nil }
func (m *mockRepo) Save(tasks []task.Task) error {
    m.tasks = tasks
    return nil
}

// Table-driven test — Go's idiomatic pattern
func TestAdd(t *testing.T) {
    tests := []struct {
        name    string
        title   string
        wantErr bool
    }{
        {"valid title", "Buy groceries", false},
        {"empty title", "",             true},
    }

    for _, tc := range tests {
        t.Run(tc.name, func(t *testing.T) {
            svc := task.NewService(&mockRepo{})
            _, err := svc.Add(tc.title)
            if (err != nil) != tc.wantErr {
                t.Errorf("got err=%v, wantErr=%v", err, tc.wantErr)
            }
        })
    }
}"""),
    ]


def section_running():
    return [
        *h1("12. Running the Project"),
        h2("Prerequisites"),
        bullet("Go 1.21+ installed — check with: <font name='Courier'>go version</font>"),
        bullet("Clone the repo: <font name='Courier'>git clone https://github.com/msandeep89/golang-backend-learning</font>"),
        space(6),
        h2("Run the CLI"),
        code("""\
cd module-01-go-fundamentals/task-manager

# Add tasks
go run main.go add "Learn Go interfaces"
go run main.go add "Build a REST API"
go run main.go add "Write unit tests"

# List tasks
go run main.go list

# Mark task 1 as done
go run main.go done 1

# Delete task 2
go run main.go delete 2

# List again to see changes
go run main.go list"""),
        space(4),
        h2("Expected output"),
        code("""\
$ go run main.go add "Learn Go interfaces"
Added task #1: Learn Go interfaces

$ go run main.go list
ID    STATUS     TITLE
------------------------------
1     pending    Learn Go interfaces
2     pending    Build a REST API

$ go run main.go done 1
Task #1 marked as done

$ go run main.go list
ID    STATUS     TITLE
------------------------------
1     done       Learn Go interfaces
2     pending    Build a REST API"""),
        space(4),
        h2("Run the tests"),
        code("""\
# Run all tests
go test ./...

# Run with verbose output
go test ./... -v

# Run with coverage report
go test ./... -cover
# Output: coverage: 87.5% of statements"""),
    ]


def section_cheatsheet():
    return [
        PageBreak(),
        *h1("13. Quick Reference Cheat Sheet"),
        space(4),
        h2("Variable declaration"),
        concept_table(
            ["Style", "Example", "When to use"],
            [
                ["var x T = v", "var name string = \"Go\"", "Package-level or when type must be explicit"],
                ["var x = v", "var count = 0", "Type is obvious from value"],
                [":= shorthand", "name := \"Go\"", "Inside functions (most common)"],
                ["const", "const Max = 100", "Values that never change"],
            ],
            col_widths=[4*cm, 5.5*cm, 5.5*cm]
        ),
        space(8),
        h2("Common patterns"),
        concept_table(
            ["Pattern", "Code"],
            [
                ["Error check", "if err != nil { return err }"],
                ["Blank identifier", "result, _ := someFunc()  // discard error (avoid in prod)"],
                ["Range over slice", "for i, v := range slice { ... }"],
                ["Range over map", "for k, v := range myMap { ... }"],
                ["Append to slice", "s = append(s, newItem)"],
                ["Filter slice", "for _, v := range s { if keep(v) { out = append(out, v) } }"],
                ["Zero value check", "if s == \"\" { ... }  // string; use == nil for pointers"],
                ["Pointer receiver", "func (s *Struct) Mutate() { s.field = val }"],
                ["Value receiver", "func (s Struct) Read() string { return s.field }"],
                ["Interface impl", "type MyType struct{}; func (m MyType) Method() {}"],
            ],
            col_widths=[4.5*cm, 10.5*cm]
        ),
        space(8),
        h2("Go CLI commands"),
        concept_table(
            ["Command", "Purpose"],
            [
                ["go mod init <path>", "Create a new module"],
                ["go mod tidy", "Sync go.mod with actual imports"],
                ["go run main.go", "Run without building"],
                ["go build -o bin .", "Build binary named 'bin'"],
                ["go test ./...", "Run all tests recursively"],
                ["go test -v ./...", "Verbose test output"],
                ["go test -cover ./...", "Show coverage %"],
                ["go fmt ./...", "Format all code"],
                ["go vet ./...", "Static analysis"],
                ["go doc <pkg>", "Show package documentation"],
            ],
            col_widths=[5*cm, 10*cm]
        ),
    ]


# ── Build ─────────────────────────────────────────────────────────────────────

def build():
    doc = SimpleDocTemplate(
        OUTPUT,
        pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2*cm, bottomMargin=2.5*cm,
        title="Go Fundamentals — Module 01",
        author="Sandeep",
        subject="Backend API Learning Series",
    )

    story = []
    story += cover()
    story += toc()
    story += section_what_is_go();   story.append(PageBreak())
    story += section_go_mod();       story.append(PageBreak())
    story += section_variables();    story.append(PageBreak())
    story += section_functions();    story.append(PageBreak())
    story += section_structs();      story.append(PageBreak())
    story += section_interfaces();   story.append(PageBreak())
    story += section_errors();       story.append(PageBreak())
    story += section_slices();       story.append(PageBreak())
    story += section_goroutines();   story.append(PageBreak())
    story += section_mini_project(); story.append(PageBreak())
    story += section_code_walkthrough(); story.append(PageBreak())
    story += section_running();
    story += section_cheatsheet()

    doc.build(story)
    print(f"PDF created: {OUTPUT}")


if __name__ == "__main__":
    build()
