# Аудит архитектуры `the_final_task`

Дата проверки: 25.11.2026
Объект проверки: `c:\Users\israil\Desktop\the_final_task`
Эталон: структура из плана (docs/, services/{users_service,tasks_service,notification_service}, docker-compose.yml, README.md)

---

## 1. Итоговый вердикт (кратко)

| Аспект | Оценка | Комментарий |
|---|---|---|
| Соответствие дерева файлов плану | **Совместимо (после правок)** | Устранено 9 расхождений: опечатка в имени каталога, 3 отсутствующих `__init__.py`, 4 отсутствующих модуля в `tasks_service/app`, отсутствующий `requirements.txt` в `notification_service` |
| Качество архитектуры «как есть» | **Не оценивается (N/A)** | Все модули — файлы нулевого размера. Бизнес-логики, слоёв, контрактов и зависимостей нет, оценивать нечего |
| Качество целевой (заявленной) архитектуры | **Хорошее, но неполное** | Корректное разбиение на 3 сервиса по домену; не описаны брокер, схема БД, контракты API, отказоустойчивость — см. §5 |
| Готовность к запуску (`docker compose up`) | **0 %** | `docker-compose.yml`, `Dockerfile` ×3, `main.py` ×3 пустые |

**Главный вывод:** на данный момент это не архитектура, а каркас каталогов. Структурно каркас совместим с планом, но ни один сервис не импортируется, не собирается и не запускается. Проверять «качество архитектуры» имеет смысл только после наполнения `config.py` / `database.py` / `models.py` / `schemas.py` / `main.py`.

---

## 2. Матрица соответствия плану

| Элемент плана | Фактически (до проверки) | Статус | Действие |
|---|---|---|---|
| `docs/screenshots/` | каталог есть, пуст | ⚠️ | скриншоты добавить вручную |
| `docs/architecture.drawio` | есть, 0 байт | ❌ | не валидный XML — drawio его не откроет |
| `docs/architecture.png` | есть, 0 байт | ❌ | не валидный PNG |
| `docs/curl-examples.md` | есть, 0 байт | ❌ | примеры запросов отсутствуют |
| `services/users_service/` | **`services/users_serivce/`** (опечатка) | ❌ → ✅ | каталог переименован |
| `users_service/app/__init__.py` | отсутствовал | ❌ → ✅ | создан пустой файл |
| `users_service/app/config.py` | есть, 0 байт | ❌ | не реализован |
| `users_service/app/database.py` | есть, 0 байт | ❌ | не реализован |
| `users_service/app/models.py` | есть, 0 байт | ❌ | не реализован |
| `users_service/app/schemas.py` | есть, 0 байт | ❌ | не реализован |
| `users_service/app/main.py` | есть, 0 байт | ❌ | не реализован |
| `users_service/Dockerfile` | есть, 0 байт | ❌ | пустой Dockerfile — `docker build` падает |
| `users_service/requirements.txt` | 4 строки | ⚠️ | дополнен, остаётся лишний `requests` |
| `tasks_service/app/__init__.py` | отсутствовал | ❌ → ✅ | создан пустой файл |
| `tasks_service/app/config.py` | **отсутствовал** | ❌ → ✅ | создан пустой файл (требование плана) |
| `tasks_service/app/database.py` | **отсутствовал** | ❌ → ✅ | создан пустой файл |
| `tasks_service/app/models.py` | **отсутствовал** | ❌ → ✅ | создан пустой файл |
| `tasks_service/app/schemas.py` | **отсутствовал** | ❌ → ✅ | создан пустой файл |
| `tasks_service/app/main.py` | есть, 0 байт | ❌ | не реализован |
| `tasks_service/Dockerfile` | 0 байт | ❌ | пустой |
| `tasks_service/requirements.txt` | 0 байт | ❌ → ⚠️ | заполнен предложенным baseline |
| `notification_service/app/__init__.py` | отсутствовал | ❌ → ✅ | создан пустой файл |
| `notification_service/app/main.py` | 0 байт | ❌ | не реализован |
| `notification_service/Dockerfile` | 0 байт | ❌ | пустой |
| `notification_service/requirements.txt` | **отсутствовал** | ❌ → ✅ | создан |
| `docker-compose.yml` | 0 байт | ❌ | нет ни одного сервиса/сети/volume |
| `README.md` | 0 байт | ❌ | нет инструкции запуска |
| Дополнительно: `.gitignore`, `.env.example` | отсутствуют | ⚠️ | секреты/`.venv`/`__pycache__` не отсечены, конфиг не документирован |
| Дополнительно: git-репозиторий | отсутствует | ⚠️ | истории изменений нет (`git status` → not a repository) |

