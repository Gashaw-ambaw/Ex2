"""Hebrew labels of the words that are stored in English (status, source, flag, check result), for the pages, and the file status symbols.
The database, the checks and the CSV export keep the English words."""

LABELS = {
    # Attendance marks: status, source and flag kinds.
    "normal": "תקין",
    "unverified": "לא מאומת",
    "self": "סריקה",
    "manual": "ידני",
    "new_device": "מכשיר חדש",
    "relinked": "מכשיר שוחלף",
    "device_reuse": "מכשיר שסימן גם אחרים",
    "location": "מיקום",
    # Repo check: file status, link result and repo flag.
    "ok": "תקין",
    "too short": "קצר מדי",
    "too long": "ארוך מדי",
    "missing": "חסר",
    "broken": "קישור שבור",
    "cannot verify": "לא ניתן לאמת",
    "not checked": "לא נבדק",
    "private or not found": "פרטי או לא נמצא",
    "not checked: GitHub limit, run again in about an hour": "לא נבדק: מגבלת GitHub. יש להריץ שוב בעוד כשעה",
    "no README": "אין README",
}


# The colour class and the symbol of a status, the same on /check and /repos. The shapes differ, not only colours.
MARKS = {"ok": ("ok", "✓"), "too long": ("warn", "▲"), "too short": ("warn", "▼"),
         "missing": ("bad", "✗"), "broken": ("bad", "✗")}


def mark(status):
    """(colour class, symbol) of a file status or a link result; "!" for an unverified link."""
    return MARKS.get(status, ("warn", "!"))


def label(word):
    """The Hebrew label of a stored word; any other text as it is."""
    return LABELS.get(word, word)
