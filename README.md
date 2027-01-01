### Roadmap

- [x] Scaffolding
- [x] Database foundation
  - [x] PostgreSQL with Docker
  - [x] SQLAlchemy connectivity, engine with env vars in config
  - [x] Session management (session maker and yield session)
  - [x] Declarative base
- [ ] Notification model and schemas
- [ ] Notification creation service
- [ ] Create endpoint and integration
- [ ] Query notifications
- [ ] Update notifications
- [ ] Delete notifications
- [ ] Channel-specific sending logic (Design Pattern)
- [ ] Authentication and ownership (User registration, login, auth and protected endpoints)

- [ ] Automated Testing
- [ ] Docker & CI/CD (Circle CI, Github actions)
- [ ] Alembic, Kubernetes, deployment
- [ ] Documentation & Final Review

Vertical Slice Development - Implement a feature end-to-end

Alembic for migration

### Excecution
`uv sync`
`uv run fastapi dev`

### DB in Docker
`docker compose up`

### Dependencies
- fastapi with standards
- sqlalchemy: ORM
- psycopg 3: postgres sql driver for python
- pydantic-settings: load from .env


### Roadmap

- [x] Scaffolding
- [ ] API & Business Logic
- [x] Database foundation
  - [ ] Implement first feature end to end
  - [ ] Implement subsequent features
  - [ ] Integrate cross-cutting concerns
  - [ ] Authentication and ownership (User registration, login, auth and protected endpoints)
- [ ] Automated Testing
- [ ] Containerization and & CI/CD (Circle CI, Github actions)
- [ ] Alembic(migrations), Kubernetes, deployment
- [ ] Documentation & Final Review (setup, excecutions, tradeoffs, practice interview)