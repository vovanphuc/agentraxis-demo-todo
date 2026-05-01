# TODO App — Technical Specification

## Overview

A simple TODO web application with a Next.js frontend and FastAPI backend.
Users can list, create, complete, and delete todos through a web UI that calls a REST API.

## Architecture

```
┌──────────────────┐        HTTP/JSON        ┌──────────────────┐
│   Next.js 16     │  ───────────────────►   │   FastAPI         │
│   /web           │  ◄───────────────────   │   /api            │
│   (App Router)   │   localhost:3000→8000    │   (Python 3)      │
└──────────────────┘                         └──────────────────┘
                                                    │
                                              In-memory list
```

- **Frontend**: Next.js 16, App Router, TypeScript — served on port 3000
- **Backend**: Python 3, FastAPI — served on port 8000
- **Storage**: In-memory Python list (no database required for demo)

---

## Data Model

### Todo Item

| Field       | Type    | Description                          |
|-------------|---------|--------------------------------------|
| id          | string  | UUID v4, generated server-side       |
| title       | string  | 1–200 characters, required           |
| completed   | boolean | Default `false`                      |
| created_at  | string  | ISO 8601 timestamp, server-generated |

---

## REST API Contract

**Base URL**: `http://localhost:8000`

### `GET /todos`

List all todos.

- **Response** `200 OK`
  ```json
  [
    {
      "id": "uuid-string",
      "title": "Buy groceries",
      "completed": false,
      "created_at": "2026-05-01T10:00:00Z"
    }
  ]
  ```

### `POST /todos`

Create a new todo.

- **Request body**
  ```json
  { "title": "Buy groceries" }
  ```
- **Validation**: `title` is required, 1–200 characters.
- **Response** `201 Created`
  ```json
  {
    "id": "uuid-string",
    "title": "Buy groceries",
    "completed": false,
    "created_at": "2026-05-01T10:00:00Z"
  }
  ```
- **Error** `422 Unprocessable Entity` if validation fails.

### `PATCH /todos/{id}`

Update a todo (toggle completion or edit title).

- **Request body** (all fields optional)
  ```json
  { "completed": true }
  ```
- **Response** `200 OK` — returns the updated todo.
- **Error** `404 Not Found` if `id` does not exist.

### `DELETE /todos/{id}`

Delete a todo.

- **Response** `204 No Content`
- **Error** `404 Not Found` if `id` does not exist.

### CORS

The API must allow CORS from `http://localhost:3000` so the frontend can call it directly from the browser.

---

## Frontend Requirements

### Pages

**`/` — Todo List Page** (single page app)

1. **Header**: App title "TODO App"
2. **Add form**: Text input + "Add" button. Submits on Enter or click.
3. **Todo list**: Displays all todos, most recent first.
   - Each item shows: checkbox (toggle completed), title text, delete button.
   - Completed items have strikethrough styling.
4. **Empty state**: Show "No todos yet. Add one above!" when list is empty.

### Behavior

- On page load: fetch `GET /todos` and display the list.
- Add: call `POST /todos`, prepend the new todo to the list.
- Toggle complete: call `PATCH /todos/{id}` with `{ completed: !current }`.
- Delete: call `DELETE /todos/{id}`, remove from list.
- Optimistic UI is optional; waiting for API response is acceptable.

### Tech Constraints

- Next.js 16 with App Router
- TypeScript strict mode
- Client component for interactivity (`"use client"`)
- Fetch via `fetch()` — no extra HTTP library needed
- Minimal styling (CSS modules or inline styles are fine)

---

## Acceptance Criteria

### AC-1: Backend CRUD

- [ ] `GET /todos` returns `200` with a JSON array (empty on fresh start).
- [ ] `POST /todos` with `{"title": "Test"}` returns `201` with a todo object including `id`, `title`, `completed=false`, `created_at`.
- [ ] `PATCH /todos/{id}` with `{"completed": true}` returns `200` with `completed=true`.
- [ ] `DELETE /todos/{id}` returns `204` and the todo is gone from subsequent `GET`.
- [ ] `POST /todos` with empty title returns `422`.
- [ ] `PATCH /todos/{non-existent-id}` returns `404`.
- [ ] `DELETE /todos/{non-existent-id}` returns `404`.
- [ ] CORS allows requests from `http://localhost:3000`.

### AC-2: Frontend Display & Interaction

- [ ] Page loads and shows existing todos (or empty state).
- [ ] User can type a title and click "Add" (or press Enter) to create a todo.
- [ ] New todo appears in the list without page reload.
- [ ] User can click a checkbox to toggle completed state.
- [ ] Completed todos show strikethrough styling.
- [ ] User can click delete to remove a todo.
- [ ] Deleted todo disappears from the list without page reload.

### AC-3: Integration

- [ ] Frontend successfully calls backend API (no CORS errors).
- [ ] Full happy path works: add → display → complete → delete.

### AC-4: Tests

- [ ] `pytest` passes with all backend endpoint tests green.
- [ ] Playwright smoke test covers the happy path: add a todo → verify it appears → complete it → delete it.

---

## Directory Structure

```
/
├── api/                      # Backend
│   ├── main.py               # FastAPI app, routes, CORS
│   ├── models.py             # Pydantic models (Todo, CreateTodo, UpdateTodo)
│   ├── store.py              # In-memory todo store
│   ├── requirements.txt      # fastapi, uvicorn, pytest, httpx
│   └── tests/
│       └── test_todos.py     # pytest tests for all endpoints
│
├── web/                      # Frontend
│   ├── package.json
│   ├── tsconfig.json
│   ├── next.config.ts
│   ├── app/
│   │   ├── layout.tsx        # Root layout
│   │   ├── page.tsx          # Main todo page
│   │   └── globals.css       # Global styles
│   ├── components/
│   │   ├── TodoList.tsx      # Todo list component
│   │   ├── TodoItem.tsx      # Single todo item
│   │   └── AddTodo.tsx       # Add todo form
│   └── lib/
│       └── api.ts            # API client functions
│
├── tests/                    # E2E tests
│   └── e2e/
│       └── todo.spec.ts      # Playwright smoke test
│
└── docs/
    └── SPEC.md               # This file
```
