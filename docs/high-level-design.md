# High Level Design — Go Backend API Learning Project

This diagram shows how all 7 modules connect together into a single production-ready REST API.
Each module adds a new layer — starting from raw Go syntax and ending with a live deployed service.

```mermaid
flowchart TD
    DEV["👨‍💻 Developer\n(Local Machine)"]

    subgraph MOD01["Module 01 — Go Fundamentals"]
        CLI["CLI Task Manager\n(JSON file storage)"]
        GO["Go: structs, interfaces,\nerror handling, goroutines"]
    end

    subgraph MOD02["Module 02 — REST API (net/http)"]
        STD["Standard Library HTTP Server"]
        ROUTES["Manual Routing\nGET / POST / PUT / DELETE"]
        JSON["JSON encode / decode"]
    end

    subgraph MOD03["Module 03 — Gin Framework"]
        GIN["Gin Router\n+ Route Groups"]
        VALID["Input Validation\n(go-playground/validator)"]
        MW["Middleware\n(CORS, logging, recovery)"]
        LAYERS["Handler → Service → Repository"]
    end

    subgraph MOD04["Module 04 — PostgreSQL + GORM"]
        DB[("PostgreSQL\n(Docker)")]
        GORM["GORM ORM\n(models, migrations, CRUD)"]
        ENV["Environment Config\n(.env)"]
    end

    subgraph MOD05["Module 05 — JWT Auth"]
        AUTH["Auth Middleware\n(JWT validation)"]
        USERS["User Register / Login"]
        BCRYPT["bcrypt password hashing"]
        RBAC["Role-based access"]
    end

    subgraph MOD06["Module 06 — Testing"]
        UNIT["Unit Tests\n(testing package)"]
        MOCK["Mocks via Interfaces"]
        INTEG["Integration Tests\n(test DB)"]
        HTTP_TEST["Handler Tests\n(httptest)"]
    end

    subgraph MOD07["Module 07 — Docker & Deployment"]
        DOCKER["Dockerfile\n(multi-stage build)"]
        COMPOSE["docker-compose\n(API + PostgreSQL)"]
        DEPLOY["Deploy to Render\n(free tier)"]
    end

    LIVE["🌐 Live API\n(public URL)"]
    CLIENT["📱 API Client\n(curl / Postman)"]

    DEV --> CLI
    CLI --> STD
    STD --> GIN
    GIN --> LAYERS
    LAYERS --> GORM
    GORM --> DB
    LAYERS --> AUTH
    AUTH --> BCRYPT
    LAYERS --> UNIT
    UNIT --> MOCK
    UNIT --> INTEG
    GIN --> DOCKER
    DOCKER --> COMPOSE
    COMPOSE --> DEPLOY
    DEPLOY --> LIVE
    CLIENT -->|HTTP requests| LIVE
```

---

## API Evolution Across Modules

| Module | Storage | Auth | Framework | Deployment |
|--------|---------|------|-----------|------------|
| 01 | JSON file | None | CLI only | Local |
| 02 | JSON file | None | net/http | Local |
| 03 | JSON file | None | Gin | Local |
| 04 | PostgreSQL | None | Gin | Local |
| 05 | PostgreSQL | JWT | Gin | Local |
| 06 | PostgreSQL (test DB) | JWT | Gin | Local |
| 07 | PostgreSQL | JWT | Gin | **Live URL** |