Легенда: ✅ соответствует плану, ⚠️ частично/требует доработки, ❌ не соответствует.

---

## 3. Что было исправлено в рамках проверки

Изменения строго структурные, бизнес-логика не добавлялась.

1. `services/users_serivce` → `services/users_service`
   Опечатка делала каталог несовместимым с планом и ломала бы любые ссылки в `docker-compose.yml`, `Dockerfile` (`COPY`) и README.
2. Созданы пустые `app/__init__.py` в трёх сервисах.
   Без них `app` — namespace-package: `uvicorn app.main:app` обычно работает, но `from app.config import settings` внутри пакета и запуск тестов/линтеров из корня дают нестабильное поведение, а `__init__.py` прямо требуется планом.
3. Созданы 4 отсутствовавших модуля `services/tasks_service/app/{config,database,models,schemas}.py`.
   В дереве был только `main.py`, хотя план требует полный набор слоёв — `tasks_service` был единственным сервисом с асимметричной структурой. Без `config.py`/`database.py`/`models.py`/`schemas.py` `main.py` нечем наполнять по плану.
4. Создан `services/notification_service/requirements.txt` — его не было в дереве.
5. `services/tasks_service/requirements.txt` был пустым — заполнен baseline-набором зависимостей.

> **Допущение:** наборы зависимостей в `requirements.txt` — предложенный baseline под FastAPI + PostgreSQL + Redis-события. Если ваш план фиксирует другой стек (например, RabbitMQ/Kafka, asyncpg вместо psycopg, MongoDB), скорректируйте — на структуру каталогов это не влияет.

Проверка соответствия дерева плану (PowerShell):

```powershell
$root = 'c:\Users\israil\Desktop\the_final_task'
$expected = @(
  'docs\curl-examples.md','docs\architecture.drawio','docs\architecture.png',
  'services\users_service\app\__init__.py','services\users_service\app\config.py',
  'services\users_service\app\database.py','services\users_service\app\models.py',
  'services\users_service\app\schemas.py','services\users_service\app\main.py',
  'services\users_service\Dockerfile','services\users_service\requirements.txt',
  'services\tasks_service\app\__init__.py','services\tasks_service\app\config.py',
  'services\tasks_service\app\database.py','services\tasks_service\app\models.py',
  'services\tasks_service\app\schemas.py','services\tasks_service\app\main.py',
  'services\tasks_service\Dockerfile','services\tasks_service\requirements.txt',
  'services\notification_service\app\__init__.py','services\notification_service\app\main.py',
  'services\notification_service\Dockerfile','services\notification_service\requirements.txt',
  'docker-compose.yml','README.md'
)
$expected | ForEach-Object {
  $state = $(if (Test-Path (Join-Path $root $_)) { 'OK' } else { 'MISSING' })
  '{0,-58} {1}' -f $_, $state
}
```

---

## 4. Блокеры (P0) — без них проект не запускается

