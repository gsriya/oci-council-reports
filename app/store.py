import os
import sqlite3

DB = os.environ.get("REPORTS_DB", "reports.db")


def conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    c.execute("""create table if not exists reports (
        id integer primary key, text text, ward text, category text, department text,
        priority text, needs_review integer, created text default current_timestamp)""")
    return c


def add(text, ward, r):
    with conn() as c:
        cur = c.execute("insert into reports (text, ward, category, department, priority, needs_review) values (?,?,?,?,?,?)",
                        (text, ward, r["category"], r["department"], r["priority"], int(r["needs_review"])))
        return cur.lastrowid


def all_reports():
    with conn() as c:
        return [dict(x) for x in c.execute("select * from reports order by priority = 'urgent' desc, id desc")]


def hotspots(limit=5):
    with conn() as c:
        q = """select ward, category, count(*) n, sum(priority = 'urgent') urgent
               from reports group by ward, category order by n desc, urgent desc limit ?"""
        return [dict(x) for x in c.execute(q, (limit,))]
