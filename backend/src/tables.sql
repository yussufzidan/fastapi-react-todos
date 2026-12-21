DROP TABLE IF EXISTS todos;

CREATE TABLE IF NOT EXISTS todos (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    title text not null,
    description text not null,
    status int not null default 0
);
