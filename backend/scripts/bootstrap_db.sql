-- Tạo role + database + extension cho NutriMatch (idempotent).
-- Chạy với superuser:
--   psql -U postgres -h localhost -f scripts/bootstrap_db.sql
-- (bỏ qua nếu dùng docker compose — container tự lo phần này)

SELECT 'CREATE ROLE nutrimatch LOGIN PASSWORD ''nutrimatch'''
WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'nutrimatch')\gexec

SELECT 'CREATE DATABASE nutrimatch OWNER nutrimatch'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'nutrimatch')\gexec

\connect nutrimatch

CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS unaccent;
GRANT ALL ON SCHEMA public TO nutrimatch;
