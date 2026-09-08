-- Chạy tự động khi container Postgres khởi tạo lần đầu (xem docker-compose.yml).
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS unaccent;
