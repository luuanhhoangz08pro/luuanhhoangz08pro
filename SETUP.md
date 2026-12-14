# Cách dùng bộ GitHub Profile

## Nội dung

| Tệp | Công dụng |
| --- | --- |
| `README.md` | Giao diện chính: banner gradient, chữ chạy, badge, giới thiệu, Tech stack, Code in motion, bốn ô chuyên môn và footer. |
| `assets/code-terminal.svg` | Khung code tự gõ, tô màu cú pháp, cursor nhấp nháy và lặp lại. Đây là ảnh chính được nhúng vào README. |
| `assets/code-terminal.gif` | Bản GIF xem trước hoặc dùng thay cho SVG. |
| `assets/code-terminal.png` | Bản tĩnh hiển thị toàn bộ đoạn code. |
| `examples/async_client.cpp` | Mã C++20 + Boost.Asio dùng trong animation. |
| `scripts/generate_code_animation.py` | Mã tạo lại SVG, GIF và PNG từ đoạn C++ đã đánh dấu. |
| `OPTIONAL-ACTIVITY.md` | Đoạn HTML để thêm thống kê và contribution snake sau khi nguồn dữ liệu hoạt động. |
| `.github/workflows/snake.yml` | Tạo ảnh snake sáng/tối và cập nhật vào nhánh `profile-snake`. |

## Áp dụng giao diện

1. Mở repository hồ sơ của bạn: `luuanhhoangz08pro/luuanhhoangz08pro`.
2. Thay nội dung README ở thư mục gốc bằng bản được cung cấp trong bộ này. Đưa cả thư mục `assets/` và `examples/` vào repository để ảnh động và liên kết mã nguồn hoạt động.
3. Xem tab Preview rồi commit thay đổi.

Theo [hướng dẫn GitHub](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme), repository hồ sơ cần public, có tên trùng username, và có README.md chứa nội dung ở thư mục gốc.

Nếu username đã thay đổi, thay toàn bộ `luuanhhoangz08pro` trong các tệp bằng username hiện tại. Giữ dấu tiếng Việt trong tên Lưu Anh Hoàng. Cụm `K31 University` giữ đúng thông tin đã cung cấp.

## Hiệu ứng code tự gõ

Mục **Code in motion** nằm sau Tech stack. Nó nhúng ảnh `assets/code-terminal.svg` bằng đường dẫn tương đối. Các tệp ảnh và ví dụ C++ được lưu cùng README trong repository này.

Animation có chu kỳ 26 giây: gõ lần lượt 23 dòng, giữ code hoàn chỉnh khoảng 5 giây rồi lặp lại. Tệp SVG tự chứa toàn bộ chữ, màu và animation; không dùng JavaScript hoặc dịch vụ tạo ảnh bên ngoài. Khi trình duyệt hỗ trợ và người xem bật giảm chuyển động, SVG hiển thị đoạn code đầy đủ mà không gõ chữ hay nháy cursor.

Nếu muốn dùng bản GIF, đổi `src="./assets/code-terminal.svg"` thành `src="./assets/code-terminal.gif"` trong README. Bản PNG dùng khi cần ảnh tĩnh.

### Nội dung code

- `async_connect` minh họa kết nối TCP bất đồng bộ tới `127.0.0.1:9000`.
- Số worker dựa trên `hardware_concurrency()` và giới hạn trong khoảng 1–4; khi hệ thống không trả thông tin phần cứng, chọn 1 worker.
- Các worker cùng chạy `io_context::run()`. Work guard được giải phóng khi callback kết nối hoàn tất; socket được đóng và `std::jthread` join khi kết thúc phạm vi.
- Ảnh chỉ mô phỏng việc gõ code. Nó không biên dịch, chạy chương trình hay mở kết nối mạng từ README.
- Đây là mẫu minh họa cấu trúc xử lý, chưa có benchmark và không khẳng định 1–4 thread tối ưu cho mọi tải. Chương trình mẫu cần C++20 và Boost.Asio; trong lần tạo ảnh này chưa biên dịch hoặc chạy chương trình C++.

Để thay nội dung, chỉnh đoạn giữa hai dòng đánh dấu trong `examples/async_client.cpp`. Để tạo lại các ảnh, cài Pillow và Pygments trong môi trường Python rồi chạy:

```bash
python scripts/generate_code_animation.py
```

Script dùng font DejaVu Sans Mono hoặc Consolas nếu có; có thể đặt `ANIMATION_MONO_FONT` tới một tệp font monospace. Bố cục hiện được thiết kế cho đoạn 23 dòng đã cung cấp; nếu thêm nhiều dòng hoặc tăng độ dài dòng, cần chỉnh kích thước canvas và khoảng cách trong script.

## Thống kê và contribution snake

Thống kê và contribution snake đã được bật trong README cho tài khoản `luuanhhoangz08pro`. Workflow snake đã chạy thành công và tạo đủ ảnh trên nhánh `profile-snake`. Mẫu tùy chỉnh nằm trong `OPTIONAL-ACTIVITY.md`. Workflow tại `.github/workflows/snake.yml` chạy khi tệp workflow được thêm hoặc sửa trên nhánh `main`, hằng ngày hoặc theo lệnh chạy thủ công.

README chính không cần workflow để hiển thị banner và chữ chạy. Các ảnh trang trí dùng dịch vụ bên ngoài. Đã xác nhận dịch vụ banner và chữ chạy trả về SVG trong lúc soạn; điều đó không bảo đảm uptime lâu dài.

## Ghi chú thiết kế

- Bảng màu: violet `#7C3AED`, magenta `#A21CAF`, cyan `#0891B2`.
- Header/footer dùng sóng gradient theo hướng thị giác của mẫu tham khảo.
- Chữ chạy chọn màu riêng cho giao diện sáng và tối.
- Mục Tech stack có hai hàng icon nền tối: Java, C++, C#, Python, Rust; ReactJS, Node.js, MongoDB, Android Studio, Unity, VS Code.
- Mục Code in motion dùng editor nền tối, điểm nhấn tím/cyan, số dòng và cú pháp C++ có màu.
- Bốn ô giới thiệu dùng HTML cơ bản; nội dung tập trung vào các lĩnh vực đã cung cấp.
- Dùng liên kết tới repository và starred repositories cho khu vực khám phá.
- Thống kê dùng username hiện tại. Snake đã được nhúng sau khi workflow tạo ảnh thành công.

## Nguồn thành phần

- [Mẫu tham khảo](https://github.com/duykhongphai/duykhongphai/blob/main/README.md)
- [Capsule Render](https://github.com/kyechan99/capsule-render)
- [Readme Typing SVG](https://github.com/DenverCoder1/readme-typing-svg)
- [Skill Icons](https://github.com/tandpfun/skill-icons)
- [Boost.Asio — Threads and thread pools](https://www.boost.org/doc/libs/latest/doc/html/boost_asio/overview/core/threads.html)
- [Boost.Asio — async_connect](https://www.boost.org/latest/doc/html/boost_asio/reference/basic_socket/async_connect.html)
- [SVG as an image](https://developer.mozilla.org/en-US/docs/Web/SVG/Guides/SVG_as_an_image)
- [GitHub Profile Summary Cards](https://github.com/vn7n24fzkq/github-profile-summary-cards)
- [Contribution Snake](https://github.com/Platane/snk)
- [GitHub Pages Action](https://github.com/crazy-max/ghaction-github-pages)

Các ảnh code được tạo sẵn và hoạt động độc lập với workflow snake. Khi thay đổi mã nguồn hoặc thiết kế animation, tạo lại các ảnh rồi commit chúng cùng README.
