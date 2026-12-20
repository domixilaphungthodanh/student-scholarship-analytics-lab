CREATE TEMP VIEW ranked AS
SELECT id,rank() OVER priority AS position,dense_rank() OVER priority AS dense_position,
 row_number() OVER(PARTITION BY faculty ORDER BY gpa DESC,conduct DESC,earned DESC,id) AS display_no,
 count(*) OVER(PARTITION BY faculty,gpa,conduct,earned) AS peers
FROM screening WHERE eligibility='Đủ điều kiện'
WINDOW priority AS (PARTITION BY faculty ORDER BY gpa DESC,conduct DESC,earned DESC);

-- display_no chỉ dùng khi hiển thị. Cả nhóm phải nằm trong 10 suất.
CREATE TEMP VIEW decisions AS
SELECT s.*,r.position,r.dense_position,r.display_no,r.peers,
 CASE WHEN r.position IS NULL THEN eligibility
      WHEN r.position>10 THEN 'Ngoài chỉ tiêu'
      WHEN r.position+r.peers-1>10 THEN 'Chờ xét thủ công'
      ELSE 'Được cấp' END decision
FROM screening s LEFT JOIN ranked r USING(id);
