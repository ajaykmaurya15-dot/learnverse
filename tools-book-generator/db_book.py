P = []
def page(title, version, concept, flow, code, output, out_type="terminal", language="sql",
         level=None, refs=None):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type, language=language,
                  level=level, refs=refs or []))

page("What is a Database?", "Basics",
 "A database stores data in tables: rows are records, columns are fields. SQL is the language to talk to it.",
 ["App", "SQL query", "Database", "Rows back"],
 """
-- Your first query
SELECT 'Hello, Database!' AS greeting;
""", """
mysql> SELECT 'Hello, Database!' AS greeting;
+------------------+
| greeting         |
+------------------+
| Hello, Database! |
+------------------+
1 row in set (0.00 sec)
""", level="basic",
 refs=[dict(title="W3Schools: SQL Intro", url="https://www.w3schools.com/sql/sql_intro.asp"),
      dict(title="MySQL 8.4 Tutorial", url="https://dev.mysql.com/doc/refman/8.4/en/tutorial.html")])

page("CREATE TABLE", "DDL",
 "CREATE TABLE defines the shape of your data: column names, types and rules.",
 ["Table", "Columns", "Types", "Constraints"],
 """
CREATE TABLE students (
    id      INT PRIMARY KEY AUTO_INCREMENT,
    name    VARCHAR(50) NOT NULL,
    city    VARCHAR(30),
    marks   INT DEFAULT 0
);

DESCRIBE students;
""", """
Query OK, 0 rows affected (0.02 sec)

+-------+-------------+------+-----+---------+----------------+
| Field | Type        | Null | Key | Default | Extra          |
+-------+-------------+------+-----+---------+----------------+
| id    | int         | NO   | PRI | NULL    | auto_increment |
| name  | varchar(50) | NO   |     | NULL    |                |
| city  | varchar(30) | YES  |     | NULL    |                |
| marks | int         | YES  |     | 0       |                |
+-------+-------------+------+-----+---------+----------------+
""", level="basic",
 refs=[dict(title="W3Schools: CREATE TABLE", url="https://www.w3schools.com/sql/sql_create_table.asp"),
      dict(title="MySQL 8.4: CREATE TABLE", url="https://dev.mysql.com/doc/refman/8.4/en/create-table.html")])

page("INSERT", "DML",
 "INSERT adds new rows to a table.",
 ["VALUES", "→ new row", "→ table"],
 """
INSERT INTO students (name, city, marks) VALUES
  ('Ajay',  'Mumbai', 88),
  ('Neha',  'Pune',   92),
  ('Ravi',  'Mumbai', 67),
  ('Sara',  'Delhi',  75);
""", """
Query OK, 4 rows affected (0.01 sec)
Records: 4  Duplicates: 0  Warnings: 0
""", level="basic",
 refs=[dict(title="W3Schools: INSERT INTO", url="https://www.w3schools.com/sql/sql_insert.asp"),
      dict(title="MySQL 8.4: INSERT", url="https://dev.mysql.com/doc/refman/8.4/en/insert.html")])

page("SELECT", "DQL",
 "SELECT reads data. * means all columns; or list only the columns you want.",
 ["FROM table", "pick columns", "result set"],
 """
SELECT name, marks FROM students;
""", """
+------+-------+
| name | marks |
+------+-------+
| Ajay |    88 |
| Neha |    92 |
| Ravi |    67 |
| Sara |    75 |
+------+-------+
4 rows in set (0.00 sec)
""", level="basic",
 refs=[dict(title="W3Schools: SELECT", url="https://www.w3schools.com/sql/sql_select.asp"),
      dict(title="MySQL 8.4: SELECT", url="https://dev.mysql.com/doc/refman/8.4/en/select.html")])

