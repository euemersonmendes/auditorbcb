"""Web application backend for the BCB 2026 Data Intelligence Study System."""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import threading
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

from flask import Flask, abort, jsonify, redirect, render_template, request, send_from_directory, session

try:
    from web_app.db import get_db, is_postgres, schema_sql
    from web_app.parsers import (
        BASE_DIR,
        DISCIPLINES_META,
        EDITAL_TOPICS,
        PODCASTS_CATALOG,
        VIDEOAULAS_CATALOG,
        WEEKS_PLAN,
        list_library_docs,
        load_all_flashcards,
        load_all_questions,
        load_essay_prompts,
        parse_error_notebook_seed,
        render_doc_html,
        sync_errors_to_markdown,
    )
except ImportError:
    from db import get_db, is_postgres, schema_sql
    from parsers import (
        BASE_DIR,
        DISCIPLINES_META,
        EDITAL_TOPICS,
        PODCASTS_CATALOG,
        VIDEOAULAS_CATALOG,
        WEEKS_PLAN,
        list_library_docs,
        load_all_flashcards,
        load_all_questions,
        load_essay_prompts,
        parse_error_notebook_seed,
        render_doc_html,
        sync_errors_to_markdown,
    )

APP_DIR = Path(__file__).resolve().parent
MEDIA_MANIFEST_PATH = APP_DIR / "media_manifest.json"
IS_VERCEL = bool(os.environ.get("VERCEL") or os.environ.get("VERCEL_ENV"))

if MEDIA_MANIFEST_PATH.exists():
    MEDIA_MANIFEST: dict[str, str] = json.loads(MEDIA_MANIFEST_PATH.read_text(encoding="utf-8"))
else:
    MEDIA_MANIFEST = {}

app = Flask(__name__, template_folder=str(APP_DIR / "templates"), static_folder=str(APP_DIR / "static"))
app.config["JSON_AS_ASCII"] = False
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = IS_VERCEL
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=30)

# In-memory cache of static parsed assets and lazy DB initialization state
_CACHE: dict[str, Any] = {}
_DB_INIT_LOCK = threading.Lock()
_DB_INITIALIZED = False


def _get_app_password() -> str:
    return os.environ.get("APP_PASSWORD", "")


