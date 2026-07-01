# Low Level Design — Per Module Detail

Detailed flow for each module showing exactly what is built and how it works.

---

## Module 01 — Go Fundamentals (CLI Task Manager)

```mermaid
flowchart LR
    A["main.go\nparse CLI args"] --> B{command?}
    B -->|add| C["Task{}\ncreate struct"]
    B -->|list| D["[]Task{}\nread JSON file"]
    B -->|done| E["find by ID\nmark complete"]
    B -->|delete| F["filter slice\nremove task"]

    C --> G["append to slice"]
    E --> G
    F --> G
    G --> H["json.Marshal\nwrite to tasks.json"]
    D --> I["json.Unmarshal\nprint to stdout"]
```

**Key concepts:** structs, slices, interfaces, error handling, `os.Args`, `encoding/json`

---

## Module 02 — REST API with net/http

```mermaid
flowchart TD
    CLIENT["curl / Postman"] -->|HTTP request| SERVER["http.ListenAndServe\n:8080"]

    SERVER --> MUX["http.ServeMux\n(router)"]

    MUX -->|GET /tasks| H1["listTasksHandler\nencode JSON response"]
    MUX -->|POST /tasks| H2["createTaskHandler\ndecode JSON body"]
    MUX -->|PUT /tasks/{id}| H3["updateTaskHandler\nread path param"]
    MUX -->|DELETE /tasks/{id}| H4["deleteTaskHandler\nread path param"]

    H1 --> STORE["In-memory store\n(map)"]
    H2 --> STORE
    H3 --> STORE
    H4 --> STORE

    STORE --> RESP["json.NewEncoder\nw.Write response"]
```

**Key concepts:** `http.Handler`, `http.ResponseWriter`, `http.Request`, `json.NewEncoder/Decoder`

---

## Module 03 — Gin Framework (Layered Architecture)

```mermaid
flowchart TD
    REQ["HTTP Request"] --> GIN["Gin Engine\n+ Middleware chain"]

    GIN --> LOG["Logger Middleware"]
    LOG --> CORS["CORS Middleware"]
    CORS --> RECOV["Recovery Middleware\n(catches panics)"]
    RECOV --> ROUTER["Route Groups\n/api/v1/tasks"]

    ROUTER --> HANDLER["Handler Layer\n(parse input, call service)"]
    HANDLER --> SERVICE["Service Layer\n(business logic)"]
    SERVICE --> REPO["Repository Layer\n(data access)"]
    REPO --> STORE["JSON file / in-memory"]

    HANDLER -->|validation error| ERR["400 Bad Request\nJSON error body"]
    SERVICE -->|not found| NF["404 Not Found"]
    REPO --> RESP["200 OK\nJSON response"]
```

**Key concepts:** `gin.Context`, route groups, `ShouldBindJSON`, `validator` tags, interface-based repository

---

## Module 04 — PostgreSQL + GORM

```mermaid
flowchart TD
    START["App starts"] --> ENV["Load .env\n(DB_HOST, DB_PORT, DB_USER...)"]
    ENV --> CONN["gorm.Open\n(postgres DSN)"]
    CONN --> MIGRATE["db.AutoMigrate\n(&Task{}, &User{})"]

    MIGRATE --> READY["API ready"]

    READY --> CREATE["db.Create(&task)"]
    READY --> FIND["db.Find(&tasks)"]
    READY --> UPDATE["db.Save(&task)"]
    READY --> DELETE["db.Delete(&task, id)"]

    subgraph Docker["docker-compose.yml"]
        PG["postgres:16\n(container)"]
        VOL["named volume\n(data persists)"]
        PG --- VOL
    end

    CONN -->|connects to| PG
```

**Key concepts:** GORM models, struct tags, `AutoMigrate`, transactions, `golang-migrate`

---

## Module 05 — JWT Authentication

```mermaid
flowchart TD
    REG["POST /auth/register\n{email, password}"] --> HASH["bcrypt.GenerateFromPassword\n(cost=12)"]
    HASH --> SAVE["db.Create(&user)"]

    LOGIN["POST /auth/login\n{email, password}"] --> FIND["db.Where email\nfind user"]
    FIND --> CHECK["bcrypt.CompareHashAndPassword"]
    CHECK -->|match| TOKEN["jwt.NewWithClaims\nsign with secret"]
    TOKEN --> RESP["200 OK\n{token, expires_at}"]
    CHECK -->|no match| UNAUTH["401 Unauthorized"]

    PROTECTED["GET /api/v1/tasks\nAuthorization: Bearer <token>"] --> MW["AuthMiddleware"]
    MW --> PARSE["jwt.ParseWithClaims\nvalidate signature + expiry"]
    PARSE -->|valid| CTX["set userID in gin.Context"]
    CTX --> HANDLER["Handler\nfilter tasks by userID"]
    PARSE -->|invalid| UNAUTH2["401 Unauthorized"]
```

**Key concepts:** `golang-jwt/jwt`, `bcrypt`, middleware, claims, protected routes

---

## Module 06 — Testing

```mermaid
flowchart TD
    subgraph Unit["Unit Tests (no DB, no HTTP)"]
        UT["service_test.go"] --> MOCK["MockRepository\n(implements interface)"]
        MOCK --> ASSERT["assert expected output\ntable-driven test cases"]
    end

    subgraph Handler["Handler Tests (no DB)"]
        HT["handler_test.go"] --> REC["httptest.NewRecorder"]
        REC --> REQ2["httptest.NewRequest"]
        REQ2 --> SERVE["router.ServeHTTP"]
        SERVE --> CHECK2["check status code\ndecode response body"]
    end

    subgraph Integration["Integration Tests (real test DB)"]
        IT["integration_test.go"] --> TESTDB["postgres test DB\n(docker-compose.test.yml)"]
        TESTDB --> SETUP["TestMain: run migrations"]
        SETUP --> RUN["full request → DB → response"]
        RUN --> TEARDOWN["cleanup test data"]
    end

    COV["go test ./... -coverprofile=coverage.out"]
    COV --> REPORT["go tool cover -html=coverage.out"]
```

**Key concepts:** `testing.T`, table-driven tests, `testify/assert`, `httptest`, interface mocks

---

## Module 07 — Docker & Deployment

```mermaid
flowchart TD
    subgraph Dockerfile["Multi-stage Dockerfile"]
        BUILD["Stage 1: builder\ngolang:1.22-alpine\ngo build -o app"]
        PROD["Stage 2: production\nalpine:latest\nCOPY --from=builder /app"]
        BUILD --> PROD
    end

    subgraph Compose["docker-compose.yml (local)"]
        API["api service\n(built from Dockerfile)"]
        PG2["postgres service\n(postgres:16-alpine)"]
        API -->|DB_HOST=postgres| PG2
    end

    PROD --> API

    subgraph Render["Render.com (cloud)"]
        WEB["Web Service\n(auto-builds from GitHub)"]
        PGCLOUD["Render PostgreSQL\n(managed, free tier)"]
        WEB -->|DATABASE_URL env var| PGCLOUD
    end

    API -->|push to main| WEB
    LIVE["🌐 https://taskapi.onrender.com"]
    WEB --> LIVE
```

**Key files:** `Dockerfile`, `docker-compose.yml`, `render.yaml`, `.env.example`