page("WHERE — Filtering", "DQL",
 "WHERE keeps only rows that match a condition. Combine with AND / OR, LIKE, IN, BETWEEN.",
 ["all rows", "WHERE filter", "matching rows"],
 """
SELECT name, city, marks
FROM students
WHERE city = 'Mumbai' AND marks > 70;
""", """
+------+--------+-------+
| name | city   | marks |
+------+--------+-------+
| Ajay | Mumbai |    88 |
+------+--------+-------+
1 row in set (0.00 sec)
""", level="basic",
 refs=[dict(title="W3Schools: WHERE", url="https://www.w3schools.com/sql/sql_where.asp"),
      dict(title="PostgreSQL tutorial: Querying a Table", url="https://www.postgresql.org/docs/current/tutorial-select.html")])

page("ORDER BY & LIMIT", "DQL",
 "ORDER BY sorts results; LIMIT keeps only the first N — great for leaderboards.",
 ["rows", "sort DESC", "take top 3"],
 """
SELECT name, marks
FROM students
ORDER BY marks DESC
LIMIT 3;
""", """
+------+-------+
| name | marks |
+------+-------+
| Neha |    92 |
| Ajay |    88 |
| Sara |    75 |
+------+-------+
3 rows in set (0.00 sec)
""", level="basic",
 refs=[dict(title="W3Schools: ORDER BY", url="https://www.w3schools.com/sql/sql_orderby.asp"),
      dict(title="MySQL 8.4: SELECT (ORDER BY, LIMIT)", url="https://dev.mysql.com/doc/refman/8.4/en/select.html")])

page("UPDATE & DELETE", "DML",
 "UPDATE changes existing rows; DELETE removes them. Always use WHERE, or every row is affected!",
 ["find rows (WHERE)", "change / remove", "commit"],
 """
UPDATE students SET marks = marks + 5 WHERE name = 'Ravi';
DELETE FROM students WHERE city = 'Delhi';
SELECT * FROM students;
""", """
Query OK, 1 row affected (0.01 sec)
Query OK, 1 row affected (0.00 sec)
+----+------+--------+-------+
| id | name | city   | marks |
+----+------+--------+-------+
|  1 | Ajay | Mumbai |    88 |
|  2 | Neha | Pune   |    92 |
|  3 | Ravi | Mumbai |    72 |
+----+------+--------+-------+
""", level="basic",
 refs=[dict(title="W3Schools: UPDATE", url="https://www.w3schools.com/sql/sql_update.asp"),
      dict(title="W3Schools: DELETE", url="https://www.w3schools.com/sql/sql_delete.asp"),
      dict(title="MySQL 8.4: UPDATE", url="https://dev.mysql.com/doc/refman/8.4/en/update.html")])

page("Aggregate Functions", "DQL",
 "COUNT, SUM, AVG, MIN, MAX squeeze many rows into one answer.",
 ["many rows", "AGG()", "one value"],
 """
SELECT COUNT(*)   AS students,
       AVG(marks) AS average,
       MAX(marks) AS topper
FROM students;
""", """
+----------+---------+--------+
| students | average | topper |
+----------+---------+--------+
|        3 | 84.0000 |     92 |
+----------+---------+--------+
""", level="basic",
 refs=[dict(title="W3Schools: Aggregate Functions", url="https://www.w3schools.com/sql/sql_aggregate_functions.asp"),
      dict(title="MySQL 8.4: Aggregate Functions", url="https://dev.mysql.com/doc/refman/8.4/en/aggregate-functions.html")])

page("GROUP BY & HAVING", "DQL",
 "GROUP BY makes buckets of rows; HAVING filters the buckets (WHERE filters rows).",
 ["rows", "group by city", "aggregate each", "HAVING"],
 """
SELECT city, COUNT(*) AS total, AVG(marks) AS avg_marks
FROM students
GROUP BY city
HAVING COUNT(*) >= 1
ORDER BY avg_marks DESC;
""", """
+--------+-------+-----------+
| city   | total | avg_marks |
+--------+-------+-----------+
| Pune   |     1 |   92.0000 |
| Mumbai |     2 |   80.0000 |
+--------+-------+-----------+
""", level="basic",
 refs=[dict(title="W3Schools: GROUP BY", url="https://www.w3schools.com/sql/sql_groupby.asp"),
      dict(title="W3Schools: HAVING", url="https://www.w3schools.com/sql/sql_having.asp"),
      dict(title="PostgreSQL tutorial: Aggregates", url="https://www.postgresql.org/docs/current/tutorial-agg.html")])

