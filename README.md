# Final Project – TuanQC2 (Automation Testing) – Selenium + Pytest + POM

## Tổng quan
- Dự án E2E Automation cho trang `SauceDemo` (`https://www.saucedemo.com/`).
- Stack: Selenium WebDriver, Pytest, mô hình Page Object Model (POM), HTML Report.
- Mục tiêu: Kiểm thử luồng mua sắm điển hình, tối ưu tốc độ chạy, và tính ổn định (chặn popup trình duyệt).

## Cấu trúc thư mục
```
ecommerce_test_project/
  conftest.py
  main.py
  pages/
    base_page.py
    cart_page.py
    checkout_page.py
    inventory_page.py
    login_page.py
  tests/
    test_add_to_cart.py
    test_checkout.py
    test_filters.py
    test_login.py
    test_search.py
  utils/
    config.py
    logger.py (đã loại bỏ)
  reports/
    report.html
```

## Cài đặt nhanh
```bash
python -m venv .venv
# Windows PowerShell
. .venv/Scripts/Activate.ps1
pip install -r requirements.txt
```

## Chạy test
```bash
# Chạy toàn bộ và sinh HTML report
pytest -v --html=reports/report.html --self-contained-html

# Headless / chọn trình duyệt
pytest -v --browser chrome --headless
pytest -v --browser edge --headless

# Chạy qua main (đọc cấu hình từ utils/config.py)
python main.py
```

## Tài khoản & Kịch bản (SauceDemo)
- Chuẩn: `standard_user / secret_sauce` → login, thêm sản phẩm, checkout thành công.
- Đặc biệt:
  - `locked_out_user` → hiển thị lỗi "Sorry, this user has been locked out" khi đăng nhập.
  - `problem_user` → login được; UI có thể lỗi hiển thị nhưng test vẫn xác nhận truy cập `inventory` thành công.
  - `performance_glitch_user` → login được; chấp nhận trang load chậm, dùng wait để ổn định.
  - `error_user` → có thể phát sinh lỗi ở bước checkout; test chấp nhận confirmation hoặc error message.
  - `visual_user` → login được; dùng assertions chức năng (không kiểm thử pixel).

## Chiến lược kiểm thử
- Page Objects tách biệt hành vi: `LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`.
- Chặn popup trình duyệt (Password Manager/Leak Detection, Autofill) ở cấp trình duyệt và JS.
- Loại bỏ `sleep` cứng; thay bằng explicit/implicit waits, click fallback bằng JS khi cần.
- Test data: tên sản phẩm thật trên SauceDemo (vd: "Sauce Labs Backpack").

## Báo cáo & Theo dõi
- HTML: tạo tại `reports/report.html` sau mỗi lần chạy.
- Có thể tích hợp Allure nếu cần (thêm plugin và lệnh chạy).

## Biến môi trường / Cấu hình
- `BASE_URL` (mặc định `https://www.saucedemo.com`).
- `BROWSER`: `chrome|edge` (mặc định `chrome`).
- `HEADLESS`: `true|false` (mặc định `false`).
- Timeout/implicit wait cấu hình trong `utils/config.py`.

## Ghi chú xử lý popup trình duyệt
- Chrome/Edge khởi chạy với hồ sơ tạm (`--user-data-dir`) để tránh di sản profile.
- Vô hiệu: Password Manager/Leak Detection/Autofill bằng `prefs` và `--disable-features`.
- Trang login còn thêm JS suppress Credential Management để loại bỏ prompt.# automation-test-final
