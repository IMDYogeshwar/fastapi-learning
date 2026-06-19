resourcehub-backend/
│
├── app/
│   ├── main.py                 # FastAPI application
│   ├── config.py               # Application configuration
│   ├── dependencies.py         # Shared FastAPI dependencies
│   │
│   ├── api/
│   │   └── v1/
│   │       ├── router.py       # Includes all module routers
│   │       ├── auth.py
│   │       ├── company.py
│   │       ├── office.py
│   │       ├── client.py
│   │       ├── team.py
│   │       ├── employee.py
│   │       ├── skill.py
│   │       ├── resource_request.py
│   │       ├── transfer.py
│   │       └── dashboard.py
│   │
│   ├── models/                 # SQLAlchemy models
│   │   ├── user.py
│   │   ├── role.py
│   │   ├── company.py
│   │   ├── office.py
│   │   ├── client.py
│   │   ├── team.py
│   │   ├── employee.py
│   │   ├── skill.py
│   │   ├── employee_skill.py
│   │   ├── resource_request.py
│   │   └── transfer.py
│   │
│   ├── schemas/                # Pydantic request/response models
│   │   ├── auth.py
│   │   ├── company.py
│   │   ├── office.py
│   │   ├── client.py
│   │   ├── team.py
│   │   ├── employee.py
│   │   ├── skill.py
│   │   ├── resource_request.py
│   │   └── transfer.py
│   │
│   ├── services/               # Business logic
│   │   ├── auth_service.py
│   │   ├── employee_service.py
│   │   ├── project_service.py
│   │   ├── resource_service.py
│   │   └── dashboard_service.py
│   │
│   ├── repositories/           # Database operations
│   │   ├── employee_repository.py
│   │   ├── team_repository.py
│   │   ├── client_repository.py
│   │   └── resource_repository.py
│   │
│   ├── database/
│   │   ├── base.py
│   │   ├── session.py
│   │   └── init_db.py
│   │
│   ├── auth/
│   │   ├── jwt.py
│   │   ├── password.py
│   │   ├── permissions.py
│   │   └── oauth2.py
│   │
│   ├── middleware/
│   │   ├── logging.py
│   │   └── exception.py
│   │
│   ├── core/
│   │   ├── security.py
│   │   ├── constants.py
│   │   └── enums.py
│   │
│   ├── utils/
│   │   ├── pagination.py
│   │   ├── filters.py
│   │   ├── email.py
│   │   └── helpers.py
│   │
│   └── templates/
│       └── emails/
│
├── migrations/                 # Alembic migrations
│
├── tests/
│   ├── auth/
│   ├── employee/
│   ├── client/
│   └── conftest.py
│
├── docs/
│   ├── database_design.md
│   ├── api_design.md
│   └── architecture.md
│
├── scripts/
│   └── seed_data.py
│
├── .env
├── .gitignore
├── requirements.txt
├── alembic.ini
├── Dockerfile
├── docker-compose.yml
└── README.md