def _password_tag(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()[:16]


def _configure_secret_key() -> None:
    secret = os.environ.get("AUTH_SECRET") or os.environ.get("FLASK_SECRET_KEY") or ""
    if secret:
        app.secret_key = secret
        return
    pw = _get_app_password()
    if pw:
        app.secret_key = hashlib.sha256(f"bcb-2026-auth:{pw}".encode("utf-8")).hexdigest()
        return
    app.secret_key = "bcb-2026-local-dev-session-key"


_configure_secret_key()


def _is_authenticated() -> bool:
    pw = _get_app_password()
    if not pw:
        return True
    if not session.get("auth_ok"):
        return False
    return hmac.compare_digest(str(session.get("pw_tag", "")), _password_tag(pw))


def ensure_db() -> None:
    global _DB_INITIALIZED
    if _DB_INITIALIZED:
        return
    with _DB_INIT_LOCK:
        if _DB_INITIALIZED:
            return
        init_db()
        _DB_INITIALIZED = True


def get_questions() -> list[dict[str, Any]]:
    if "questions" not in _CACHE:
        _CACHE["questions"] = load_all_questions()
    return _CACHE["questions"]


def get_flashcards() -> list[dict[str, Any]]:
    if "flashcards" not in _CACHE:
        _CACHE["flashcards"] = load_all_flashcards()
    return _CACHE["flashcards"]


def init_db() -> None:
    with get_db() as conn:
        conn.executescript(schema_sql(conn.postgres))
        conn.executemany(
            "INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT(key) DO NOTHING",
            [("route", "22h"), ("current_week", "S01"), ("daily_done_json", "{}")],
        )
        conn.executemany(
            "INSERT INTO watched_videos (code) VALUES (?) ON CONFLICT(code) DO NOTHING",
            [(v["code"],) for v in VIDEOAULAS_CATALOG],
        )
        conn.executemany(
            "INSERT INTO listened_podcasts (code) VALUES (?) ON CONFLICT(code) DO NOTHING",
            [(p["code"],) for p in PODCASTS_CATALOG],
        )
        conn.executemany(
            "INSERT INTO topics (code) VALUES (?) ON CONFLICT(code) DO NOTHING",
            [(item["c"],) for item in EDITAL_TOPICS],
        )
        conn.executemany(
            "INSERT INTO weeks (week_code) VALUES (?) ON CONFLICT(week_code) DO NOTHING",
            [(wk["w"],) for wk in WEEKS_PLAN],
        )
        cnt_row = conn.execute("SELECT COUNT(*) AS cnt FROM error_notebook").fetchone()
        cnt = cnt_row["cnt"] if isinstance(cnt_row, dict) else cnt_row[0]
        if cnt == 0:
            seed_rows = [
                (
                    row["created_at"],
                    row["discipline"],
                    row["topic"],
                    row["error_type"],
                    row["mistake"],
                    row["golden_rule"],
                    row["reviewed"],
                )
                for row in parse_error_notebook_seed()
            ]
            conn.executemany(
                """
                INSERT INTO error_notebook (created_at, discipline, topic, error_type, mistake, golden_rule, reviewed)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                seed_rows,
            )
        conn.commit()


def _sync_error_md(conn: Any) -> None:
    if IS_VERCEL:
        return
    try:
        rows = [dict(r) for r in conn.execute("SELECT * FROM error_notebook ORDER BY id DESC").fetchall()]
        sync_errors_to_markdown(rows)
    except OSError:
        pass


def _media_exists(rel_path: str) -> bool:
    return (BASE_DIR / rel_path).exists() or rel_path in MEDIA_MANIFEST


def _media_index() -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    if _media_exists("edital-auditor_bcn-2026.pdf"):
        items.append({"type": "pdf", "title": "Edital Oficial nº 01/2026 (BCB)", "path": "edital-auditor_bcn-2026.pdf"})
    for v in VIDEOAULAS_CATALOG:
        if _media_exists(v["path"]):
            items.append({"type": "video", "title": v["title"], "path": v["path"]})
    for p in PODCASTS_CATALOG:
        if _media_exists(p["path"]):
            items.append({"type": "audio", "title": p["title"], "path": p["path"]})
    if _media_exists("Mapas_Mentais/Atlas_12_Mapas_Mentais_BCB_2026_FGV.html"):
        items.append({"type": "html", "title": "Atlas de 12 Mapas Mentais (Interativo)", "path": "Mapas_Mentais/Atlas_12_Mapas_Mentais_BCB_2026_FGV.html"})
    if _media_exists("Mapas_Mentais/Atlas_12_Mapas_Mentais_BCB_2026_FGV.pdf"):
        items.append({"type": "pdf", "title": "Atlas de 12 Mapas Mentais (PDF)", "path": "Mapas_Mentais/Atlas_12_Mapas_Mentais_BCB_2026_FGV.pdf"})
    return items


@app.before_request
def _guard_and_init():
    if request.path == "/health":
        return None
    if request.path in ("/login", "/logout"):
        return None
    if not _is_authenticated():
        if request.path.startswith("/api/") or request.path.startswith("/media/"):
            return jsonify({"error": "Authentication required"}), 401
        return redirect("/login")
    if request.path.startswith("/static/"):
        return None
    ensure_db()
    return None


@app.route("/health")
def health():
    return jsonify({"ok": True, "storage_backend": "postgres" if is_postgres() else "sqlite"})


@app.route("/login", methods=["GET", "POST"])
def login():
    pw = _get_app_password()
    if not pw:
        return redirect("/")
    error = ""
    if request.method == "POST":
        submitted = request.form.get("password", "")
        if hmac.compare_digest(submitted, pw):
            session.permanent = True
            session["auth_ok"] = True
            session["pw_tag"] = _password_tag(pw)
            return redirect("/")
        error = "Senha incorreta. Tente novamente."
    return render_template("login.html", error=error)


@app.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    return redirect("/login" if _get_app_password() else "/")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/bootstrap")
def api_bootstrap():
    with get_db() as conn:
        t_rows = {r["code"]: dict(r) for r in conn.execute("SELECT * FROM topics").fetchall()}
        w_rows = {r["week_code"]: bool(r["done"]) for r in conn.execute("SELECT * FROM weeks").fetchall()}
        logs = [dict(r) for r in conn.execute("SELECT * FROM study_logs ORDER BY id DESC LIMIT 60").fetchall()]
        total_min_row = conn.execute("SELECT COALESCE(SUM(minutes), 0) AS total_min FROM study_logs").fetchone()
        total_min = total_min_row["total_min"] if isinstance(total_min_row, dict) else total_min_row[0]
        errors = [dict(r) for r in conn.execute("SELECT * FROM error_notebook ORDER BY id DESC").fetchall()]
        sim_runs = [dict(r) for r in conn.execute("SELECT * FROM simulado_runs ORDER BY id DESC LIMIT 30").fetchall()]
        essays = [dict(r) for r in conn.execute("SELECT * FROM essays ORDER BY id DESC LIMIT 50").fetchall()]
        fc_rows = {r["card_id"]: dict(r) for r in conn.execute("SELECT * FROM flashcard_state").fetchall()}
        att_cnt_row = conn.execute("SELECT COUNT(*) AS cnt FROM question_attempts").fetchone()
        attempts_cnt = att_cnt_row["cnt"] if isinstance(att_cnt_row, dict) else att_cnt_row[0]
        att_ok_row = conn.execute("SELECT COALESCE(SUM(is_correct), 0) AS ok_cnt FROM question_attempts").fetchone()
        attempts_ok = att_ok_row["ok_cnt"] if isinstance(att_ok_row, dict) else att_ok_row[0]
        settings = {r["key"]: r["value"] for r in conn.execute("SELECT * FROM settings").fetchall()}
        watched_map = {r["code"]: bool(r["watched"]) for r in conn.execute("SELECT * FROM watched_videos").fetchall()}
        listened_map = {r["code"]: bool(r["listened"]) for r in conn.execute("SELECT * FROM listened_podcasts").fetchall()}

    today_str = date.today().isoformat()
    all_cards = get_flashcards()
    due_today = sum(
        1
        for c in all_cards
        if c["id"] not in fc_rows or fc_rows[c["id"]]["due_date"] <= today_str
    )

    topics_joined = []
    for item in EDITAL_TOPICS:
        st = t_rows.get(item["c"], {})
        topics_joined.append({
            **item,
            "status": st.get("status", "Não Iniciado"),
            "theory_done": bool(st.get("theory_done", 0)),
            "rev_7d": bool(st.get("rev_7d", 0)),
            "rev_30d": bool(st.get("rev_30d", 0)),
            "questions_done": int(st.get("questions_done", 0)),
            "questions_correct": int(st.get("questions_correct", 0)),
        })

    weeks_joined = [{**wk, "done": w_rows.get(wk["w"], False)} for wk in WEEKS_PLAN]
    videos_joined = [
        {**v, "watched": watched_map.get(v["code"], False), "exists": _media_exists(v["path"])}
        for v in VIDEOAULAS_CATALOG
    ]
    podcasts_joined = [
        {**p, "listened": listened_map.get(p["code"], False), "exists": _media_exists(p["path"])}
        for p in PODCASTS_CATALOG
    ]

    return jsonify({
        "disciplines": DISCIPLINES_META,
        "topics": topics_joined,
        "weeks": weeks_joined,
        "videos_catalog": videos_joined,
        "podcasts_catalog": podcasts_joined,
        "logs": logs,
        "total_minutes": total_min,
        "errors": errors,
        "simulado_runs": sim_runs,
        "essays_history": essays,
        "essay_prompts": load_essay_prompts(),
        "docs": list_library_docs(),
        "media": _media_index(),
        "media_urls": MEDIA_MANIFEST,
        "auth_enabled": bool(_get_app_password()),
        "storage_backend": "postgres" if is_postgres() else "sqlite",
        "settings": settings,
        "counts": {
            "questions_total": len(get_questions()),
            "questions_answered": attempts_cnt,
            "questions_correct": attempts_ok,
            "flashcards_total": len(all_cards),
            "flashcards_due": due_today,
            "videos_total": len(videos_joined),
            "videos_watched": sum(1 for v in videos_joined if v["watched"]),
            "podcasts_total": len(podcasts_joined),
            "podcasts_listened": sum(1 for p in podcasts_joined if p["listened"]),
        },
    })


@app.route("/api/videos/<video_code>", methods=["PATCH"])
def api_toggle_video(video_code: str):
    data = request.get_json(force=True) or {}
    watched = 1 if data.get("watched") else 0
    now = datetime.now().isoformat(timespec="seconds") if watched else None
    with get_db() as conn:
        conn.execute(
            "INSERT INTO watched_videos (code, watched, watched_at) VALUES (?, ?, ?) ON CONFLICT(code) DO UPDATE SET watched = excluded.watched, watched_at = excluded.watched_at",
            (video_code, watched, now),
        )
        conn.commit()
    return jsonify({"code": video_code, "watched": bool(watched)})


@app.route("/api/podcasts/<podcast_code>", methods=["PATCH"])
def api_toggle_podcast(podcast_code: str):
    data = request.get_json(force=True) or {}
    listened = 1 if data.get("listened") else 0
    now = datetime.now().isoformat(timespec="seconds") if listened else None
    with get_db() as conn:
        conn.execute(
            "INSERT INTO listened_podcasts (code, listened, listened_at) VALUES (?, ?, ?) ON CONFLICT(code) DO UPDATE SET listened = excluded.listened, listened_at = excluded.listened_at",
            (podcast_code, listened, now),
        )
        conn.commit()
    return jsonify({"code": podcast_code, "listened": bool(listened)})


@app.route("/api/settings", methods=["PATCH"])
def api_update_settings():
    data = request.get_json(force=True) or {}
    allowed = {"route", "current_week", "daily_done_json"}
    with get_db() as conn:
        for k, v in data.items():
            if k in allowed:
                conn.execute(
                    "INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                    (k, str(v)),
                )
        conn.commit()
        settings = {r["key"]: r["value"] for r in conn.execute("SELECT * FROM settings").fetchall()}
    return jsonify(settings)


@app.route("/api/topics/<code>", methods=["PATCH"])
def api_update_topic(code: str):
    data = request.get_json(force=True) or {}
    allowed = {"status", "theory_done", "rev_7d", "rev_30d", "questions_done", "questions_correct"}
    updates = {k: v for k, v in data.items() if k in allowed}
    if not updates:
        return jsonify({"error": "No valid fields"}), 400
    for bkey in ("theory_done", "rev_7d", "rev_30d"):
        if bkey in updates:
            updates[bkey] = 1 if updates[bkey] else 0
    if "questions_done" in updates:
        updates["questions_done"] = max(0, int(updates["questions_done"]))
    if "questions_correct" in updates:
        updates["questions_correct"] = max(0, int(updates["questions_correct"]))
    updates["updated_at"] = datetime.now().isoformat(timespec="seconds")

    cols = ", ".join(f"{k} = ?" for k in updates)
    vals = list(updates.values()) + [code]
    with get_db() as conn:
        conn.execute(f"UPDATE topics SET {cols} WHERE code = ?", vals)
        row = conn.execute("SELECT * FROM topics WHERE code = ?", (code,)).fetchone()
        if not row:
            return jsonify({"error": "Topic not found"}), 404
        if row["questions_correct"] > row["questions_done"]:
            conn.execute("UPDATE topics SET questions_correct = questions_done WHERE code = ?", (code,))
            row = conn.execute("SELECT * FROM topics WHERE code = ?", (code,)).fetchone()
        conn.commit()
    return jsonify(dict(row))


@app.route("/api/weeks/<week_code>", methods=["PATCH"])
def api_update_week(week_code: str):
    data = request.get_json(force=True) or {}
    done = 1 if data.get("done") else 0
    with get_db() as conn:
        conn.execute("UPDATE weeks SET done = ? WHERE week_code = ?", (done, week_code))
        conn.commit()
    return jsonify({"week_code": week_code, "done": bool(done)})


@app.route("/api/logs", methods=["POST"])
def api_add_log():
    data = request.get_json(force=True) or {}
    disc = str(data.get("discipline", "Geral")).strip()
    act = str(data.get("activity_type", "Teoria")).strip()
    mins = max(1, min(600, int(data.get("minutes", 30))))
    notes = str(data.get("notes", "")).strip()
    dt = data.get("created_at") or date.today().strftime("%d/%m/%Y")
    with get_db() as conn:
        row = conn.insert_and_fetch(
            "study_logs",
            "INSERT INTO study_logs (created_at, discipline, activity_type, minutes, notes) VALUES (?, ?, ?, ?, ?)",
            (dt, disc, act, mins, notes),
        )
        conn.commit()
    return jsonify(row), 201


@app.route("/api/logs/<int:log_id>", methods=["DELETE"])
def api_del_log(log_id: int):
    with get_db() as conn:
        conn.execute("DELETE FROM study_logs WHERE id = ?", (log_id,))
        conn.commit()
    return jsonify({"deleted": log_id})


@app.route("/api/questions")
def api_questions():
    src = request.args.get("source", "ALL")
    disc = request.args.get("discipline", "ALL")
    search = request.args.get("q", "").strip().lower()

    with get_db() as conn:
        attempts = {
            r["question_id"]: dict(r)
            for r in conn.execute("SELECT * FROM question_attempts").fetchall()
        }

    items = []
    for q in get_questions():
        if src != "ALL" and q["source_group"] != src and q["source_file"] != src:
            continue
        if disc != "ALL" and q["discipline"] != disc:
            continue
        if search and search not in q["stem_text"].lower() and search not in q["topic"].lower():
            continue
        att = attempts.get(q["id"])
        items.append({**q, "user_attempt": att})
    return jsonify({"total": len(items), "questions": items})


@app.route("/api/questions/answer", methods=["POST"])
def api_answer_question():
    data = request.get_json(force=True) or {}
    qid = str(data.get("question_id", ""))
    selected = str(data.get("selected", "")).upper()
    qmap = {q["id"]: q for q in get_questions()}
    q = qmap.get(qid)
    if not q or selected not in "ABCDE":
        return jsonify({"error": "Invalid question or option"}), 400
    is_ok = 1 if selected == q["answer"] else 0
    now = datetime.now().isoformat(timespec="seconds")
    with get_db() as conn:
        conn.execute(
            """
            INSERT INTO question_attempts (question_id, selected, is_correct, answered_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(question_id) DO UPDATE SET
                selected = excluded.selected,
                is_correct = excluded.is_correct,
                answered_at = excluded.answered_at
            """,
            (qid, selected, is_ok, now),
        )
        conn.commit()
    return jsonify({"question_id": qid, "selected": selected, "correct_answer": q["answer"], "is_correct": bool(is_ok)})


@app.route("/api/questions/reset", methods=["POST"])
def api_reset_attempts():
    data = request.get_json(silent=True) or {}
    src = data.get("source", "ALL")
    with get_db() as conn:
        if src == "ALL":
            conn.execute("DELETE FROM question_attempts")
        else:
            ids = [(q["id"],) for q in get_questions() if q["source_group"] == src or q["source_file"] == src]
            conn.executemany("DELETE FROM question_attempts WHERE question_id = ?", ids)
        conn.commit()
    return jsonify({"ok": True})


@app.route("/api/simulados/submit", methods=["POST"])
def api_submit_simulado():
    data = request.get_json(force=True) or {}
    sim_name = str(data.get("sim_name", "Simulado FGV"))
    answers_map: dict[str, str] = data.get("answers", {})
    elapsed_min = int(data.get("elapsed_min", 0))

    qs = [q for q in get_questions() if q["source_group"] == sim_name]
    if not qs:
        return jsonify({"error": "Simulado not found"}), 404

    ger_codes = {"Língua Portuguesa", "Língua Inglesa", "Raciocínio Lógico Matemático", "Legislação e Ética"}
    ger_h = ger_t = esp_h = esp_t = 0
    breakdown: dict[str, dict[str, int]] = {}
    details = []

    for q in qs:
        d = q["discipline"]
        breakdown.setdefault(d, {"hits": 0, "total": 0})
        breakdown[d]["total"] += 1
        sel = str(answers_map.get(q["id"], "")).upper()
        ok = sel == q["answer"]
        if ok:
            breakdown[d]["hits"] += 1
        if d in ger_codes:
            ger_t += 1
            if ok:
                ger_h += 1
        else:
            esp_t += 1
            if ok:
                esp_h += 1
        details.append({"id": q["id"], "num": q["num"], "selected": sel, "answer": q["answer"], "is_correct": ok})

    # Official BCB cuts: 50% Gerais AND 50% Específicos
    passed = 1 if (ger_h >= (ger_t / 2) and esp_h >= (esp_t / 2)) else 0
    created = datetime.now().strftime("%d/%m/%Y %H:%M")
    with get_db() as conn:
        run = conn.insert_and_fetch(
            "simulado_runs",
            """
            INSERT INTO simulado_runs
            (created_at, sim_name, total_q, gerais_hits, gerais_total, espec_hits, espec_total, elapsed_min, passed, breakdown_json)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (created, sim_name, len(qs), ger_h, ger_t, esp_h, esp_t, elapsed_min, passed, json.dumps(breakdown, ensure_ascii=False)),
        )
        conn.commit()
    return jsonify({"run": run, "breakdown": breakdown, "details": details})


@app.route("/api/errors", methods=["GET", "POST"])
def api_errors():
    if request.method == "GET":
        with get_db() as conn:
            rows = [dict(r) for r in conn.execute("SELECT * FROM error_notebook ORDER BY id DESC").fetchall()]
        return jsonify({"errors": rows})

    data = request.get_json(force=True) or {}
    created = data.get("created_at") or date.today().strftime("%d/%m/%Y")
    disc = str(data.get("discipline", "")).strip()
    topic = str(data.get("topic", "")).strip()
    etype = str(data.get("error_type", "Conceito")).strip()
    mistake = str(data.get("mistake", "")).strip()
    rule = str(data.get("golden_rule", "")).strip()
    if not mistake or not rule:
        return jsonify({"error": "Preencha o erro e a regra de ouro."}), 400
    with get_db() as conn:
        row = conn.insert_and_fetch(
            "error_notebook",
            """
            INSERT INTO error_notebook (created_at, discipline, topic, error_type, mistake, golden_rule, reviewed)
            VALUES (?, ?, ?, ?, ?, ?, 0)
            """,
            (created, disc, topic, etype, mistake, rule),
        )
        conn.commit()
        _sync_error_md(conn)
    return jsonify(row), 201


@app.route("/api/errors/<int:err_id>", methods=["PATCH", "DELETE"])
def api_error_item(err_id: int):
    with get_db() as conn:
        if request.method == "DELETE":
            conn.execute("DELETE FROM error_notebook WHERE id = ?", (err_id,))
            conn.commit()
            _sync_error_md(conn)
            return jsonify({"deleted": err_id})
        data = request.get_json(force=True) or {}
        rev = 1 if data.get("reviewed") else 0
        conn.execute("UPDATE error_notebook SET reviewed = ? WHERE id = ?", (rev, err_id))
        conn.commit()
        _sync_error_md(conn)
        row = dict(conn.execute("SELECT * FROM error_notebook WHERE id = ?", (err_id,)).fetchone())
    return jsonify(row)


@app.route("/api/flashcards")
def api_flashcards():
    tag = request.args.get("tag", "ALL")
    only_due = request.args.get("due", "0") == "1"
    today_str = date.today().isoformat()

    with get_db() as conn:
        states = {r["card_id"]: dict(r) for r in conn.execute("SELECT * FROM flashcard_state").fetchall()}

    all_cards = get_flashcards()
    tags = sorted({c["tag"] for c in all_cards})
    tag_filter = set(t.strip() for t in tag.split(",") if t.strip()) if tag != "ALL" else None
    result = []
    for c in all_cards:
        if tag_filter and c["tag"] not in tag_filter:
            continue
        st = states.get(c["id"], {"reps": 0, "interval_days": 0, "ease": 2.5, "due_date": today_str, "lapses": 0, "last_reviewed": None})
        is_due = st["due_date"] <= today_str
        if only_due and not is_due:
            continue
        result.append({**c, **st, "is_due": is_due})
    return jsonify({"tags": tags, "cards": result, "total": len(all_cards)})


@app.route("/api/flashcards/review", methods=["POST"])
def api_review_flashcard():
    """Apply SM-2 spaced repetition grade: 1=Again, 2=Hard, 3=Good, 4=Easy."""
    data = request.get_json(force=True) or {}
    cid = str(data.get("card_id", ""))
    grade = int(data.get("grade", 3))
    if not cid or grade not in (1, 2, 3, 4):
        return jsonify({"error": "Invalid card_id or grade"}), 400

    today = date.today()
    with get_db() as conn:
        row = conn.execute("SELECT * FROM flashcard_state WHERE card_id = ?", (cid,)).fetchone()
        reps = row["reps"] if row else 0
        interval = row["interval_days"] if row else 0
        ease = row["ease"] if row else 2.5
        lapses = row["lapses"] if row else 0

        if grade == 1:
            reps = 0
            interval = 1
            lapses += 1
            ease = max(1.3, ease - 0.2)
        else:
            if reps == 0:
                interval = 1 if grade == 2 else (2 if grade == 3 else 4)
            elif reps == 1:
                interval = 3 if grade == 2 else (6 if grade == 3 else 8)
            else:
                mult = 0.85 if grade == 2 else (1.0 if grade == 3 else 1.3)
                interval = max(1, round(interval * ease * mult))
            reps += 1
            q_val = {2: 3, 3: 4, 4: 5}[grade]
            ease = max(1.3, ease + (0.1 - (5 - q_val) * (0.08 + (5 - q_val) * 0.02)))

        due = (today + timedelta(days=interval)).isoformat()
        now_str = today.isoformat()
        conn.execute(
            """
            INSERT INTO flashcard_state (card_id, reps, interval_days, ease, due_date, lapses, last_reviewed)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(card_id) DO UPDATE SET
                reps = excluded.reps,
                interval_days = excluded.interval_days,
                ease = excluded.ease,
                due_date = excluded.due_date,
                lapses = excluded.lapses,
                last_reviewed = excluded.last_reviewed
            """,
            (cid, reps, interval, round(ease, 2), due, lapses, now_str),
        )
        conn.commit()
    return jsonify({"card_id": cid, "reps": reps, "interval_days": interval, "ease": round(ease, 2), "due_date": due})


@app.route("/api/docs/<path:doc_id>")
def api_get_doc(doc_id: str):
    doc = render_doc_html(doc_id)
    if not doc:
        abort(404)
    return jsonify(doc)


@app.route("/api/docs/search")
def api_search_docs():
    query = request.args.get("q", "").strip().lower()
    if len(query) < 2:
        return jsonify({"matches": []})
    matches = []
    for d in list_library_docs():
        p = BASE_DIR / d["id"]
        lines = p.read_text(encoding="utf-8").splitlines()
        hits = []
        for idx, line in enumerate(lines, 1):
            if query in line.lower():
                hits.append({"line": idx, "snippet": line.strip()[:160]})
                if len(hits) >= 4:
                    break
        if hits:
            matches.append({**d, "hits": hits})
    return jsonify({"matches": matches})


@app.route("/api/essays", methods=["GET", "POST"])
def api_essays():
    if request.method == "GET":
        with get_db() as conn:
            rows = [dict(r) for r in conn.execute("SELECT * FROM essays ORDER BY id DESC").fetchall()]
        return jsonify({"prompts": load_essay_prompts(), "history": rows})

    data = request.get_json(force=True) or {}
    pid = str(data.get("prompt_id", "livre"))
    title = str(data.get("title", "Treino Discursivo")).strip()
    content = str(data.get("content", ""))
    lines_est = int(data.get("lines_est", 0))
    score = float(data.get("score", 0.0))
    rubric = json.dumps(data.get("rubric", {}), ensure_ascii=False)
    created = datetime.now().strftime("%d/%m/%Y %H:%M")
    with get_db() as conn:
        row = conn.insert_and_fetch(
            "essays",
            """
            INSERT INTO essays (created_at, prompt_id, title, content, lines_est, score, rubric_json)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (created, pid, title, content, lines_est, score, rubric),
        )
        conn.commit()
    return jsonify(row), 201


@app.route("/api/essays/<int:essay_id>", methods=["DELETE"])
def api_del_essay(essay_id: int):
    with get_db() as conn:
        conn.execute("DELETE FROM essays WHERE id = ?", (essay_id,))
        conn.commit()
    return jsonify({"deleted": essay_id})


@app.route("/api/backup/export")
def api_export():
    with get_db() as conn:
        payload = {
            "exported_at": datetime.now().isoformat(),
            "topics": [dict(r) for r in conn.execute("SELECT * FROM topics").fetchall()],
            "weeks": [dict(r) for r in conn.execute("SELECT * FROM weeks").fetchall()],
            "study_logs": [dict(r) for r in conn.execute("SELECT * FROM study_logs").fetchall()],
            "error_notebook": [dict(r) for r in conn.execute("SELECT * FROM error_notebook").fetchall()],
            "flashcard_state": [dict(r) for r in conn.execute("SELECT * FROM flashcard_state").fetchall()],
            "question_attempts": [dict(r) for r in conn.execute("SELECT * FROM question_attempts").fetchall()],
            "simulado_runs": [dict(r) for r in conn.execute("SELECT * FROM simulado_runs").fetchall()],
            "essays": [dict(r) for r in conn.execute("SELECT * FROM essays").fetchall()],
            "watched_videos": [dict(r) for r in conn.execute("SELECT * FROM watched_videos").fetchall()],
            "listened_podcasts": [dict(r) for r in conn.execute("SELECT * FROM listened_podcasts").fetchall()],
            "settings": [dict(r) for r in conn.execute("SELECT * FROM settings").fetchall()],
        }
    return jsonify(payload)


@app.route("/api/backup/import", methods=["POST"])
def api_import():
    data = request.get_json(force=True) or {}
    if "topics" not in data:
        return jsonify({"error": "Invalid backup JSON"}), 400
    with get_db() as conn:
        conn.executemany(
            """
            UPDATE topics SET status=?, theory_done=?, rev_7d=?, rev_30d=?, questions_done=?, questions_correct=?, updated_at=?
            WHERE code=?
            """,
            [(t["status"], t["theory_done"], t["rev_7d"], t["rev_30d"], t["questions_done"], t["questions_correct"], t.get("updated_at"), t["code"]) for t in data.get("topics", [])],
        )
        conn.executemany(
            "UPDATE weeks SET done=? WHERE week_code=?",
            [(w["done"], w["week_code"]) for w in data.get("weeks", [])],
        )
        if "study_logs" in data:
            conn.execute("DELETE FROM study_logs")
            conn.executemany(
                "INSERT INTO study_logs (created_at, discipline, activity_type, minutes, notes) VALUES (?, ?, ?, ?, ?)",
                [(l["created_at"], l["discipline"], l["activity_type"], l["minutes"], l.get("notes", "")) for l in data["study_logs"]],
            )
        if "error_notebook" in data:
            conn.execute("DELETE FROM error_notebook")
            conn.executemany(
                "INSERT INTO error_notebook (created_at, discipline, topic, error_type, mistake, golden_rule, reviewed) VALUES (?, ?, ?, ?, ?, ?, ?)",
                [(e["created_at"], e["discipline"], e["topic"], e["error_type"], e["mistake"], e["golden_rule"], e.get("reviewed", 0)) for e in data["error_notebook"]],
            )
            _sync_error_md(conn)
        if "flashcard_state" in data:
            conn.execute("DELETE FROM flashcard_state")
            conn.executemany(
                "INSERT INTO flashcard_state (card_id, reps, interval_days, ease, due_date, lapses, last_reviewed) VALUES (?, ?, ?, ?, ?, ?, ?)",
                [(f["card_id"], f["reps"], f["interval_days"], f["ease"], f["due_date"], f["lapses"], f.get("last_reviewed")) for f in data["flashcard_state"]],
            )
        if "question_attempts" in data:
            conn.execute("DELETE FROM question_attempts")
            conn.executemany(
                "INSERT INTO question_attempts (question_id, selected, is_correct, answered_at) VALUES (?, ?, ?, ?)",
                [(q["question_id"], q["selected"], q["is_correct"], q["answered_at"]) for q in data["question_attempts"]],
            )
        if "simulado_runs" in data:
            conn.execute("DELETE FROM simulado_runs")
            conn.executemany(
                "INSERT INTO simulado_runs (created_at, sim_name, total_q, gerais_hits, gerais_total, espec_hits, espec_total, elapsed_min, passed, breakdown_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                [(s["created_at"], s["sim_name"], s["total_q"], s["gerais_hits"], s["gerais_total"], s["espec_hits"], s["espec_total"], s["elapsed_min"], s["passed"], s["breakdown_json"]) for s in data["simulado_runs"]],
            )
        if "essays" in data:
            conn.execute("DELETE FROM essays")
            conn.executemany(
                "INSERT INTO essays (created_at, prompt_id, title, content, lines_est, score, rubric_json) VALUES (?, ?, ?, ?, ?, ?, ?)",
                [(es["created_at"], es["prompt_id"], es["title"], es["content"], es["lines_est"], es["score"], es["rubric_json"]) for es in data["essays"]],
            )
        conn.executemany(
            "INSERT INTO watched_videos (code, watched, watched_at) VALUES (?, ?, ?) ON CONFLICT(code) DO UPDATE SET watched = excluded.watched, watched_at = excluded.watched_at",
            [(wv["code"], wv["watched"], wv.get("watched_at")) for wv in data.get("watched_videos", [])],
        )
        conn.executemany(
            "INSERT INTO listened_podcasts (code, listened, listened_at) VALUES (?, ?, ?) ON CONFLICT(code) DO UPDATE SET listened = excluded.listened, listened_at = excluded.listened_at",
            [(lp["code"], lp["listened"], lp.get("listened_at")) for lp in data.get("listened_podcasts", [])],
        )
        conn.executemany(
            "INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            [(st["key"], st["value"]) for st in data.get("settings", [])],
        )
        conn.commit()
    return jsonify({"ok": True})


@app.route("/media/<path:filename>")
def serve_media(filename: str):
    clean_rel = filename.lstrip("/")
    target = (BASE_DIR / clean_rel).resolve()
    if not str(target).startswith(str(BASE_DIR.resolve())):
        abort(404)
    allowed_ext = {".mp4", ".mp3", ".pdf", ".html"}
    if target.suffix.lower() not in allowed_ext:
        abort(403)
    if target.exists():
        return send_from_directory(str(target.parent), target.name, conditional=True)
    if clean_rel in MEDIA_MANIFEST:
        return redirect(MEDIA_MANIFEST[clean_rel], code=302)
    abort(404)


if __name__ == "__main__":
    ensure_db()
    port = int(os.environ.get("BCB_PORT", "5050"))
    host = os.environ.get("BCB_HOST", "127.0.0.1")
    print(f"Sistema de Estudos BCB 2026 rodando em http://{host}:{port}")
    app.run(host=host, port=port, debug=False)
