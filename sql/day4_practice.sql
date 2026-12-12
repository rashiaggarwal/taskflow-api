CREATE TABLE tasks (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description TEXT,
    priority INTEGER NOT NULL DEFAULT 1 CHECK (priority BETWEEN 1 AND 5),
    done BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

INSERT INTO tasks (title, priority) VALUES ('Learn FastAPI', 3);
INSERT INTO tasks (title, priority, done) VALUES ('Write notes', 1, TRUE);
INSERT INTO tasks (title, description, priority) VALUES ('Push to GitHub', 'Day 1 repo', 2);
INSERT INTO tasks (title, priority) VALUES ('Study SQL', 4), ('Install Docker', 2);

SELECT * FROM tasks;
SELECT title, priority FROM tasks;
SELECT * FROM tasks WHERE done = FALSE;
SELECT * FROM tasks WHERE priority >= 3 AND done = FALSE;
SELECT * FROM tasks ORDER BY priority DESC;
SELECT * FROM tasks WHERE title ILIKE '%sql%';
SELECT * FROM tasks ORDER BY created_at DESC LIMIT 2;

SELECT COUNT(*) FROM tasks;
SELECT done, COUNT(*) FROM tasks GROUP BY done;

UPDATE tasks SET done = TRUE WHERE id = 1;
DELETE FROM tasks WHERE id = 5;

INSERT INTO tasks (title, priority) VALUES ('Bad', 9);
INSERT INTO tasks (priority) VALUES (2);
INSERT INTO tasks (title) VALUES ('This title is fine') , (NULL);