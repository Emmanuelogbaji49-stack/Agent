---
description: "Python-specific conventions for strict typing, pytest, async, and Pydantic patterns"
applyTo: "**/*.py"
---

## Python Conventions

### Imports
- `from __future__ import annotations` at the top of every file
- Order: stdlib → third-party → local, separated by blank lines
- Prefer explicit imports over wildcard (`from module import *`)

### Type Hints (Strict)
- All function parameters and return types must have type hints
- Use `collections.abc` types: `Sequence`, `Mapping`, `Iterable` over `list`, `dict`
- Use `X | None` instead of `Optional[X]`
- Use generics and `TypeVar` when needed — never `Any`

### Data Models
- Use `Pydantic BaseModel` for request/response schemas and external data
- Use `@dataclass` for internal-only value objects
- Use `Enum` or `StrEnum` for finite choices — never bare strings

### Async Patterns
- Use `async def` for FastAPI/Starlette route handlers
- Use `httpx.AsyncClient` for HTTP calls — never `requests` in async code
- Use `asyncio.gather()` for concurrent I/O operations

### Testing (pytest only)
- Test files: `test_<module>.py` or `<module>_test.py`
- Use `@pytest.fixture` for setup — never `setUp()`/`tearDown()` methods
- Use `@pytest.mark.parametrize` for data-driven tests
- Use `@pytest.mark.asyncio` for async test functions
- Prefer `assert` statements over `self.assert*` methods

### FastAPI Patterns
- Define request/response models with Pydantic `BaseModel`
- Use dependency injection via `Depends()` for shared logic
- Use `status_code=` parameter on route decorators
- Use `HTTPException` for error responses — never return raw dicts with error codes

### Project Structure (Monorepo)
- Each app in its own directory with its own `pyproject.toml`
- Shared libraries in a `libs/` or `packages/` directory
- Use relative imports within a package, absolute imports across packages
