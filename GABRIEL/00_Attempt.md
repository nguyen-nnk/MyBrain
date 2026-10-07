# 00 — Bắt đầu chạm vào Gabriel

## Vì sao tôi chui vào Gabriel?

Tối qua tôi vừa mới join vào project **Gabriel**.

Thú thật là lúc mới nghe tên project, tôi gần như không biết nó là gì 😭.  
Tôi trước giờ chưa học Web Development tử tế, nên mấy thứ kiểu frontend, backend, API... vẫn còn khá mơ hồ.

Nhưng tôi vẫn thấy project này khá thú vị.

Gabriel là một hệ thống dùng để quản lý hoạt động của Xứ đoàn, kiểu như:

- Thiếu nhi
    
- Huynh trưởng
    
- Lớp
    
- Điểm danh
    
- Điểm số
    
- Thời khóa biểu
    
- Học kỳ
    
- GPA
    

Tức là đây không phải một website demo để học theo tutorial, mà là **một hệ thống đang giải quyết một bài toán thật**.

Và tôi nghĩ đây có thể là cơ hội khá tốt để học.

---

## Nhưng tôi không muốn chỉ học Web

Nếu học Gabriel chỉ để biết:

> "Frontend là gì?"  
> "Backend là gì?"  
> "Python dùng để làm gì?"

thì hơi phí.

Thứ tôi thích hơn vẫn là **low-level**.

Tôi muốn thử xem một web app như Gabriel, nhìn từ bên dưới, thực sự chạy như thế nào.

Ví dụ:

```text
Tôi bấm một nút
      ↓
Frontend làm gì?
      ↓
Request đi đâu?
      ↓
Backend nhận thế nào?
      ↓
Database được gọi ra sao?
      ↓
Cuối cùng OS đang làm gì?
```

Tôi vẫn chưa biết hết những thứ đó.

Nhưng chính vì chưa biết nên tôi muốn thử.

---

## Những gì tôi biết về Gabriel lúc này

Từ README, tôi mới chỉ biết sơ sơ:

```text
Backend  → Python 3.12
Frontend → có thư mục web/
Docker   → có Docker Compose
Backend  → chạy ở port 9001
Web      → chạy ở port 9002
```

Có một endpoint nhìn khá dễ thương:

```text
http://localhost:9001/manage/status
```

Nếu server chạy thì nó trả về:

```json
{
    "code": 200,
    "message": "Success",
    "status": "ok"
}
```

Tôi chưa hiểu hết bên dưới nó xảy ra chuyện gì.

Nhưng ít nhất tôi đã có **một điểm để bắt đầu**.

---

## Initial thought

Tôi đang tưởng tượng Gabriel đơn giản như này:

```text
Browser
   ↓
Web
   ↓
Backend
   ↓
Database
```

Ngoài ra còn có:

```text
File / Image
Docker
```

Tôi chưa biết mình hiểu đúng tới đâu.

**Đây mới chỉ là suy đoán ban đầu.**

---

## Điều tôi muốn làm

Tôi không muốn clone project về rồi mở hàng trăm file lên đọc cho ngợp.

Tôi muốn thử đi từng bước:

```text
Clone
  ↓
Chạy được Gabriel
  ↓
Nhìn nó hoạt động
  ↓
Thử một chức năng
  ↓
Xem chuyện gì xảy ra
  ↓
Từ từ lần xuống bên dưới
```

Ví dụ nếu tôi bấm:

> "Tìm kiếm"

thì tôi muốn biết:

```text
Nút này
→ gọi cái gì?
→ request đi đâu?
→ server xử lý ở đâu?
→ dữ liệu lấy từ đâu?
→ kết quả quay về thế nào?
```

Rồi nếu trong quá trình đó xuất hiện một thứ tôi không hiểu...

Thì **học đúng thứ đó**.

---

## Tôi đang hơi tò mò về một chuyện

README có Docker:

```text
gabriel-web
gabriel-server
```

Tôi muốn xem thử:

> Hai thằng này thực sự nói chuyện với nhau thế nào?

Và vì trước giờ tôi đã nghịch Docker, Linux, network khá nhiều, nên đây có thể là chỗ tôi tận dụng được những thứ mình đã biết.

---

## Và chắc chắn sẽ có lúc đụng Security

Ví dụ tôi thấy:

```text
uploads/
```

thì chắc chắn tôi sẽ tò mò:

> File được upload lên như thế nào?

Hoặc thấy một API kiểu:

```text
/student/123
```

thì có thể sẽ nghĩ:

> Thế nếu đổi `123` thì sao?

Nhưng hiện tại tôi **chưa muốn tự kết luận đây là vấn đề bảo mật**.

Tôi chỉ mới đang đặt câu hỏi.

Có gì hay thì đào tiếp. 😎

---

## Kế hoạch lúc này

Việc đầu tiên rất đơn giản:

```text
Clone Gabriel
↓
Chạy Gabriel
↓
Mở Gabriel lên
↓
Thử dùng nó như một user bình thường
```

Sau đó tôi sẽ bắt đầu lần ngược lại.

---

## Tạm kết

Hiện tại tôi gần như là một người mới bước vào một project Web.

Tôi chưa hiểu frontend.  
Chưa hiểu backend.  
Chưa hiểu toàn bộ flow.

Nhưng tôi có một ít nền tảng về:

```text
C / C++
OS
Network
Linux
Docker
Low-level
Security
```

Nên lần này tôi muốn thử một cách khác:

> **Không học Web trước rồi mới áp dụng vào project. Tôi chui thẳng vào project, gặp gì không biết thì học cái đó.**

Biết đâu sau vài ngày nhìn lại, từ một đứa:

> _"Gabriel là cái gì vậy?"_

lại thành:

> _"À, cái request này đi xuống đây, rồi backend xử lý chỗ này, sau đó database làm việc này..."_

Thế là đủ vui rồi.

---

**Next:** Clone Gabriel và thử chạy nó lần đầu.