page("Primary & Foreign Keys", "Relations",
 "A primary key uniquely identifies a row. A foreign key links a row to another table.",
 ["students.id (PK)", "◀── links ──", "enrollments.student_id (FK)"],
 """
CREATE TABLE courses (
    id    INT PRIMARY KEY,
    title VARCHAR(50)
);
CREATE TABLE enrollments (
    student_id INT,
    course_id  INT,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id)  REFERENCES courses(id)
);
INSERT INTO courses VALUES
  (1,'Java'), (2,'SQL'), (3,'React');
INSERT INTO enrollments VALUES (1,1), (1,3), (2,2), (3,1);
""", """
Query OK, 0 rows affected (0.03 sec)
Query OK, 0 rows affected (0.04 sec)
Query OK, 3 rows affected (0.01 sec)
Query OK, 4 rows affected (0.01 sec)
""", level="advanced",
 refs=[dict(title="W3Schools: FOREIGN KEY", url="https://www.w3schools.com/sql/sql_foreignkey.asp"),
      dict(title="MySQL 8.4: FOREIGN KEY Constraints", url="https://dev.mysql.com/doc/refman/8.4/en/create-table-foreign-keys.html")])

page("INNER JOIN", "Relations",
 "JOIN glues tables together on matching keys. INNER JOIN keeps only rows that match on both sides.",
 ["students", "⋈ enrollments", "⋈ courses", "combined rows"],
 """
SELECT s.name, c.title
FROM students s
JOIN enrollments e ON e.student_id = s.id
JOIN courses c     ON c.id = e.course_id
ORDER BY s.name;
""", """
+------+-------+
| name | title |
+------+-------+
| Ajay | Java  |
| Ajay | React |
| Neha | SQL   |
| Ravi | Java  |
+------+-------+
""", level="advanced",
 refs=[dict(title="W3Schools: INNER JOIN", url="https://www.w3schools.com/sql/sql_join_inner.asp"),
      dict(title="MySQL 8.4: JOIN Clause", url="https://dev.mysql.com/doc/refman/8.4/en/join.html")])

page("LEFT JOIN", "Relations",
 "LEFT JOIN keeps every row from the left table, even with no match (missing side is NULL).",
 ["all courses", "+ matches", "NULL if none"],
 """
SELECT c.title, COUNT(e.student_id) AS learners
FROM courses c
LEFT JOIN enrollments e ON e.course_id = c.id
GROUP BY c.title;
""", """
+-------+----------+
| title | learners |
+-------+----------+
| Java  |        2 |
| SQL   |        1 |
| React |        1 |
+-------+----------+
""", level="advanced",
 refs=[dict(title="W3Schools: LEFT JOIN", url="https://www.w3schools.com/sql/sql_join_left.asp"),
      dict(title="PostgreSQL tutorial: Joins", url="https://www.postgresql.org/docs/current/tutorial-join.html")])

page("Subqueries", "DQL",
 "A query inside a query: the inner one answers first, the outer one uses that answer.",
 ["inner: AVG(marks)", "→ 84", "outer: marks > 84"],
 """
SELECT name, marks
FROM students
WHERE marks > (SELECT AVG(marks) FROM students);
""", """
+------+-------+
| name | marks |
+------+-------+
| Ajay |    88 |
| Neha |    92 |
+------+-------+
""", level="advanced",
 refs=[dict(title="W3Schools: ANY and ALL", url="https://www.w3schools.com/sql/sql_any_all.asp"),
      dict(title="MySQL 8.4: Subqueries", url="https://dev.mysql.com/doc/refman/8.4/en/subqueries.html")])