1. **Пустые `Dockerfile` (3 шт.).** `docker build` завершится ошибкой: нет стадии `FROM`. Минимально нужно: `FROM python:3.12-slim`, `WORKDIR /app`, `COPY requirements.txt`, `pip install --no-cache-dir -r requirements.txt`, `COPY app ./app`, `CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000"]`.
2. **Пустые `main.py` (3 шт.).** Нечего запускать: нет объекта `app`, `uvicorn` не стартует, контейнер падает с `Exited (1)`.
3. **Пустой `docker-compose.yml`.** `docker compose config` даёт пустую конфигурацию, `up` поднимать нечего: нет `services`, `networks`, `volumes`, `healthcheck`, `depends_on`. Подтверждено фактической проверкой: `docker compose config --quiet` → `empty compose file`.
4. **Пустые `config.py` / `database.py` / `models.py` / `schemas.py`.** Импорты в `main.py` (`from app.config import settings`, `from app.database import Base, get_db`) невозможны → приложение не стартует.
5. **Пустой `README.md`.** Нет команды запуска, портов, переменных окружения — проверить проект по документации нельзя.
6. **`docs/architecture.png` и `docs/architecture.drawio` нулевого размера** — это не заготовки, а битые файлы: drawio покажет ошибку формата, PNG не отрендерится. Либо удалить, либо сгенерировать реальные (§7).
7. **У `notification_service` нет `config.py`.** Если сервису нужны настройки БД/брокера, они окажутся в `main.py` в виде `os.getenv` — нарушение единообразия слоёв. Планом это упрощение допущено (см. §5.7), но тогда не добавляйте туда `models.py`/`database.py` «наполовину».

## 5. Качество заявленной архитектуры: риски и рекомендации

### 5.1 Границы сервисов (сильная сторона)
Разбиение по доменам корректное: `users` (идентичность), `tasks` (бизнес-сущности с владельцем), `notification` (побочный эффект доставки). Слабая связанность обеспечивается тем, что `tasks_service` ссылается на пользователя по `user_id` и не держит таблицу `users` у себя. **Зафиксируйте в README правило:** ни один сервис не читает БД другого напрямую (никаких JOIN между доменами).

### 5.2 База данных: одна СУБД — две независимые БД
Один экземпляр PostgreSQL в compose — приемлемый трейд-офф для учебного проекта, но БД должны быть **разными** (`users_db`, `tasks_db`), иначе появляется соблазн общих запросов между доменами. Плата за общий экземпляр: падение Postgres валит оба сервиса — задокументируйте это как осознанное ограничение.

### 5.3 Взаимодействие users ↔ tasks
`users_service/requirements.txt` содержит и `httpx`, и `requests`. `requests` синхронный — внутри `async def` он блокирует event loop. **Оставьте только `httpx`.** Дополнительно нужны:
- явный таймаут (`AsyncClient(timeout=...)`);
- маппинг ошибок: `404`/`5xx` от `users_service` → `422`/`503`, а не «голый» `500`;
- решение по отказоустойчивости: синхронная проверка пользователя на каждом `POST /tasks` делает `tasks_service` жёстко зависимым от `users_service`. Для учебного проекта допустимо — но это надо описать в README (§5.6).


### 5.4 Уведомления: нужен брокер (архитектурный пробел плана)
`notification_service` не должен вызываться синхронно из `tasks_service` — иначе создание задачи ждёт SMTP/HTTP и падает вместе с доставкой. Правильно: `tasks_service` публикует событие (`task.created`, `task.completed`), `notification_service` его потребляет. В плане брокер не отражён ни в дереве, ни в compose. Минимальный вариант, совместимый с текущей структурой: **Redis** (Pub/Sub или Streams) — контейнер `redis` в compose + `redis` в `requirements.txt` (добавлен). RabbitMQ/Kafka потребовали бы отдельного модуля `consumers/`, что выходит за рамки плана.

### 5.5 Идемпотентность и повторная доставка
У Pub/Sub нет гарантий at-most-once: при ретраях уведомление может уйти дважды. Зафиксируйте в README семантику «at-least-once, дубликаты допустимы» — либо используйте Redis Streams + consumer group + `event_id` для дедупликации.

### 5.6 Конфигурация и секреты
`config.py` — правильный слой. Требования:
- значения только из env (pydantic-settings), без хардкода `localhost:5432` в `database.py`;
- `.env.example` в корне со всеми переменными (`DATABASE_URL`, `REDIS_URL`, `USERS_SERVICE_URL`, `TASKS_SERVICE_URL`);
- `.env` в `.gitignore`. Сейчас `.gitignore` нет и git не инициализирован — при первом `git init` рискуете закоммитить `.env`, `.venv`, `__pycache__`.

