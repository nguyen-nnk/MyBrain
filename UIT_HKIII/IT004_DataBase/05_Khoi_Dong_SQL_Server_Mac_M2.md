# IT004 • Mở lại SQL Server trên macOS với OrbStack và VS Code

Dành cho buổi học tiếp theo khi SQL Server đã được cài trong Docker và database thực hành đã có dữ liệu. Trước khi viết truy vấn, kiểm tra lần lượt container, kết nối và database hiện tại.

## 1. Mở OrbStack và tìm container

Mở OrbStack từ Spotlight, đợi Docker sẵn sàng rồi chạy trong Terminal của macOS.

```zsh
docker context show
docker ps -a --format 'table {{.Names}}\t{{.Image}}\t{{.Status}}'
```

Kiểm tra Docker đang trỏ đến môi trường lab trên máy cá nhân. Tìm dòng có image Microsoft SQL Server. Nếu không thấy, kiểm tra `docker context ls` và đối chiếu với danh sách trong OrbStack trước khi tạo bất kỳ container nào.

Trong cùng cửa sổ Terminal, chạy dòng sau rồi nhập đúng tên container SQL Server của môn học vào lời nhắc.

```zsh
read -r "lab?Tên container SQL Server của bạn: "
```

- Nếu trạng thái là **Up**, chuyển thẳng sang bước 2.
- Nếu trạng thái là **Exited**, khởi động lại đúng container vừa chọn.

```zsh
docker start "$lab"
```

Không cần cài lại SQL Server, xóa volume hay khởi động các container của môn khác.

## 2. Xác định cổng và kết nối VS Code

```zsh
docker port "$lab" 1433/tcp
```

Số phía sau dấu hai chấm cuối cùng là cổng trên máy Mac. Nếu lệnh không trả về cổng, kiểm tra phần Ports của container trong OrbStack.

1. Mở file `.sql` trong VS Code, đặt con trỏ trong editor.
2. Mở Command Palette bằng **⌘⇧P**, chọn **MS SQL: Connect** và chọn profile đã lưu.
3. Nếu cần tạo lại profile, nhập địa chỉ máy chủ cục bộ và cổng vừa tra. Khi chỉ có một ô server, dùng dạng `localhost,<cổng>`. Nếu đã có ô Port riêng, chỉ nhập `localhost` trong Server name.
4. Chọn **SQL Login** và dùng tài khoản lab đã thiết lập. Chỉ nhập mật khẩu trong hộp thoại đăng nhập. Tránh đưa thông tin xác thực vào file SQL, ảnh chụp hoặc lịch sử Git.

## 3. Kiểm tra bằng truy vấn chỉ đọc

Trong tab sẽ dùng để làm bài, bôi đen câu sau rồi chạy **MS SQL: Execute Query** hoặc dùng nút Run Query.

```sql
SELECT DB_NAME() AS DatabaseHienTai;
```

Nếu kết quả là `master`, xem danh sách database mà tài khoản có thể truy cập.

```sql
SELECT name
FROM sys.databases
ORDER BY name;
```

Thay `TenDatabase` và `TenBang` bên dưới bằng tên thực tế. Kiểm tra đúng database trước khi chạy truy vấn đếm.

```sql
USE [TenDatabase];
GO
SELECT DB_NAME() AS DatabaseHienTai;
GO
SELECT COUNT(*) AS SoDong FROM dbo.[TenBang];
```

So sánh số dòng với dữ liệu mẫu đã nạp. Nếu thiếu bảng, kiểm tra database và schema trong Object Explorer. Tránh chạy lại cả script dựng bảng hoặc nạp dữ liệu vì có thể gặp trùng khóa hoặc làm thay đổi dữ liệu đã có.

## 4. Xử lý sự cố

| Hiện tượng | Cách kiểm tra |
| --- | --- |
| Docker chưa sẵn sàng | Đợi OrbStack khởi động rồi chạy `docker info` trong Terminal. |
| Container chạy nhưng server chưa phản hồi | Chờ SQL Server hoàn tất khởi động. Xem riêng log của lab bằng `docker logs --tail 20 "$lab"`. |
| Đăng nhập thất bại | Đối chiếu cổng, kiểu xác thực và tài khoản trong profile. Kiểm tra bộ gõ khi nhập mật khẩu. |
| File truy vấn mở ra trống | Kiểm tra các tab được khôi phục và **Timeline → Local History** trước khi lưu đè. File SQL và dữ liệu trong database được lưu riêng. |

## 5. Kết thúc buổi học

Lưu bài bằng **⌘S** và hoàn tất transaction đang mở theo mục đích của bài. Để giải phóng RAM, có thể dừng riêng container đã chọn trong cùng phiên Terminal.

```zsh
docker stop "$lab"
```

Nếu đã mở Terminal mới, hãy xác định lại tên container ở bước 1. Giữ container và volume cho buổi sau.

Đọc tiếp [Các mẫu truy vấn SQL](./04_SQL_Query_Patterns.md).
