# Backend API Development with Go — Learning Project

A hands-on learning project covering backend API development using Go.
Each module is self-contained with theory, working code, and a mini-project
that builds on the previous module — ending with a fully deployed REST API.

---

## Architecture & Design

Before diving into code, understand how everything connects:

- [High Level Design](docs/high-level-design.md) — how all modules build into one production-ready API
- [Low Level Design](docs/low-level-design.md) — detailed flow for each module

---

## Learning Plan

### Module 01 — Go Fundamentals
**Goal:** Get comfortable with Go syntax and core concepts.

Topics:
- Variables, types, constants
- Functions, multiple return values, named returns
- Structs, methods, interfaces
- Error handling (no exceptions — Go returns errors as values)
- Goroutines and channels (concurrency basics)
- Packages and modules (`go mod`)

Mini-project: A CLI task manager — create, list, complete, and delete tasks stored in a JSON file.

---

### Module 02 — REST API with `net/http`
**Goal:** Build a REST API using Go's standard library only (no framework).

Topics:
- HTTP server with `net/http`
- Routing with `http.ServeMux`
- Reading request body and query params
- Writing JSON responses
- HTTP status codes and error responses
- Middleware (logging, request ID)

Mini-project: A REST API for the task manager — `GET /tasks`, `POST /tasks`, `PUT /tasks/:id`, `DELETE /tasks/:id`.

---

### Module 03 — Gin Framework
**Goal:** Build production-ready APIs faster using the Gin framework.

Topics:
- Gin router and route groups
- Path params, query params, request binding
- Gin middleware (CORS, logging, recovery)
- Struct validation with `go-playground/validator`
- Structuring a Go project (handler / service / repository layers)

Mini-project: Rewrite the task manager API using Gin with proper project structure and input validation.

---

### Module 04 — Database with PostgreSQL + GORM
**Goal:** Persist data in a real database.

Topics:
- Connecting to PostgreSQL using GORM
- Defining models and auto-migration
- CRUD operations with GORM
- Database transactions
- Migrations with `golang-migrate`
- Using environment variables for DB config

Mini-project: Replace the JSON file storage with a PostgreSQL database. Run PostgreSQL locally via Docker.

---

### Module 05 — Authentication with JWT
**Goal:** Secure the API with token-based authentication.

Topics:
- User registration and login endpoints
- Password hashing with `bcrypt`
- Generating and validating JWT tokens
- Auth middleware — protect routes
- Refresh tokens
- Role-based access control (RBAC) basics

Mini-project: Add user auth to the task manager — users can only see and manage their own tasks.

---

### Module 06 — Testing in Go
**Goal:** Write reliable tests for every layer of the API.

Topics:
- Unit tests with the built-in `testing` package
- Table-driven tests (Go's idiomatic test pattern)
- Mocking dependencies with interfaces
- Integration tests with a real test database
- HTTP handler tests with `httptest`
- Test coverage reporting

Mini-project: Full test suite for the task manager API — unit, integration, and handler tests.

---

### Module 07 — Docker & Deployment
**Goal:** Containerise the API and deploy it to a live URL.

Topics:
- Writing a `Dockerfile` for a Go app
- Multi-stage builds (small production images)
- `docker-compose.yml` for local dev (API + PostgreSQL)
- Environment-specific config
- Deploy to Render (free tier)
- Health check endpoint

Mini-project: Dockerise the task manager API and deploy it to a live public URL.

---

## Progress Tracker

| Module | Topic | Status |
|--------|-------|--------|
| 01 | Go Fundamentals | 🔲 Not started |
| 02 | REST API with net/http | 🔲 Not started |
| 03 | Gin Framework | 🔲 Not started |
| 04 | Database with PostgreSQL + GORM | 🔲 Not started |
| 05 | Authentication with JWT | 🔲 Not started |
| 06 | Testing in Go | 🔲 Not started |
| 07 | Docker & Deployment | 🔲 Not started |

---

## How to use this repo

Each module lives in its own folder (`module-01-go-fundamentals/`, etc.)
with its own `README.md` explaining the theory and step-by-step instructions.

Work through them in order — each module builds on the previous one.
By the end you will have a fully tested, containerised, deployed REST API written in Go.
