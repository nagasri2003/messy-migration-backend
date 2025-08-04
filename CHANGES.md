## Major issues
- Passwords stored in plaintext, no validation, raw SQL usage, no error handling

## Changes made
- Moved to Flask‑SQLAlchemy, added Marshmallow schemas, bcrypt hashing, route separation, logging
- Added basic unit tests for key flows

## Trade‑offs
- Kept in‑memory SQLite for simplicity
- No pagination or email uniqueness handling beyond basic check

## Further work
- Add Alembic migrations, pagination, JWT auth
