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
    (4, 'Chris', 'Denk', 22222);


INSERT OR IGNORE INTO logins (id, user_id, time, logged_in)
VALUES
    -- Montag, 02.06.2026
    (1,  1, '2026-06-02 08:02:11', 1),
    (2,  1, '2026-06-02 16:48:35', 0),
    (3,  2, '2026-06-02 08:15:47', 1),
    (4,  2, '2026-06-02 17:05:22', 0),
    (5,  3, '2026-06-02 07:55:03', 1),
    (6,  3, '2026-06-02 16:30:18', 0),
    (7,  4, '2026-06-02 09:10:59', 1),
    (8,  4, '2026-06-02 18:00:41', 0),

    -- Dienstag, 03.06.2026
    (9,  1, '2026-06-03 08:05:27', 1),
    (10, 1, '2026-06-03 17:12:09', 0),
    (11, 2, '2026-06-03 08:20:14', 1),
    (12, 2, '2026-06-03 16:55:33', 0),
    (13, 3, '2026-06-03 08:01:45', 1),
    (14, 3, '2026-06-03 16:40:50', 0),
    -- Chris Denk war krank (kein Login)

    -- Mittwoch, 04.06.2026
    (15, 1, '2026-06-04 07:58:38', 1),
    (16, 1, '2026-06-04 16:30:12', 0),
    (17, 2, '2026-06-04 08:33:21', 1),
    (18, 2, '2026-06-04 17:20:44', 0),
    (19, 3, '2026-06-04 08:09:55', 1),
    (20, 3, '2026-06-04 16:50:27', 0),
    (21, 4, '2026-06-04 09:02:16', 1),
    (22, 4, '2026-06-04 17:45:38', 0),

    (23, 1, '2026-06-05 08:11:04', 1),
    (24, 2, '2026-06-05 08:25:49', 1),
    (25, 3, '2026-06-05 07:50:22', 1),
    (26, 3, '2026-06-05 12:15:00', 0),
    (27, 4, '2026-06-05 09:05:33', 1);
