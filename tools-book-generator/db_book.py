P = []
def page(title, version, concept, flow, code, output, out_type="terminal", language="sql"):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type, language=language))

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
INSERT INTO courses VALUES (1,'Java'), (2,'SQL'), (3,'React');
INSERT INTO enrollments VALUES (1,1), (1,3), (2,2), (3,1);
""", """
Query OK, 0 rows affected (0.03 sec)
Query OK, 0 rows affected (0.04 sec)
Query OK, 3 rows affected (0.01 sec)
Query OK, 4 rows affected (0.01 sec)
""")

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
""")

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
""")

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
""")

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
""")

page("Transactions (ACID)", "Reliability",
 "A transaction is all-or-nothing. COMMIT saves every step; ROLLBACK undoes them all.",
 ["BEGIN", "step 1", "step 2", "COMMIT ✅ / ROLLBACK ↩"],
 """
CREATE TABLE wallet (name VARCHAR(20), balance INT);
INSERT INTO wallet VALUES ('Ajay', 500), ('Neha', 100);

START TRANSACTION;
UPDATE wallet SET balance = balance - 200 WHERE name = 'Ajay';
UPDATE wallet SET balance = balance + 200 WHERE name = 'Neha';
COMMIT;

SELECT * FROM wallet;
""", """
+------+---------+
| name | balance |
+------+---------+
| Ajay |     300 |
| Neha |     300 |
+------+---------+
""")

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
""")

page("Normalization", "Design",
 "Split repeated data into separate tables so each fact is stored once (1NF → 2NF → 3NF).",
 ["one messy table", "split by entity", "linked by keys"],
 """
-- ❌ Before: city info repeated on every row
-- orders(id, customer, customer_city, product, price)

-- ✅ After: each fact lives in one place
CREATE TABLE customers (id INT PRIMARY KEY, name VARCHAR(40), city VARCHAR(30));
CREATE TABLE products  (id INT PRIMARY KEY, name VARCHAR(40), price INT);
CREATE TABLE orders (
  id INT PRIMARY KEY,
  customer_id INT REFERENCES customers(id),
  product_id  INT REFERENCES products(id)
);
""", """
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.02 sec)
Query OK, 0 rows affected (0.03 sec)
-- 3 clean tables, zero duplicated facts ✅
""")

page("Connecting from Java (JDBC)", "Java + SQL",
 "JDBC lets a Java program send SQL to the database and read the rows back. This platform's backend does exactly this (via Spring Data JPA).",
 ["Java app", "JDBC driver", "Database", "ResultSet"],
 """
import java.sql.*;

public class Db {
    public static void main(String[] args) throws Exception {
        String url = "jdbc:mysql://localhost:3306/learnverse";
        try (Connection con = DriverManager.getConnection(url, "root", "secret");
             PreparedStatement ps = con.prepareStatement(
                 "SELECT name, marks FROM students WHERE marks > ?")) {
            ps.setInt(1, 80);
            ResultSet rs = ps.executeQuery();
            while (rs.next())
                System.out.println(rs.getString("name") + " → " + rs.getInt("marks"));
        }
    }
}
""", """
$ java Db.java
Ajay → 88
Neha → 92
""", language="java")

BOOK = dict(slug="database", title="Database Notebook", subtitle="SQL from zero to JOINs",
            color="#00758f", accent="#f29111", icon="🗄️", language="sql", sortOrder=2, pages=P)
