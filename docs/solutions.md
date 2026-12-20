# Lời giải
## 1. Có bao nhiêu sinh viên ở mỗi khoa?
~~~sql
SELECT faculty,count(*) n FROM students GROUP BY faculty
~~~
Mỗi dòng students là một sinh viên. Trước khi thêm, 5 khoa đều có 100 người.
## 2. Ai đạt ngưỡng rèn luyện?
~~~sql
SELECT id,conduct FROM students WHERE conduct>=80 ORDER BY conduct DESC,id LIMIT 10
~~~
WHERE lọc trước khi sắp. Điểm đúng 80 vẫn đạt. NULL chờ bổ sung.
## 3. SV012 đang học những môn nào?
~~~sql
SELECT g.course,c.name,c.credits,g.final/100.0 exam FROM grades g JOIN courses c ON g.course=c.id WHERE student='SV012' ORDER BY course
~~~
Khóa chính courses.id giúp mỗi dòng điểm nối đúng một môn. Chia 100 để đọc thang 10.
## 4. Vì sao GPA của SV012 là 8,44?
~~~sql
SELECT student,SUM(milli*credits)/(1000.0*SUM(credits)) AS gpa FROM marks WHERE student='SV012' GROUP BY student HAVING COUNT(*)=COUNT(milli)
~~~
Môn Python có 7×0,1 + 8×0,2 + 7×0,2 + 9×0,5 = 8,20. SQL lưu điểm môn theo phần nghìn. HAVING đợi đủ điểm mọi môn.
## 5. Vì sao đủ điều kiện vẫn có thể nhận 0 đồng?
~~~sql
SELECT id,gpa,conduct,earned,failed,eligibility,decision,reason FROM results WHERE id IN ('SV010','SV012','SV047')
~~~
eligibility kiểm tra ngưỡng. decision xét thêm chỉ tiêu. Xem sql/02_eligibility.sql để đọc CASE. SV012 ban đầu nằm ngoài 10 suất.
## 6. Môn chưa có điểm có bị tính trượt?
~~~sql
WITH x AS (SELECT student,COUNT(*) n,COUNT(milli) graded,SUM(CASE WHEN milli<5000 THEN 1 ELSE 0 END) failed FROM marks GROUP BY student) SELECT * FROM x WHERE n>graded
~~~
COUNT(milli) bỏ NULL. CASE chỉ ghi nhận trượt khi điểm đã biết và dưới 5. LEFT JOIN giữ cả người chưa đăng ký môn trong transcript.
## 7. Ai nhận suất thứ 10 của K1?
~~~sql
SELECT id,gpa,conduct,earned,position,dense_position,display_no,peers,decision FROM results WHERE faculty='K1' AND position IS NOT NULL ORDER BY display_no LIMIT 13
~~~
RANK cho 10,10,12. DENSE_RANK cho 10,10,11 nếu hai người cùng hạng 10. ROW_NUMBER phân biệt dòng để hiển thị. Hạng đầu nhóm + số người − 1 phải ≤ 10 để cả nhóm được chọn. PARTITION BY bắt đầu lại ở mỗi khoa.
## 8. Tổng ngân sách của từng khoa là bao nhiêu?
~~~sql
SELECT * FROM budgets ORDER BY faculty
~~~
Chỉ cộng VND của người đã được cấp. Hai hồ sơ cùng chờ một suất vẫn có số tiền 0. Kiểm tra với groupby trong pandas.
## 9. Đếm số môn trong danh mục.
~~~sql
SELECT COUNT(*) FROM courses
~~~

## 10. Liệt kê người thiếu rèn luyện.
~~~sql
SELECT id FROM students WHERE conduct IS NULL
~~~

## 11. Xem bốn đầu điểm của SV012.
~~~sql
SELECT course,qt1/100.0,qt2/100.0,mid/100.0,final/100.0 FROM grades WHERE student='SV012'
~~~

## 12. Tìm người có GPA từ 8 nhưng thiếu tín chỉ.
~~~sql
SELECT id FROM transcript WHERE gpa>=8 AND earned<15
~~~

## 13. Tìm hồ sơ có môn trượt.
~~~sql
SELECT id,failed FROM transcript WHERE failed>0
~~~

## 14. Tìm người chưa nhập môn nào.
~~~sql
SELECT id FROM students WHERE NOT EXISTS (SELECT 1 FROM grades WHERE student=students.id)
~~~

## 15. Liệt kê các nhóm chờ xét.
~~~sql
SELECT faculty,position,count(*) FROM results WHERE decision='Chờ xét thủ công' GROUP BY 1,2
~~~

## 16. Đếm số suất từng loại.
~~~sql
SELECT tier,count(*) FROM results WHERE vnd>0 GROUP BY 1
~~~

## 17. Xếp hạng GPA riêng từng khoa, chưa xét các tiêu chí khác.
~~~sql
SELECT id,faculty,RANK() OVER(PARTITION BY faculty ORDER BY gpa DESC) AS pos FROM transcript WHERE gpa IS NOT NULL
~~~

## 18. Tính tỷ lệ đủ điều kiện của từng khoa.
~~~sql
SELECT faculty,100.0*eligible/NULLIF(students,0) pct FROM budgets
~~~

## 19. Tính ngân sách lũy kế của khoa K1.
~~~sql
SELECT id,SUM(vnd) OVER(ORDER BY display_no) running FROM results WHERE faculty='K1' AND vnd>0 ORDER BY display_no
~~~

## 20. Kiểm tra tổng tiền bằng pandas.
~~~python
t['awards'].vnd.sum() == t['budgets'].total_vnd.sum()
~~~