page("Indexes", "Performance",
 "An index is like a book's index: the database jumps straight to rows instead of scanning all of them.",
 ["Full scan 🐢", "CREATE INDEX", "Index lookup 🚀"],
 """
CREATE INDEX idx_students_city ON students(city);

EXPLAIN SELECT * FROM students WHERE city = 'Mumbai';
""", """
+----+-------------+----------+------+-------------------+------+
| id | select_type | table    | type | key               | rows |
+----+-------------+----------+------+-------------------+------+
|  1 | SIMPLE      | students | ref  | idx_students_city |    2 |
+----+-------------+----------+------+-------------------+------+
""", level="advanced",
 refs=[dict(title="Use The Index, Luke: Anatomy of an Index", url="https://use-the-index-luke.com/sql/anatomy"),
      dict(title="MySQL 8.4: How MySQL Uses Indexes", url="https://dev.mysql.com/doc/refman/8.4/en/mysql-indexes.html"),
      dict(title="MySQL 8.4: CREATE INDEX", url="https://dev.mysql.com/doc/refman/8.4/en/create-index.html")])

page("Transactions (ACID)", "Reliability",
 "A transaction is all-or-nothing. COMMIT saves every step; ROLLBACK undoes them all.",
 ["BEGIN", "step 1", "step 2", "COMMIT ✅ / ROLLBACK ↩"],
 """
CREATE TABLE wallet (name VARCHAR(20), balance INT);
INSERT INTO wallet VALUES ('Ajay', 500), ('Neha', 100);

START TRANSACTION;
UPDATE wallet SET balance = balance - 200
WHERE name = 'Ajay';
UPDATE wallet SET balance = balance + 200
WHERE name = 'Neha';
COMMIT;

SELECT * FROM wallet;
""", """
+------+---------+
| name | balance |
+------+---------+
| Ajay |     300 |
| Neha |     300 |
+------+---------+
""", level="advanced",
 refs=[dict(title="PostgreSQL tutorial: Transactions", url="https://www.postgresql.org/docs/current/tutorial-transactions.html"),
      dict(title="MySQL 8.4: START TRANSACTION, COMMIT, ROLLBACK", url="https://dev.mysql.com/doc/refman/8.4/en/commit.html")])

page("Views", "Abstraction",
 "A view is a saved query that behaves like a virtual table.",
 ["complex query", "CREATE VIEW", "SELECT * FROM view"],
 """
CREATE VIEW toppers AS
SELECT name, marks FROM students WHERE marks >= 85;

SELECT * FROM toppers;
""", """
+------+-------+
| name | marks |
+------+-------+
| Ajay |    88 |
| Neha |    92 |
+------+-------+
""", level="advanced",
 refs=[dict(title="W3Schools: Views", url="https://www.w3schools.com/sql/sql_view.asp"),
      dict(title="MySQL 8.4: CREATE VIEW", url="https://dev.mysql.com/doc/refman/8.4/en/create-view.html")])

page("Normalization", "Design",
 "Split repeated data into separate tables so each fact is stored once (1NF → 2NF → 3NF).",
 ["one messy table", "split by entity", "linked by keys"],
 """
-- ❌ Before: city info repeated on every row
-- orders(id, customer, customer_city, product, price)

-- ✅ After: each fact lives in one place
CREATE TABLE customers (
  id INT PRIMARY KEY, name VARCHAR(40), city VARCHAR(30)
);
CREATE TABLE products (
  id INT PRIMARY KEY, name VARCHAR(40), price INT
);
CREATE TABLE orders (
  id INT PRIMARY KEY,
  customer_id INT,
  product_id  INT,
  FOREIGN KEY (customer_id) REFERENCES customers(id),
  FOREIGN KEY (product_id)  REFERENCES products(id)
);
""", """
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.03 sec)
-- 3 clean tables, zero duplicated facts ✅
""", level="advanced",
 refs=[dict(title="Wikipedia: Database normalization", url="https://en.wikipedia.org/wiki/Database_normalization"),
      dict(title="PostgreSQL tutorial: Foreign Keys", url="https://www.postgresql.org/docs/current/tutorial-fk.html")])

