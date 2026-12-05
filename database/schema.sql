-- LearnVerse tables (MySQL syntax).
-- You do NOT need to run this: the Java backend creates/updates these tables
-- automatically on startup (spring.jpa.hibernate.ddl-auto=update).
-- It's here so you can see exactly what gets stored in your database.

CREATE DATABASE IF NOT EXISTS learnverse CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE learnverse;

-- The notebooks (loaded from backend/src/main/resources/books/*.json)
CREATE TABLE IF NOT EXISTS books (
  id         BIGINT AUTO_INCREMENT PRIMARY KEY,
  slug       VARCHAR(50)  NOT NULL UNIQUE,   -- java, database, react
  title      VARCHAR(100) NOT NULL,
  subtitle   VARCHAR(200),
  color      VARCHAR(20),
  accent     VARCHAR(20),
  icon       VARCHAR(20),
  language   VARCHAR(20),
  sort_order INT NOT NULL
);

-- One row per page / concept
CREATE TABLE IF NOT EXISTS pages (
  id          BIGINT AUTO_INCREMENT PRIMARY KEY,
  book_id     BIGINT NOT NULL,
  page_number INT    NOT NULL,
  title       VARCHAR(150) NOT NULL,
  version     VARCHAR(60),
  concept     VARCHAR(1000),
  flow        VARCHAR(500),     -- visual steps joined with " | "
  language    VARCHAR(20),
  code        VARCHAR(4000),
  output      VARCHAR(3000),
  output_type VARCHAR(20),      -- terminal | browser
  page_level  VARCHAR(20),      -- basic (guests) | advanced (logged in) | expert (approved users)
  refs        VARCHAR(2000),    -- "learn more" links, JSON: [{"title":..,"url":..}]
  UNIQUE (book_id, page_number),
  FOREIGN KEY (book_id) REFERENCES books(id)
);

-- Learners
CREATE TABLE IF NOT EXISTS app_users (
  id            BIGINT AUTO_INCREMENT PRIMARY KEY,
  username      VARCHAR(40)  NOT NULL UNIQUE,
  password_hash VARCHAR(100) NOT NULL,
  salt          VARCHAR(40)  NOT NULL,
  token         VARCHAR(64)  UNIQUE,
  created_at    TIMESTAMP(6),
  role          VARCHAR(20),  -- ADMIN for usernames listed in ADMIN_USERNAMES
  expert_access BIT           -- 1 once an admin approved Expert access
);

-- Requests for Expert access, approved or rejected on the Admin page
CREATE TABLE IF NOT EXISTS access_requests (
  id          BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id     BIGINT NOT NULL,
  message     VARCHAR(500),
  status      VARCHAR(20) NOT NULL,   -- PENDING | APPROVED | REJECTED
  admin_note  VARCHAR(500),
  created_at  TIMESTAMP(6),
  decided_at  TIMESTAMP(6),
  decided_by  VARCHAR(40),
  FOREIGN KEY (user_id) REFERENCES app_users(id)
);

-- The checkpoint: where each user is in each book
CREATE TABLE IF NOT EXISTS progress (
  id              BIGINT AUTO_INCREMENT PRIMARY KEY,
  user_id         BIGINT NOT NULL,
  book_id         BIGINT NOT NULL,
  current_page    INT    NOT NULL,        -- 0-based page the user is on
  completed_pages VARCHAR(1000),          -- e.g. "0,1,2,5"
  updated_at      TIMESTAMP(6),
  UNIQUE (user_id, book_id),
  FOREIGN KEY (user_id) REFERENCES app_users(id),
  FOREIGN KEY (book_id) REFERENCES books(id)
);

-- Handy query: everyone's progress
-- SELECT u.username, b.title, p.current_page + 1 AS on_page, p.completed_pages, p.updated_at
-- FROM progress p JOIN app_users u ON u.id = p.user_id JOIN books b ON b.id = p.book_id;
