# Learning Progress Tracker

Daily log of what has been implemented and what is remaining.
Update the status and log section each day you work on a module.

---

## Module Status

| Module | Topic | Status | Started | Completed |
|--------|-------|--------|---------|-----------|
| 01 | Go Fundamentals | 🔲 Not started | — | — |
| 02 | REST API with net/http | 🔲 Not started | — | — |
| 03 | Gin Framework | 🔲 Not started | — | — |
| 04 | Database with PostgreSQL + GORM | 🔲 Not started | — | — |
| 05 | Authentication with JWT | 🔲 Not started | — | — |
| 06 | Testing in Go | 🔲 Not started | — | — |
| 07 | Docker & Deployment | 🔲 Not started | — | — |

**Overall progress: 0 / 7 modules complete**

---

## What is Implemented

_Nothing yet — start with Module 01!_

---

## What is Remaining

### 🔲 Module 01 — Go Fundamentals
- [ ] Theory: variables, types, constants, functions
- [ ] Theory: structs, methods, interfaces
- [ ] Theory: error handling (errors as values)
- [ ] Theory: goroutines and channels
- [ ] Theory: packages and `go mod`
- [ ] Mini-project: CLI task manager (add, list, done, delete)
- [ ] JSON file persistence
- [ ] README: purpose and implementation details

### 🔲 Module 02 — REST API with net/http
- [ ] HTTP server setup with `net/http`
- [ ] Manual routing with `http.ServeMux`
- [ ] JSON request body decoding
- [ ] JSON response encoding
- [ ] Proper HTTP status codes
- [ ] Logging middleware
- [ ] README: theory + step-by-step guide

### 🔲 Module 03 — Gin Framework
- [ ] Gin router setup and route groups
- [ ] Path params, query params, request binding
- [ ] Input validation with `go-playground/validator`
- [ ] Middleware: CORS, logger, recovery
- [ ] Layered architecture: handler → service → repository
- [ ] README: project structure explanation

### 🔲 Module 04 — Database with PostgreSQL + GORM
- [ ] PostgreSQL via Docker (`docker-compose.yml`)
- [ ] GORM connection and config
- [ ] Model definitions with struct tags
- [ ] `AutoMigrate` setup
- [ ] CRUD operations via GORM
- [ ] `golang-migrate` for versioned migrations
- [ ] `.env` config with `godotenv`
- [ ] README: setup and DB schema

### 🔲 Module 05 — Authentication with JWT
- [ ] User register endpoint (`POST /auth/register`)
- [ ] User login endpoint (`POST /auth/login`)
- [ ] `bcrypt` password hashing
- [ ] JWT token generation on login
- [ ] JWT validation middleware
- [ ] Protect task routes — users see only their tasks
- [ ] Refresh token implementation
- [ ] README: auth flow diagram

### 🔲 Module 06 — Testing in Go
- [ ] Unit tests for service layer (table-driven)
- [ ] Mock repository using interfaces
- [ ] Handler tests with `httptest`
- [ ] Integration tests with test PostgreSQL DB
- [ ] Coverage report (`go test -coverprofile`)
- [ ] README: how to run each test type

### 🔲 Module 07 — Docker & Deployment
- [ ] `Dockerfile` with multi-stage build
- [ ] `docker-compose.yml` for local dev (API + DB)
- [ ] Health check endpoint (`GET /health`)
- [ ] `render.yaml` for Render deployment
- [ ] Deploy to Render free tier
- [ ] `.env.example` file
- [ ] README: local setup and deployment steps

---

## Daily Log

### 2026-07-01
- Initialized the project and pushed to GitHub
- Created learning plan (README.md)
- Created high-level and low-level design diagrams
- Set up PROGRESS.md and daily reminder workflow

---

> **Tip:** Each time you finish a task above, check it off `[x]` and add an entry to the Daily Log.
> Commit with: `git commit -m "docs: update progress YYYY-MM-DD"`
