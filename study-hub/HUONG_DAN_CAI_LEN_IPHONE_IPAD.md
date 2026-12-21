# Study Hub trên iPhone và iPad

1. Mở [Study Hub](https://emerynguyen-bk.github.io/study-hub/) bằng Safari.
2. Chọn **Chia sẻ → Thêm vào MH chính → Thêm**.
3. Mở biểu tượng Study Hub mới khi có mạng. Chọn **Lưu offline tất cả** và chờ thông báo đã lưu.
4. Bật chế độ máy bay rồi mở thử một môn.

Nếu đã dùng bản Netlify, hãy giữ biểu tượng cũ cho tới khi kiểm tra xong. Tiến độ và dữ liệu offline lưu theo địa chỉ web nên không tự chuyển sang GitHub Pages.

## Cập nhật môn học

- Tải file HTML lên [study-hub/subjects](https://github.com/emerynguyen-bk/study-hub/upload/main/study-hub/subjects) trên nhánh `main`. Giữ nguyên tên file khi thay bản cũ.
- GitHub Actions chạy `auto_sync_subjects.py` để tạo danh sách môn cho trang web. Muốn tùy chỉnh tên hoặc số câu, sửa mục tương ứng trong `study-hub/subjects.json`.
- Xem [trạng thái đăng trang](https://github.com/emerynguyen-bk/study-hub/actions/workflows/pages.yml). Sau khi hoàn tất, mở lại ứng dụng khi có mạng và chọn **Lưu offline tất cả**.

Trang ôn tập công khai. Chỉ tải lên tài liệu bạn muốn chia sẻ với mọi người.