page("Connecting from Java (JDBC)", "Java + SQL",
 "JDBC lets a Java program send SQL to the database and read the rows back. This platform's backend does exactly this (via Spring Data JPA).",
 ["Java app", "JDBC driver", "Database", "ResultSet"],
 """
import java.sql.*;

public class Db {
    public static void main(String[] args) throws Exception {
        String url = "jdbc:mysql://localhost:3306/learnverse";
        String sql = "SELECT name, marks FROM students"
                   + " WHERE marks > ?";
        try (Connection con =
                 DriverManager.getConnection(url, "root", "secret");
             PreparedStatement ps = con.prepareStatement(sql)) {
            ps.setInt(1, 80);
            ResultSet rs = ps.executeQuery();
            while (rs.next())
                System.out.println(rs.getString("name")
                    + " → " + rs.getInt("marks"));
        }
    }
}
""", """
$ java Db.java
Ajay → 88
Neha → 92
""", language="java", level="advanced",
 refs=[dict(title="Oracle Java Tutorials: JDBC Basics", url="https://docs.oracle.com/javase/tutorial/jdbc/basics/index.html"),
      dict(title="Connector/J: Connecting with DriverManager", url="https://dev.mysql.com/doc/connector-j/en/connector-j-usagenotes-connect-drivermanager.html")])


# ---------------- EXPERT ----------------

page("Window Functions", "MySQL 8+",
 "A window function computes a value for each row from a group of related rows, without collapsing them like GROUP BY. OVER (...) defines that group: ORDER BY sets the order, PARTITION BY splits rows into separate windows.",
 ["rows", "OVER (ORDER BY …)", "value per row", "rows kept"],
 """
-- two more students join (they get ids 5 and 6)
INSERT INTO students (name, city, marks) VALUES
  ('Kiran', 'Pune',  92),
  ('Meera', 'Delhi', 81);

-- ranking + running total over the whole class
SELECT name, marks,
  ROW_NUMBER() OVER (ORDER BY marks DESC, name) AS row_no,
  RANK()       OVER (ORDER BY marks DESC)       AS rnk,
  SUM(marks)   OVER (ORDER BY marks DESC, name
                     ROWS UNBOUNDED PRECEDING) AS running
FROM students
ORDER BY row_no;

-- PARTITION BY: a separate window per city
SELECT name, city, marks,
  AVG(marks) OVER (PARTITION BY city) AS city_avg
FROM students
ORDER BY city, marks DESC, name;
""", """
Query OK, 2 rows affected (0.01 sec)
Records: 2  Duplicates: 0  Warnings: 0

+-------+-------+--------+-----+---------+
| name  | marks | row_no | rnk | running |
+-------+-------+--------+-----+---------+
| Kiran |    92 |      1 |   1 |      92 |
| Neha  |    92 |      2 |   1 |     184 |
| Ajay  |    88 |      3 |   3 |     272 |
| Meera |    81 |      4 |   4 |     353 |
| Ravi  |    72 |      5 |   5 |     425 |
+-------+-------+--------+-----+---------+
5 rows in set (0.00 sec)

+-------+--------+-------+----------+
| name  | city   | marks | city_avg |
+-------+--------+-------+----------+
| Meera | Delhi  |    81 |  81.0000 |
| Ajay  | Mumbai |    88 |  80.0000 |
| Ravi  | Mumbai |    72 |  80.0000 |
| Kiran | Pune   |    92 |  92.0000 |
| Neha  | Pune   |    92 |  92.0000 |
+-------+--------+-------+----------+
5 rows in set (0.00 sec)

-- RANK: ties share a number, next one is skipped (1,1,3)
""", level="expert",
 refs=[dict(title="PostgreSQL tutorial: Window Functions", url="https://www.postgresql.org/docs/current/tutorial-window.html"),
       dict(title="MySQL 8.4: Window Function Concepts and Syntax", url="https://dev.mysql.com/doc/refman/8.4/en/window-functions-usage.html"),
       dict(title="MySQL 8.4: Window Function Descriptions", url="https://dev.mysql.com/doc/refman/8.4/en/window-function-descriptions.html")])

