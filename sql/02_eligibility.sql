CREATE TEMP VIEW screening AS
SELECT *, CASE WHEN gpa IS NULL OR conduct IS NULL THEN 'Chờ bổ sung'
 WHEN weighted>=8000*credits AND conduct>=80 AND earned>=15 AND failed=0
 THEN 'Đủ điều kiện' ELSE 'Không đủ' END eligibility,
 rtrim(
 CASE WHEN subjects=0 THEN 'Chưa có môn, ' ELSE '' END ||
 CASE WHEN missing>0 THEN 'Thiếu điểm môn, ' ELSE '' END ||
 CASE WHEN conduct IS NULL THEN 'Thiếu rèn luyện, ' ELSE '' END ||
 CASE WHEN gpa<8 THEN 'GPA dưới 8, ' ELSE '' END ||
 CASE WHEN conduct<80 THEN 'Rèn luyện dưới 80, ' ELSE '' END ||
 CASE WHEN gpa IS NOT NULL AND earned<15 THEN 'Thiếu tín chỉ, ' ELSE '' END ||
 CASE WHEN failed>0 THEN 'Có môn trượt, ' ELSE '' END, ', ') reason
FROM transcript;
