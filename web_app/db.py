"""Dual SQLite / PostgreSQL database helper for BCB 2026 Study System."""
from __future__ import annotations

import os
import re
import sqlite3
from pathlib import Path
from typing import Any, Iterable

DB_PATH = Path(__file__).resolve().parent / "bcb_estudos.db"


def get_database_url() -> str:
    return (
        os.environ.get("DATABASE_URL")
        or os.environ.get("POSTGRES_URL")
        or ""
    ).strip()


def is_postgres() -> bool:
    url = get_database_url()
    return url.startswith("postgres://") or url.startswith("postgresql://")


def _to_pg_sql(sql: str) -> str:
    return sql.replace("?", "%s")


class DbConnection:
    """Thin wrapper normalizing sqlite3 and psycopg connections."""

    def __init__(self, raw_conn: Any, postgres: bool) -> None:
        self._conn = raw_conn
        self.postgres = postgres

    def __enter__(self) -> "DbConnection":
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        try:
            if exc_type is not None:
                self._conn.rollback()
        finally:
            self._conn.close()

    def execute(self, sql: str, params: Iterable[Any] = ()) -> Any:
        q = _to_pg_sql(sql) if self.postgres else sql
        if self.postgres:
            cur = self._conn.cursor()
            cur.execute(q, tuple(params))
            return cur
        return self._conn.execute(q, tuple(params))

    def executemany(self, sql: str, seq_of_params: Iterable[Iterable[Any]]) -> None:
        rows = [tuple(p) for p in seq_of_params]
        if not rows:
            return
        q = _to_pg_sql(sql) if self.postgres else sql
        if self.postgres:
            with self._conn.cursor() as cur:
                cur.executemany(q, rows)
        else:
            self._conn.executemany(q, rows)

    def executescript(self, script: str) -> None:
        if not self.postgres:
            self._conn.executescript(script)
            return
        statements = [s.strip() for s in script.split(";") if s.strip()]
        with self._conn.cursor() as cur:
            for stmt in statements:
                cur.execute(stmt)

    def insert_and_fetch(self, table: str, sql: str, params: Iterable[Any]) -> dict[str, Any]:
        if not re.fullmatch(r"[a-z_]+", table):
            raise ValueError(f"Invalid table name: {table}")
        if self.postgres:
            cur = self.execute(f"{sql.rstrip().rstrip(';')} RETURNING *", params)
            row = cur.fetchone()
            return dict(row)
        cur = self.execute(sql, params)
        row = self.execute(f"SELECT * FROM {table} WHERE id = ?", (cur.lastrowid,)).fetchone()
        return dict(row)

    def commit(self) -> None:
        self._conn.commit()


def get_db() -> DbConnection:
    if is_postgres():
        import psycopg
        from psycopg.rows import dict_row

        conn = psycopg.connect(
            get_database_url(),
            row_factory=dict_row,
            connect_timeout=10,
        )
        return DbConnection(conn, postgres=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return DbConnection(conn, postgres=False)


def schema_sql(postgres: bool) -> str:
    pk_id = "SERIAL PRIMARY KEY" if postgres else "INTEGER PRIMARY KEY AUTOINCREMENT"
    return f"""
        CREATE TABLE IF NOT EXISTS topics (
            code TEXT PRIMARY KEY,
            status TEXT NOT NULL DEFAULT 'Não Iniciado',
            theory_done INTEGER NOT NULL DEFAULT 0,
            rev_7d INTEGER NOT NULL DEFAULT 0,
            rev_30d INTEGER NOT NULL DEFAULT 0,
            questions_done INTEGER NOT NULL DEFAULT 0,
            questions_correct INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT
        );
        CREATE TABLE IF NOT EXISTS weeks (
            week_code TEXT PRIMARY KEY,
            done INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS study_logs (
            id {pk_id},
            created_at TEXT NOT NULL,
            discipline TEXT NOT NULL,
            activity_type TEXT NOT NULL,
            minutes INTEGER NOT NULL,
            notes TEXT DEFAULT ''
        );
        CREATE TABLE IF NOT EXISTS error_notebook (
            id {pk_id},
            created_at TEXT NOT NULL,
            discipline TEXT NOT NULL,
            topic TEXT NOT NULL,
            error_type TEXT NOT NULL,
            mistake TEXT NOT NULL,
            golden_rule TEXT NOT NULL,
            reviewed INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS flashcard_state (
            card_id TEXT PRIMARY KEY,
            reps INTEGER NOT NULL DEFAULT 0,
            interval_days INTEGER NOT NULL DEFAULT 0,
            ease REAL NOT NULL DEFAULT 2.5,
            due_date TEXT NOT NULL,
            lapses INTEGER NOT NULL DEFAULT 0,
            last_reviewed TEXT
        );
        CREATE TABLE IF NOT EXISTS question_attempts (
            question_id TEXT PRIMARY KEY,
            selected TEXT NOT NULL,
            is_correct INTEGER NOT NULL,
            answered_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS simulado_runs (
            id {pk_id},
            created_at TEXT NOT NULL,
            sim_name TEXT NOT NULL,
            total_q INTEGER NOT NULL,
            gerais_hits INTEGER NOT NULL,
            gerais_total INTEGER NOT NULL,
            espec_hits INTEGER NOT NULL,
            espec_total INTEGER NOT NULL,
            elapsed_min INTEGER NOT NULL,
            passed INTEGER NOT NULL,
            breakdown_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS essays (
            id {pk_id},
            created_at TEXT NOT NULL,
            prompt_id TEXT NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            lines_est INTEGER NOT NULL,
            score REAL NOT NULL,
            rubric_json TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS watched_videos (
            code TEXT PRIMARY KEY,
            watched INTEGER NOT NULL DEFAULT 0,
            watched_at TEXT
        );
        CREATE TABLE IF NOT EXISTS listened_podcasts (
            code TEXT PRIMARY KEY,
            listened INTEGER NOT NULL DEFAULT 0,
            listened_at TEXT
        );
    """
