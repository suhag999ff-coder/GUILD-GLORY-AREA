import json, os
from pathlib import Path

SEED = Path(__file__).resolve().parent.parent / "data" / "accounts.seed.json"

def load_accounts():
    if SEED.exists():
        return json.loads(SEED.read_text(encoding="utf-8"))
    return []

def add_account(acc: dict):
    # TODO: Vercel-এ persist করতে DB ব্যবহার করুন (Supabase / Vercel KV / MongoDB)
    raise RuntimeError("Use a database for persistence on Vercel")