### 5.7 Единообразие слоёв
`users_service` и `tasks_service` имеют одинаковый набор `config/database/models/schemas/main` — это плюс (проще ревью). `notification_service` по плану — только `main.py`; асимметрия осознанная, но её нужно объяснить в README, иначе выглядит как незавершённость.

### 5.8 Работа с БД внутри сервисов
- `database.py`: один `engine`, `sessionmaker`, `get_db()` с `try/finally: close()`;
- миграции в плане не предусмотрены (нет Alembic) → используйте `Base.metadata.create_all()` в `lifespan` и опишите это в README, иначе на защите спросят про схему/миграции;
- `models.py` — только ORM, `schemas.py` — только Pydantic (`UserCreate/UserRead`, `TaskCreate/TaskUpdate/TaskRead` с `from_attributes=True`). Смешивание слоёв — самая частая претензия к качеству.

### 5.9 Наблюдаемость и порядок старта
Добавьте каждому сервису `GET /health` (для `users`/`tasks` — `SELECT 1`, для `notification` — `redis.ping()`), в compose — `healthcheck` + `depends_on: condition: service_healthy`. Без этого `tasks_service` стартует раньше Postgres и падает на первом запросе.

### 5.10 Совместимость compose ↔ Dockerfile ↔ имена хостов
- `build:` в compose должен указывать на существующий каталог (`./services/users_service`) — после переименования опечатки это выполнимо; проверяйте `docker compose config`;
- выберите один стиль имён хостов (`users_service` или `users-service`) и используйте его везде: в `USERS_SERVICE_URL`, в `depends_on`, в README;
- порты планом не заданы. Предложение: 8001 — users, 8002 — tasks, 8003 — notification.


---

## 6. Что должно быть в каждом пустом файле (чеклист наполнения)

| Файл | Минимальное содержимое |
|---|---|
| `users_service/app/config.py` | `class Settings(BaseSettings)`: `database_url`, `app_name`; `settings = Settings()` |
| `users_service/app/database.py` | `engine`, `SessionLocal`, `Base`, `def get_db()` |
| `users_service/app/models.py` | `class User(Base)`: `id`, `email` (unique), `full_name`, `created_at` |
| `users_service/app/schemas.py` | `UserCreate`, `UserRead` (`from_attributes=True`) |
| `users_service/app/main.py` | `app = FastAPI(...)`, `create_all` в `lifespan`, `POST/GET /users`, `GET /users/{id}`, `GET /health` |
| `tasks_service/app/config.py` | `database_url`, `users_service_url`, `redis_url`, `app_name` |
| `tasks_service/app/database.py` | то же, что в users, но свой `Base` |
| `tasks_service/app/models.py` | `class Task(Base)`: `id`, `title`, `description`, `status`, `user_id` (**без FK на чужую БД**), `created_at` |
| `tasks_service/app/schemas.py` | `TaskCreate`, `TaskUpdate`, `TaskRead` |
| `tasks_service/app/main.py` | CRUD `/tasks`, проверка владельца через `httpx`, публикация события в Redis |
| `notification_service/app/main.py` | подписка на Redis-канал, отправка уведомления (лог/заглушка), `GET /health` |
| `*/Dockerfile` (×3) | `FROM python:3.12-slim` → `WORKDIR /app` → `COPY requirements.txt` → `RUN pip install` → `COPY app ./app` → `CMD ["uvicorn", ...]` |
| `docker-compose.yml` | `postgres`, `redis`, 3 сервиса, `networks: [backend]`, `volumes: [pgdata]`, `healthcheck`, `depends_on` |
| `README.md` | схема, порты, `docker compose up --build`, переменные env, примеры запросов, ограничения (§5) |
| `docs/curl-examples.md` | 2–4 curl на каждый сервис, включая ошибочные сценарии (несуществующий `user_id` → `4xx`) |
| `docs/architecture.drawio` / `.png` | реальная диаграмма (§7), а не 0-байтные файлы |

---

## 7. Предлагаемая диаграмма (Mermaid → drawio / PNG)

