CREATE TEMP VIEW results AS
SELECT *,CASE WHEN decision='Được cấp' THEN
 CASE WHEN gpa>=9 THEN 'Xuất sắc' WHEN gpa>=8.5 THEN 'Giỏi' ELSE 'Khá' END END tier,
 CASE WHEN decision<>'Được cấp' THEN 0 WHEN gpa>=9 THEN 5000000
 WHEN gpa>=8.5 THEN 3000000 ELSE 2000000 END vnd
FROM decisions;

CREATE TEMP VIEW budgets AS
SELECT f.id faculty,f.name,count(r.id) students,
 count(r.position) eligible,count(CASE WHEN vnd>0 THEN 1 END) awarded,
 count(CASE WHEN decision='Chờ xét thủ công' THEN 1 END) pending_people,
 coalesce(sum(vnd),0) total_vnd
FROM faculties f LEFT JOIN results r ON r.faculty=f.id GROUP BY f.id;
