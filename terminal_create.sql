CREATE TABLE IF NOT EXISTS chip (
    uid INTEGER PRIMARY KEY
);

CREATE TABLE IF NOT EXISTS mitarbeiter (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    uid INTEGER,
    FOREIGN KEY (uid) REFERENCES chip(uid)
);

CREATE TABLE IF NOT EXISTS logins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    time DATETIME,
    logged_in BOOLEAN,
    FOREIGN KEY (user_id) REFERENCES mitarbeiter(id)
);

INSERT OR IGNORE INTO chip (uid)
VALUES
    (12345),
    (54321),
    (11111),
    (22222);

INSERT OR IGNORE INTO mitarbeiter (id, first_name, last_name, uid)
VALUES
    (1, 'Alex', 'Pieper', 12345),
    (2, 'Valdis', 'Wunder', 54321),
    (3, 'Jannik', 'Jalpts', 11111),
    (4, 'Christ', 'Denk', 22222);