page("CTEs (WITH)", "MySQL 8+",
 "A Common Table Expression gives a sub-result a name with WITH, so a long query reads top to bottom in steps. Here step 1 ranks students inside each city, step 2 keeps only the toppers.",
 ["WITH ranked AS (…)", "named result", "SELECT … FROM ranked", "final rows"],
 """
-- step 1: rank students inside each city
WITH ranked AS (
  SELECT name, city, marks,
         RANK() OVER (PARTITION BY city
                      ORDER BY marks DESC) AS pos
  FROM students
)
-- step 2: keep the number 1 of every city
SELECT city, name, marks
FROM ranked
WHERE pos = 1
ORDER BY city, name;
""", """
+--------+-------+-------+
| city   | name  | marks |
+--------+-------+-------+
| Delhi  | Meera |    81 |
| Mumbai | Ajay  |    88 |
| Pune   | Kiran |    92 |
| Pune   | Neha  |    92 |
+--------+-------+-------+
4 rows in set (0.00 sec)

-- Pune has a tie, so both toppers are kept
""", level="expert",
 refs=[dict(title="PostgreSQL: WITH Queries (CTEs)", url="https://www.postgresql.org/docs/current/queries-with.html"),
       dict(title="MySQL 8.4: WITH (Common Table Expressions)", url="https://dev.mysql.com/doc/refman/8.4/en/with.html")])

page("Recursive CTEs", "MySQL 8+",
 "WITH RECURSIVE walks a hierarchy such as a category tree. An anchor query picks the starting rows; the recursive part joins back to the CTE again and again until no new rows appear.",
 ["anchor: root rows", "join children", "repeat", "no new rows → stop"],
 """
CREATE TABLE topics (
  id INT PRIMARY KEY, name VARCHAR(30), parent_id INT
);
INSERT INTO topics VALUES
  (1,'Programming',NULL), (2,'Java',1), (3,'Spring',2),
  (4,'Web',1), (5,'React',4), (6,'SQL',1);

WITH RECURSIVE tree AS (
  -- anchor: the root topic
  SELECT id, name, 0 AS depth,
         CAST(name AS CHAR(200)) AS path
  FROM topics WHERE parent_id IS NULL
  UNION ALL
  -- recursive step: children of rows found so far
  SELECT t.id, t.name, tree.depth + 1,
         CONCAT(tree.path, ' > ', t.name)
  FROM topics t
  JOIN tree ON t.parent_id = tree.id
)
SELECT CONCAT(REPEAT('  ', depth), name) AS topic, depth
FROM tree
ORDER BY path;
""", """
Query OK, 0 rows affected (0.02 sec)
Query OK, 6 rows affected (0.01 sec)
Records: 6  Duplicates: 0  Warnings: 0

+-------------+-------+
| topic       | depth |
+-------------+-------+
| Programming |     0 |
|   Java      |     1 |
|     Spring  |     2 |
|   SQL       |     1 |
|   Web       |     1 |
|     React   |     2 |
+-------------+-------+
6 rows in set (0.00 sec)

-- CAST(... AS CHAR(200)) makes path wide enough to grow
""", level="expert",
 refs=[dict(title="PostgreSQL: WITH Queries (recursive)", url="https://www.postgresql.org/docs/current/queries-with.html"),
       dict(title="MySQL 8.4: Recursive Common Table Expressions", url="https://dev.mysql.com/doc/refman/8.4/en/with.html")])

