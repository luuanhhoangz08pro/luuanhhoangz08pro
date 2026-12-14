# Các mục hoạt động tùy chọn

README chính đã có GitHub activity và Contribution activity với username `luuanhhoangz08pro`. Các đoạn dưới đây là mẫu để tùy chỉnh, không cần chèn thêm lần hai.

Ở lần kiểm tra ngày 15/12/2026, profile/API của `luuanhhoangz08pro` và các thẻ Summary Cards đã trả về dữ liệu. Workflow snake đã chạy thành công, tạo đủ ảnh sáng/tối trên nhánh `profile-snake`; README đã được bật khối ảnh này.

## 1. Thẻ thống kê

Khối thống kê này đã có trong README, không cần chèn lần hai. Nếu đổi username, thay toàn bộ `luuanhhoangz08pro` bằng username hiện tại.

```html
<h2>GitHub activity</h2>

<div align="center">

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=luuanhhoangz08pro&amp;theme=github_dark" />
    <img width="100%" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=luuanhhoangz08pro&amp;theme=github" alt="GitHub profile activity" />
  </picture>

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=luuanhhoangz08pro&amp;theme=github_dark" />
    <img width="49%" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=luuanhhoangz08pro&amp;theme=github" alt="GitHub statistics" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=luuanhhoangz08pro&amp;theme=github_dark" />
    <img width="49%" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=luuanhhoangz08pro&amp;theme=github" alt="Languages used across repositories" />
  </picture>

</div>
```

Các thẻ trên do dịch vụ bên ngoài tạo; khả năng hiển thị phụ thuộc dịch vụ và dữ liệu GitHub mà dịch vụ truy cập được. Biểu đồ ngôn ngữ phản ánh dữ liệu repository, không phải thước đo trình độ cá nhân. Cách tạo card và theme theo [tài liệu chính thức của GitHub Profile Summary Cards](https://github.com/vn7n24fzkq/github-profile-summary-cards).

## 2. Contribution snake

Workflow `.github/workflows/snake.yml` tự chạy khi được thêm hoặc cập nhật trên nhánh `main`. Cũng có thể chạy **Actions → Update contribution snake → Run workflow**. Chờ workflow thành công và hai tệp SVG xuất hiện trên nhánh `profile-snake`, rồi chèn đoạn dưới đây.

```html
<h2>Contribution playground</h2>

<div align="center">

  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/luuanhhoangz08pro/luuanhhoangz08pro/profile-snake/github-contribution-grid-snake-dark.svg" />
    <img width="100%" src="https://raw.githubusercontent.com/luuanhhoangz08pro/luuanhhoangz08pro/profile-snake/github-contribution-grid-snake.svg" alt="Animated snake following my GitHub contributions" />
  </picture>

</div>
```

Workflow dùng token tự động của GitHub Actions; không cần nhập token cá nhân. Nó được cấu hình chạy hằng ngày lúc 00:23 UTC (07:23 giờ Việt Nam), tùy lịch thực thi của GitHub. Nhánh `profile-snake` dành riêng cho các ảnh do workflow tạo. Workflow giữ lịch sử commit của nhánh đó, nhưng nội dung được cập nhật theo thư mục ảnh sinh ra.

Cần một lần chạy thành công trong repository để tạo ảnh. Nếu GitHub hoặc action không đọc được tài khoản, xem lỗi trong log trước khi bật mục snake.

Nguồn: [Platane/snk](https://github.com/Platane/snk), [GitHub Pages Action](https://github.com/crazy-max/ghaction-github-pages).
