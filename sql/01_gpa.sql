-- Đầu điểm lưu theo phần trăm điểm. Tổng có trọng số dưới đây dùng phần nghìn.
CREATE TEMP VIEW marks AS
SELECT g.*,c.name subject,c.credits,qt1+2*qt2+2*mid+5*final AS milli
FROM grades g JOIN courses c ON c.id=g.course;

CREATE TEMP VIEW transcript AS
WITH totals AS (
 SELECT s.id,s.name,s.faculty,s.conduct,count(course) subjects,
 count(course)-count(milli) missing,coalesce(sum(credits),0) credits,
 sum(CASE WHEN milli>=5000 THEN credits ELSE 0 END) earned,
 sum(CASE WHEN milli<5000 THEN 1 ELSE 0 END) failed,
 sum(milli*credits) weighted
 FROM students s LEFT JOIN marks m ON m.student=s.id GROUP BY s.id
)
SELECT *,CASE WHEN missing=0 THEN weighted/(1000.0*nullif(credits,0)) END gpa
FROM totals;
