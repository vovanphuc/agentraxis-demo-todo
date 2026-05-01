from .models import TodoItem, UpdateTodoRequest


todos: list[TodoItem] = []


def get_all() -> list[TodoItem]:
    return todos.copy()


def get_by_id(id: str) -> TodoItem | None:
    return next((todo for todo in todos if todo.id == id), None)


def add(todo: TodoItem) -> TodoItem:
    todos.append(todo)
    return todo


def update(id: str, data: UpdateTodoRequest) -> TodoItem | None:
    todo = get_by_id(id)
    if todo is None:
        return None

    updates = _model_dump(data)
    if updates.get("title") is not None:
        todo.title = updates["title"]
    if updates.get("completed") is not None:
        todo.completed = updates["completed"]

    return todo


def delete(id: str) -> bool:
    todo = get_by_id(id)
    if todo is None:
        return False

    todos.remove(todo)
    return True


def _model_dump(data: UpdateTodoRequest) -> dict[str, object]:
    if hasattr(data, "model_dump"):
        return data.model_dump(exclude_unset=True)
    return data.dict(exclude_unset=True)
