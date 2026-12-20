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
