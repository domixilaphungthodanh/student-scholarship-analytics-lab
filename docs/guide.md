# Bảng tra SQL và dữ liệu

faculties (khoa) → students (sinh viên) → grades (điểm) ← courses (môn)

- students.id là mã duy nhất, faculty trỏ đến khoa, conduct là điểm rèn luyện nguyên hoặc NULL.
- courses.credits là số tín chỉ. grades lưu một dòng cho mỗi cặp student, course. qt1, qt2, mid, final là điểm nhân 100. NULL nghĩa là chưa biết.
- marks.milli = qt1 + 2×qt2 + 2×mid + 5×final là điểm môn nhân 1.000. Dùng số nguyên khi so ngưỡng. CSV marks đã đổi điểm về thang 10.
- students.csv trong outputs/tables có credits đăng ký, earned đạt, failed số môn trượt, missing số môn thiếu điểm, weighted tổng điểm phần nghìn nhân tín chỉ, gpa, eligibility điều kiện, reason lý do và decision kết quả.
- ranking.csv có position (RANK), dense_position (DENSE_RANK), display_no (ROW_NUMBER) và peers (số người bằng cả ba tiêu chí).
- awards.csv có tier, vnd, running_vnd lũy kế trong khoa. pending.csv lưu người chờ đồng hạng. budgets.csv đếm người đủ điều kiện, được cấp, chờ xét và tiền theo khoa.

SELECT chọn cột, WHERE lọc dòng, JOIN nối theo khóa, GROUP BY gom nhóm, HAVING lọc nhóm. CASE phân nhánh. PARTITION BY chia theo khoa trước khi xếp hạng. Bốn tệp SQL tạo các view tạm trên cùng kết nối chỉ đọc. Notebook gọi frames để nạp chúng.
