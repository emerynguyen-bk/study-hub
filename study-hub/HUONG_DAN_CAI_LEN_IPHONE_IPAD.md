# Hướng dẫn đưa Study Hub lên iPhone & iPad (Miễn phí, chạy Offline 100%)

## 1. Đẩy lên mạng miễn phí (chọn 1 trong 2 cách dễ nhất)

### Cách 1: Netlify Drop (Nhanh nhất — 30 giây, không cần biết lập trình)
1. Vào trang https://app.netlify.com/drop (đăng nhập miễn phí bằng tài khoản Google/GitHub).
2. Kéo thả nguyên thư mục **`E:\study-hub`** vào ô thả trên web.
3. Sau 10 giây, Netlify sẽ cấp cho bạn 1 đường link dạng `https://ten-app-cua-ban.netlify.app`.

### Cách 2: GitHub Pages (Rất tiện nếu bạn quen dùng Git)
1. Tạo 1 repository công khai trên GitHub và tải toàn bộ nội dung bên trong thư mục `study-hub/` lên nhánh `main`.
2. Vào **Settings → Pages → Branch: `main` / `/ (root)` → Save**.
3. Đợi ~1 phút là có link `https://<ten-github>.github.io/<ten-repo>/`.

---

## 2. Cài thành App trên iPhone & iPad
1. Mở link `https://...` vừa tạo bằng **Safari** trên iPhone hoặc iPad.
2. Chạm nút **Chia sẻ** (biểu tượng hình vuông có mũi tên chỉ lên ↑).
3. Cuộn xuống chọn **Thêm vào MH chính (Add to Home Screen)** → bấm **Thêm**.
4. Mở icon **Study Hub** ngoài màn hình chính → bấm nút **⬇ Lưu offline tất cả** một lần lúc có WiFi. Từ đó về sau tắt mạng vẫn học bình thường!

---

## 3. Cách thêm môn mới hoặc cập nhật file ôn cũ
- **Thêm môn mới:**
  1. Copy file `.html` môn mới (VD: `On_tap_CO2003.html`) vào `study-hub\subjects\`.
  2. Mở `study-hub\subjects.json` thêm 1 khối tương tự:
     ```json
     {
       "id": "co2003",
       "code": "CO2003",
       "title": "Cấu trúc dữ liệu & Giải thuật",
       "subtitle": "Tóm tắt chương + 200 câu trắc nghiệm",
       "exam": "Trắc nghiệm · 60 phút",
       "file": "subjects/On_tap_CO2003.html",
       "color": "#0e8a74",
       "badge": "200 câu"
     }
     ```
- **Cập nhật môn cũ:** Chỉ cần chép đè file `.html` mới vào đúng tên file trong `study-hub\subjects\`.
- **Đẩy bản mới lên:** Kéo thả lại thư mục `study-hub` vào mục **Deploys** trên Netlify (hoặc `git push` trên GitHub). Trên iPhone/iPad mở app lúc có mạng là tự tải bản mới nhất, không cần xóa app cài lại!
