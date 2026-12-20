# Student Scholarship Analytics Lab

## Mở trên Windows

Giải nén ZIP, mở thư mục có run_scholarship.py. Gõ powershell vào thanh địa chỉ File Explorer và nhấn Enter. Cần Python 3.12 và mạng lần đầu. Nhấp START_WINDOWS.cmd để mở menu hoặc START_NOTEBOOK.cmd để mở bài tổng hợp.

~~~powershell
Get-Location
Get-ChildItem
python src/prepare_data.py
python src/analyze.py
python run_scholarship.py --notebook
~~~

Hai lệnh đầu kiểm tra đường dẫn và tên tệp. Nếu thiếu launcher, dùng cd "đường dẫn thư mục dự án". Prepare tạo database/scholarship.db và xuất data/raw, chạy lại giữ dữ liệu. Analyze cập nhật outputs/report.md, tables và figures. Mở notebooks/02_analysis.ipynb, nhấn Shift+Enter từng ô. Nếu thấy Running, chọn Files → notebooks. Viết SQL trong chuỗi Python ở notebook.

Để thực hành, chạy **python run_scholarship.py** trên PowerShell rồi nhập số trong menu. Dữ liệu một học kỳ và quy chế đều giả lập. Dùng mã và tên mẫu. Database lưu tại máy, không đồng bộ GitHub.

## Bắt đầu với hai tình huống

1. Mục 7 → SV012. Môn Python (M2) có điểm 7, 8, 7, 9 nên tổng kết = 7×10% + 8×20% + 7×20% + 9×50% = 8,20. GPA = tổng điểm môn nhân tín chỉ tương ứng chia tổng tín chỉ đăng ký. SV012 học 5 môn, mỗi môn 3 tín chỉ. Mục 5 → SV012 → M2 → Enter ba lần để giữ điểm cũ → nhập 8 cho cuối kỳ → y. Điểm môn còn 7,70 và GPA từ 8,44 xuống 8,34. Nhập lại 9 để khôi phục.
2. Mục 11 → K1. Hai sinh viên SV010 và SV011 cùng GPA 9,30, rèn luyện 90, 15 tín chỉ đạt. Chín người xếp trước nên cả hai chờ một suất. Thử mục 6 sửa rèn luyện SV010 lên 91. Xem lại mục 9 và 12. SV010 được cấp thêm 5 triệu, SV011 ngoài chỉ tiêu. Đưa về 90 để kiểm chứng. Chỉ dùng điểm giả để thực hành.

Mục 3 thêm sinh viên bằng mã mới (ví dụ SV501), tên mẫu và khoa. Mục 4 thêm từng môn từ danh mục. Nhập 0 nếu điểm bằng 0, để trống nếu chưa biết. Mục 5 cho phép nhập dấu - để xóa một đầu điểm. Mục 6 nhập rèn luyện, mục 8 xem lý do. Mục 13 xuất báo cáo mới. Các ảnh và CSV chỉ thay đổi khi xuất lại. Chạy lại notebook từ đầu sau khi sửa.

## Quy tắc xét một học kỳ

- Đủ 4 điểm từng môn và có điểm rèn luyện mới xét. Môn đạt từ 5. GPA từ 8,0, rèn luyện từ 80/100, đạt ít nhất 15 tín chỉ và không trượt môn nào. So sánh trước khi làm tròn. GPA hiển thị hai chữ số trong menu.
- Xếp giảm dần theo GPA, rèn luyện, tín chỉ đạt. Mỗi khoa tối đa 10 suất, không chuyển suất giữa khoa. Chỉ hiển thị nhóm chờ xét thủ công khi hòa tại ranh giới. Bản này chưa có thao tác phê duyệt ngoại lệ. Mã sinh viên chỉ dùng để sắp thứ tự hiển thị.
- Khá từ 8 đến dưới 8,5 nhận 2 triệu. Giỏi từ 8,5 đến dưới 9 nhận 3 triệu. Xuất sắc từ 9 nhận 5 triệu. Chỉ tính tiền khi đã được cấp.

## Kết quả mẫu trước khi sửa

500 sinh viên thuộc 5 khoa, 2.784 dòng điểm. Có 118 hồ sơ đủ điều kiện, 10 hồ sơ chờ bổ sung dữ liệu. Đã cấp 49 suất gồm 36 xuất sắc, 9 giỏi, 4 khá. Tổng 215 triệu VND. K1 có hai người chờ một suất.

![Ngân sách mô phỏng](docs/budget.png)

## Học trong ba ngày

1. Đọc [sơ đồ và từ điển](docs/guide.md), chạy bài 01–04 trong notebooks/lessons. Kiểm tra điểm SV012 bằng tay.
2. Chạy bài 05–07. Đọc sql/ theo số thứ tự. Thử thay rèn luyện ở K1 và giải thích vì sao ROW_NUMBER không quyết định người nhận.
3. Chạy bài 08, đọc outputs/report.md, làm [20 bài tập](docs/exercises.md) rồi xem [lời giải](docs/solutions.md). Nếu dùng Git, xem git log --oneline và git show HEAD.

Trong môi trường Python đã cài requirements.txt, dùng python -m unittest discover -s tests -v để kiểm thử. Launcher tạo môi trường riêng khi chạy từ Python hệ thống. Nếu bạn đang dùng môi trường ảo khác, cài bằng python -m pip install -r requirements.txt trước. Mã MIT.