````mermaid
flowchart LR
    Client([Клиент / curl])

    subgraph Backend["docker network: backend"]
        US["users_service :8001<br/>FastAPI + SQLAlchemy"]
        TS["tasks_service :8002<br/>FastAPI + SQLAlchemy"]
        NS["notification_service<br/>consumer"]
        PG[("PostgreSQL<br/>users_db / tasks_db")]
        RD[("Redis<br/>events")]
    end

    Client -->|"HTTP /users"| US
    Client -->|"HTTP /tasks"| TS
    US -->|"SQL"| PG
    TS -->|"SQL"| PG
    TS -->|"HTTP GET /users/{id} (httpx)"| US
    TS -->|"publish task.*"| RD
    RD -->|"subscribe / streams"| NS
````

Как получить файлы, требуемые планом:
- **drawio:** draw.io → *Arrange → Insert → Advanced → Mermaid* → вставить блок выше → сохранить как `docs/architecture.drawio`;
- **png:** *File → Export as → PNG* (или `drawio --export --format png --output docs/architecture.png docs/architecture.drawio`, если установлен CLI drawio-desktop).

---

## 8. Как проверить проект после наполнения

```powershell
cd 'c:\Users\israil\Desktop\the_final_task'

# 1) синтаксис Python без установки зависимостей
python -m compileall -q services

# 2) валидность compose и отсутствие пустых Dockerfile/requirements
docker compose config --quiet
Get-ChildItem services -Recurse -File | Where-Object { $_.Length -eq 0 } | Select-Object FullName

# 3) сборка и запуск
docker compose up --build -d
docker compose ps

# 4) smoke-тесты
curl.exe -s -o NUL -w "%{http_code}`n" http://localhost:8001/health
curl.exe -s -o NUL -w "%{http_code}`n" http://localhost:8002/health
curl.exe -s -X POST http://localhost:8001/users -H "Content-Type: application/json" -d '{\"email\":\"a@b.c\",\"full_name\":\"Test\"}'
curl.exe -s -X POST http://localhost:8002/tasks -H "Content-Type: application/json" -d '{\"title\":\"task\",\"user_id\":1}'

# 5) проверка, что событие дошло до notification_service
docker compose logs --tail=50 notification_service
```

---

## 9. Приоритетный план доработки

| Приоритет | Задачи |
|---|---|
| **P0** | Наполнить `Dockerfile` ×3, `docker-compose.yml`, `main.py` ×3, `config.py`/`database.py`/`models.py`/`schemas.py` — без этого проект не запускается |
| **P0** | Заменить битые `architecture.drawio`/`architecture.png`; написать `README.md` и `docs/curl-examples.md` |
| **P1** | Убрать `requests` из `users_service`; ввести Redis-брокер для уведомлений; `GET /health` + `healthcheck` + `depends_on` |
| **P1** | `.gitignore`, `.env.example`, `git init` + первый коммит |
| **P2** | Идемпотентность событий, таймауты/ретраи межсервисных вызовов, скриншоты в `docs/screenshots/` (Swagger, `docker compose ps`, логи) |


---

## 10. Журнал выполненных проверок

| Проверка | Команда | Результат |
|---|---|---|
| Соответствие дерева плану | `$expected \| Where-Object { -not (Test-Path ...) }` | До правок отсутствовало 9 элементов; после правок — **все 25 элементов плана на месте** |
| Синтаксис Python | `python -m compileall -q services` | OK (пустые модули синтаксически валидны; реального кода нет) |
| Пустые файлы | `Get-ChildItem -Recurse -File \| Where-Object Length -eq 0` | Осталось 22 файла нулевого размера — это незаполненные заготовки (§4, §6) |
| Валидность compose | `docker compose config --quiet` | `ERROR: empty compose file` — блокер P0 подтверждён |
| Запуск стека | `docker compose up --build -d` | Не выполнялся: compose и все Dockerfile пустые, сборка заведомо невозможна |
| Версии окружения | `python --version`, `docker --version`, `docker compose version` | Python 3.13.4; Docker 29.7.2; Compose v5.5.0 |

Итог: **структурная совместимость с планом достигнута (25/25)**, функциональная готовность — 0 %, требуется наполнение файлов по чеклисту §6 в порядке приоритетов §9.

