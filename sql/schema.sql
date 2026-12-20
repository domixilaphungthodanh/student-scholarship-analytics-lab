CREATE TABLE faculties(id TEXT PRIMARY KEY, name TEXT UNIQUE NOT NULL) STRICT;
CREATE TABLE students(
 id TEXT PRIMARY KEY CHECK(length(trim(id))>0 AND id=upper(trim(id))),
 name TEXT NOT NULL CHECK(trim(name)<>''),
 faculty TEXT NOT NULL REFERENCES faculties(id),
 conduct INTEGER CHECK(conduct BETWEEN 0 AND 100)
) STRICT;
CREATE TABLE courses(
 id TEXT PRIMARY KEY, name TEXT NOT NULL UNIQUE,
 credits INTEGER NOT NULL CHECK(credits>0)
) STRICT;
CREATE TABLE grades(
 student TEXT REFERENCES students(id), course TEXT REFERENCES courses(id),
 qt1 INTEGER CHECK(qt1 BETWEEN 0 AND 1000),
 qt2 INTEGER CHECK(qt2 BETWEEN 0 AND 1000),
 mid INTEGER CHECK(mid BETWEEN 0 AND 1000),
 final INTEGER CHECK(final BETWEEN 0 AND 1000),
 PRIMARY KEY(student,course)
) STRICT;
CREATE INDEX by_faculty ON students(faculty);
