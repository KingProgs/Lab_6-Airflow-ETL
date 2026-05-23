# Лабораторна робота №6
## Побудова простого ETL процесу за допомогою Apache Airflow

---

## Опис роботи

У даній лабораторній роботі реалізовано простий ETL-конвеєр за допомогою Apache Airflow та Astro CLI.

ETL процес складається з трьох етапів:
- Extract — генерація JSON даних
- Transform — зменшення вкладеності JSON
- Load — створення DataFrame та виведення результату в консоль

Для реалізації ETL використано TaskFlow API Apache Airflow.

---

## Використані технології

- Apache Airflow
- Astro CLI
- Docker Desktop
- Python
- Pandas

---

## Структура проєкту

```text
Lab_6/
│
├── dags/
│   └── etl_pipeline.py
│
├── requirements.txt
├── Dockerfile
├── packages.txt
├── airflow_settings.yaml
└── README.md
```

## Основні команди

Запуск:
```bash
astro dev start
```

Перезапуск:
```bash
astro dev restart
```

Після запуску доступний сервіс:
- Airflow UI: `http://localhost:8080` (`admin` / `admin`)

Перегляд логів:
```bash
astro dev logs
```

## Зупинка
```bash
astro dev stop
```