page("EXPLAIN & Composite Indexes", "Performance",
 "A composite index on (city, marks) is sorted by city first, then by marks. MySQL can use it only when the query filters on the leftmost column(s): the leftmost-prefix rule. EXPLAIN shows whether an index is used (key) and how many rows are examined.",
 ["CREATE INDEX (city, marks)", "EXPLAIN query", "key used?", "rows examined"],
 """
CREATE INDEX idx_city_marks ON students (city, marks);

-- 1) filters on city (leftmost column) ✅
EXPLAIN SELECT name FROM students
WHERE city = 'Pune' AND marks > 80;

-- 2) skips city, filters only on marks ❌
EXPLAIN SELECT name FROM students
WHERE marks > 80;
""", """
Query OK, 0 rows affected (0.05 sec)

-- illustrative output, columns trimmed for small screens
+-------+----------------+---------+------+-----------------------+
| type  | key            | key_len | rows | Extra                 |
+-------+----------------+---------+------+-----------------------+
| range | idx_city_marks | 128     |    2 | Using index condition |
+-------+----------------+---------+------+-----------------------+

+------+------+---------+------+-------------+
| type | key  | key_len | rows | Extra       |
+------+------+---------+------+-------------+
| ALL  | NULL | NULL    |    5 | Using where |
+------+------+---------+------+-------------+

-- type ALL + key NULL = full table scan.
-- Rule: an index on (a, b) helps WHERE a = …
--       and WHERE a = … AND b …,
--       but not WHERE b … alone.
""", level="expert",
 refs=[dict(title="Use The Index, Luke: Column order in multi-column indexes", url="https://use-the-index-luke.com/sql/where-clause/the-equals-operator/concatenated-keys"),
       dict(title="MySQL 8.4: Multiple-Column Indexes", url="https://dev.mysql.com/doc/refman/8.4/en/multiple-column-indexes.html"),
       dict(title="MySQL 8.4: EXPLAIN Output Format", url="https://dev.mysql.com/doc/refman/8.4/en/explain-output.html")])

page("Isolation Levels & Locking", "Concurrency",
 "When two sessions use the same rows at once, the isolation level decides what each one sees. InnoDB's default, REPEATABLE READ, gives a transaction a stable snapshot. SELECT … FOR UPDATE reads the latest data and locks the row, so other writers wait until COMMIT (or time out after innodb_lock_wait_timeout).",
 ["A: snapshot read", "B: commits change", "A: FOR UPDATE locks", "B waits ⏳", "A: COMMIT → B runs"],
 """
-- wallet from the Transactions page: Ajay 300, Neha 300
-- Two connections: Session A and Session B

-- [A] default level is REPEATABLE READ
START TRANSACTION;
SELECT balance FROM wallet WHERE name = 'Ajay';

-- [B] autocommit: saved immediately
UPDATE wallet SET balance = 250 WHERE name = 'Ajay';

-- [A] same query, same snapshot
SELECT balance FROM wallet WHERE name = 'Ajay';

-- [A] locking read: latest value + row lock
SELECT balance FROM wallet
WHERE name = 'Ajay' FOR UPDATE;
UPDATE wallet SET balance = balance - 50
WHERE name = 'Ajay';

-- [B] tries to write the same row
UPDATE wallet SET balance = balance + 10
WHERE name = 'Ajay';

-- [A]
COMMIT;

-- [B] after its update finishes
SELECT * FROM wallet;
""", """
-- illustrative two-session timeline
[A] +---------+
    | balance |
    +---------+
    |     300 |
    +---------+
[B] Query OK, 1 row affected (0.00 sec)
[A] |     300 |   <- B's commit is invisible
[A] |     250 |   <- FOR UPDATE sees latest
[A] Query OK, 1 row affected (0.00 sec)
[B] ... waiting for A's row lock ⏳
[A] Query OK, 0 rows affected (0.00 sec)
[B] Query OK, 1 row affected (6.42 sec)
[B] +------+---------+
    | name | balance |
    +------+---------+
    | Ajay |     210 |
    | Neha |     300 |
    +------+---------+

-- 250 - 50 = 200 by A, then + 10 by B = 210:
-- no update was lost.
""", level="expert",
 refs=[dict(title="PostgreSQL: Transaction Isolation", url="https://www.postgresql.org/docs/current/transaction-iso.html"),
       dict(title="MySQL 8.4: Transaction Isolation Levels", url="https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html"),
       dict(title="MySQL 8.4: Locking Reads", url="https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-reads.html")])

BOOK = dict(slug="database", title="Database Notebook", subtitle="SQL from zero to window functions",
            color="#00758f", accent="#f29111", icon="🗄️", language="sql", sortOrder=2, pages=P)
