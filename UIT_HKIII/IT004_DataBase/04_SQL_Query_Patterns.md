# IT004 — SQL Query Patterns (Chương 4)

> **Mục tiêu:** Sổ tay các mẫu truy vấn thường gặp khi ôn tự luận IT004 tại UIT. Ưu tiên nhận diện dạng đề → chọn SQL pattern → tránh lỗi logic.
>
> **Phạm vi:** Chương 4 (DDL, DML, SELECT, JOIN, GROUP BY, HAVING, Subquery, hàm xử lý) và một số chủ đề mở rộng ở phần thực hành (EXISTS, CASE, TOP WITH TIES, VIEW) trong đề cương *IT004 – Cơ sở dữ liệu (2022-Rubric) – Update 2026*.
>
> **Hệ quản trị:** Microsoft SQL Server — T-SQL. **Đây là bảng tổng hợp cú pháp và các ví dụ tự xây dựng theo lược đồ đề cương, không phải dự đoán tỷ trọng đề thi.**

## 0. Lược đồ dùng xuyên suốt

Theo bài A1.3/A1.4, trang 11–12 của đề cương:

~~~text
BAO(MaB, TenB, DonGiaTK)
KHACHHANG(MaKH, TenKH, LoaiKH, DienThoai)
PHIEUDATBAO(MaB, MaKH, NgayDat, SoTo, DonGia, ThanhTien)
~~~

Liên kết: PHIEUDATBAO.MaB → BAO.MaB; PHIEUDATBAO.MaKH → KHACHHANG.MaKH.

**Lưu ý tài liệu:** Một số câu trong phần bài tập dùng cách gọi TenBao/địa chỉ, nhưng phần mô tả lược đồ khai báo TenB và **không có DiaChi**. Các truy vấn dưới đây dùng đúng thuộc tính đã được liệt kê trong lược đồ. Không tự đưa DiaChi vào truy vấn khi bảng không có cột đó.

## 1. Cách phân tích một câu truy vấn

1. **SELECT:** Đề yêu cầu xuất những cột nào?
2. **FROM/JOIN:** Cần những bảng nào, nối bằng khóa nào?
3. **WHERE:** Lọc từng dòng theo điều kiện nào?
4. **GROUP BY:** Có yêu cầu “theo từng ...”, “tổng/số lượng/trung bình” không?
5. **HAVING:** Có điều kiện trên kết quả của **nhóm** không?
6. **ORDER BY:** Có yêu cầu thứ tự hay TOP không?

Khung mẫu (các mệnh đề có thể lược bỏ):

~~~sql
SELECT ...
FROM ...
JOIN ... ON ...
WHERE ...
GROUP BY ...
HAVING ...
ORDER BY ...;
~~~

**Thứ tự xử lý logic thường dùng để suy luận:** FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY (chưa xét các trường hợp đặc biệt như DISTINCT, TOP).

---

## 2. 22 dạng truy vấn thường gặp

### Dạng 01 — SELECT / DISTINCT / WHERE / ORDER BY

**Đề:** Liệt kê báo có giá tham khảo từ 20.000 trở lên, giá giảm dần.

~~~sql
SELECT MaB, TenB, DonGiaTK
FROM BAO
WHERE DonGiaTK >= 20000
ORDER BY DonGiaTK DESC, TenB ASC;
~~~

- DISTINCT loại các dòng trùng trong **kết quả chiếu**: SELECT DISTINCT LoaiKH FROM KHACHHANG;
- ASC tăng dần, DESC giảm dần. Không có ORDER BY thì **không bảo đảm** thứ tự.

### Dạng 02 — LIKE, IN, BETWEEN, NULL

~~~sql
SELECT MaKH, TenKH
FROM KHACHHANG
WHERE TenKH LIKE N'%Nguyễn%';

SELECT MaKH, TenKH
FROM KHACHHANG
WHERE LoaiKH IN (N'Cá nhân', N'Doanh nghiệp');

SELECT MaKH, TenKH
FROM KHACHHANG
WHERE DienThoai IS NULL;
~~~

- '%abc%' chứa chuỗi abc, 'abc%' bắt đầu bằng abc, '_' khớp một ký tự.
- NULL phải dùng IS NULL / IS NOT NULL, **không dùng = NULL**.
- BETWEEN bao gồm hai đầu mút. Với cột datetime, nên lọc ngày theo khoảng nửa mở.

### Dạng 03 — Lọc khoảng ngày an toàn

**Đề:** Phiếu đặt trong năm 2006.

~~~sql
SELECT *
FROM PHIEUDATBAO
WHERE NgayDat >= '20060101'
  AND NgayDat <  '20070101';
~~~

Mẫu này đúng cho cả date, datetime/datetime2, bao gồm mọi thời điểm của ngày 31/12. Việc dùng YEAR(NgayDat) = 2006 có thể tiện đọc nhưng thường kém thuận lợi hơn cho index trên cột NgayDat.

### Dạng 04 — INNER JOIN hai/nhiều bảng

**Đề A1.4 câu 1:** Mã và tên khách hàng đặt báo “Người lao động” vào 01/12/2006.

~~~sql
SELECT DISTINCT K.MaKH, K.TenKH
FROM KHACHHANG AS K
JOIN PHIEUDATBAO AS P ON P.MaKH = K.MaKH
JOIN BAO AS B ON B.MaB = P.MaB
WHERE B.TenB = N'Người lao động'
  AND P.NgayDat >= '20061201'
  AND P.NgayDat <  '20061202';
~~~

- Phải nối đủ bảng phục vụ cột đầu ra/điều kiện.
- DISTINCT khi yêu cầu mỗi **khách hàng** chỉ xuất hiện một lần, dù có nhiều phiếu.

### Dạng 05 — LEFT JOIN: Giữ cả dòng chưa có bản ghi liên quan

**Đề biến thể:** Mỗi báo và tổng số tờ đặt trong năm 2006, bao gồm báo chưa được đặt.

~~~sql
SELECT B.MaB, B.TenB,
       COALESCE(SUM(P.SoTo), 0) AS TongSoTo
FROM BAO AS B
LEFT JOIN PHIEUDATBAO AS P
    ON P.MaB = B.MaB
   AND P.NgayDat >= '20060101'
   AND P.NgayDat <  '20070101'
GROUP BY B.MaB, B.TenB;
~~~

**Bẫy:** Đặt điều kiện P.NgayDat trong WHERE sẽ loại các dòng báo không có phiếu, khiến LEFT JOIN không giữ được chúng như mong muốn.

### Dạng 06 — Aggregate: COUNT / SUM / AVG / MAX / MIN

~~~sql
SELECT COUNT(*) AS SoPhieu,
       COUNT(DISTINCT MaKH) AS SoKhach,
       SUM(SoTo) AS TongSoTo,
       AVG(CAST(SoTo AS DECIMAL(18,2))) AS TrungBinhSoTo,
       MAX(ThanhTien) AS LonNhat,
       MIN(ThanhTien) AS NhoNhat
FROM PHIEUDATBAO;
~~~

- COUNT(*) đếm dòng; COUNT(cot) đếm giá trị khác NULL; COUNT(DISTINCT cot) đếm số giá trị phân biệt khác NULL.
- SUM/AVG/MAX/MIN bỏ qua NULL. AVG trên số nguyên của SQL Server cần CAST khi muốn kết quả thập phân.
- COUNT(*) của tập rỗng là 0; SUM trên tập rỗng trả NULL.

### Dạng 07 — GROUP BY: “Theo từng ...”

**Đề A1.4 câu 4:** Tổng số tờ đặt mua trong năm 2005 theo mã báo.

~~~sql
SELECT MaB, SUM(SoTo) AS TongSoTo
FROM PHIEUDATBAO
WHERE NgayDat >= '20050101'
  AND NgayDat <  '20060101'
GROUP BY MaB;
~~~

Cột không nằm trong hàm tổng hợp ở SELECT thường phải có trong GROUP BY.

### Dạng 08 — HAVING: Điều kiện trên nhóm

**Đề biến thể:** Khách đã chi tổng cộng trên 5.000.000 đồng trong toàn bộ lịch sử đặt báo.

~~~sql
SELECT K.MaKH, K.TenKH, SUM(P.ThanhTien) AS TongChi
FROM KHACHHANG AS K
JOIN PHIEUDATBAO AS P ON P.MaKH = K.MaKH
GROUP BY K.MaKH, K.TenKH
HAVING SUM(P.ThanhTien) > 5000000
ORDER BY TongChi DESC, K.TenKH ASC;
~~~

**Phân biệt:** WHERE P.ThanhTien > 5000000 tìm **từng phiếu** trên 5 triệu; HAVING SUM(...) > 5000000 tìm **tổng chi của khách** trên 5 triệu. Đề gốc A1.4 câu 11–12 cần đọc kỹ ngữ cảnh để xác định ý này.

### Dạng 09 — Gom nhóm theo tháng / nhiều cột

**Đề A1.4 câu 9–10:** Doanh thu theo báo, theo tháng trong năm 2006.

~~~sql
SELECT B.MaB, B.TenB,
       MONTH(P.NgayDat) AS Thang,
       SUM(P.ThanhTien) AS TongTien
FROM BAO AS B
JOIN PHIEUDATBAO AS P ON P.MaB = B.MaB
WHERE P.NgayDat >= '20060101'
  AND P.NgayDat <  '20070101'
GROUP BY B.MaB, B.TenB, MONTH(P.NgayDat)
ORDER BY B.TenB ASC, TongTien DESC;
~~~

Nếu đề trải qua **nhiều năm**, nhóm thêm YEAR(NgayDat), tránh gộp tháng 1 của các năm khác nhau.

### Dạng 10 — Scalar subquery: Giá trị lớn nhất

**Đề A1.4 câu 3:** Các báo có đơn giá tham khảo cao nhất (kể cả đồng hạng).

~~~sql
SELECT MaB, TenB, DonGiaTK
FROM BAO
WHERE DonGiaTK = (SELECT MAX(DonGiaTK) FROM BAO);
~~~

Không dùng TOP (1) nếu đề muốn **tất cả** báo đồng mức giá cao nhất.

### Dạng 11 — IN (subquery)

**Đề:** Khách hàng có ít nhất một phiếu đặt báo B04.

~~~sql
SELECT K.MaKH, K.TenKH
FROM KHACHHANG AS K
WHERE K.MaKH IN (
    SELECT P.MaKH
    FROM PHIEUDATBAO AS P
    WHERE P.MaB = 'B04'
);
~~~

IN phù hợp với danh sách giá trị từ truy vấn con; lưu ý NULL khi kết hợp NOT IN.

### Dạng 12 — EXISTS: “Có ít nhất một”

**Đề:** Các báo từng được đặt ít nhất một lần.

~~~sql
SELECT B.MaB, B.TenB
FROM BAO AS B
WHERE EXISTS (
    SELECT 1
    FROM PHIEUDATBAO AS P
    WHERE P.MaB = B.MaB
);
~~~

EXISTS quan tâm có tồn tại dòng hay không, không quan tâm SELECT 1 trả về giá trị gì.

### Dạng 13 — NOT EXISTS: “Không có bất kỳ”

**Đề:** Các báo chưa từng được đặt.

~~~sql
SELECT B.MaB, B.TenB
FROM BAO AS B
WHERE NOT EXISTS (
    SELECT 1
    FROM PHIEUDATBAO AS P
    WHERE P.MaB = B.MaB
);
~~~

**Bẫy:** NOT IN (SELECT MaB ...) có thể cho kết quả bất ngờ nếu subquery chứa NULL; NOT EXISTS thường rõ nghĩa và an toàn hơn cho bài phủ định.

### Dạng 14 — Có cả A và B: INTERSECT hoặc COUNT DISTINCT

**Đề A1.4 câu 13:** Khách đã đặt **cả hai** báo B04 và B05.

~~~sql
SELECT MaKH
FROM PHIEUDATBAO
WHERE MaB IN ('B04', 'B05')
GROUP BY MaKH
HAVING COUNT(DISTINCT MaB) = 2;
~~~

Cách khác:

~~~sql
SELECT MaKH FROM PHIEUDATBAO WHERE MaB = 'B04'
INTERSECT
SELECT MaKH FROM PHIEUDATBAO WHERE MaB = 'B05';
~~~

Đừng dùng MaB = 'B04' AND MaB = 'B05' trên **cùng một dòng**.

### Dạng 15 — TẤT CẢ: Double NOT EXISTS (phép chia)

**Đề A1.4 câu 17:** Khách hàng đã mua **tất cả** báo.

~~~sql
SELECT K.MaKH, K.TenKH
FROM KHACHHANG AS K
WHERE NOT EXISTS (
    SELECT 1
    FROM BAO AS B
    WHERE NOT EXISTS (
        SELECT 1
        FROM PHIEUDATBAO AS P
        WHERE P.MaKH = K.MaKH
          AND P.MaB  = B.MaB
    )
);
~~~

Đọc từ trong ra: “Không tồn tại một báo mà khách hàng này chưa mua.”

**Biến thể câu 18:** “Trong năm 2006, đã mua tất cả báo” → thêm điều kiện lọc ngày 2006 vào truy vấn PHIEUDATBAO **ở NOT EXISTS trong cùng**.

**Edge case:** Nếu BAO rỗng, điều kiện “mua tất cả báo” đúng một cách hiển nhiên cho mọi khách (vacuous truth); nếu đề yêu cầu ít nhất một báo thì phải bổ sung điều kiện.

### Dạng 16 — TOP N / TOP WITH TIES

**Đề:** Các báo thuộc nhóm giá cao nhất và lấy mọi báo đồng hạng mức giá thứ 5.

~~~sql
SELECT TOP (5) WITH TIES MaB, TenB, DonGiaTK
FROM BAO
ORDER BY DonGiaTK DESC;
~~~

Lệnh này lấy 5 **dòng đầu** và những dòng đồng giá với dòng thứ 5, không phải 5 **mức giá** phân biệt.

**Đề A1.4 câu 16 yêu cầu 5 mức giá tham khảo cao nhất** — nên viết:

~~~sql
SELECT B.MaB, B.TenB, B.DonGiaTK
FROM BAO AS B
WHERE B.DonGiaTK IN (
    SELECT DISTINCT TOP (5) DonGiaTK
    FROM BAO
    WHERE DonGiaTK IS NOT NULL
    ORDER BY DonGiaTK DESC
);
~~~

### Dạng 17 — UNION / INTERSECT / EXCEPT

~~~sql
-- Hội (loại dòng trùng)
SELECT MaKH FROM PHIEUDATBAO WHERE MaB = 'B04'
UNION
SELECT MaKH FROM PHIEUDATBAO WHERE MaB = 'B05';

-- Giao: xuất hiện ở cả hai tập
SELECT MaKH FROM PHIEUDATBAO WHERE MaB = 'B04'
INTERSECT
SELECT MaKH FROM PHIEUDATBAO WHERE MaB = 'B05';

-- Trừ: có B04 nhưng không có B05
SELECT MaKH FROM PHIEUDATBAO WHERE MaB = 'B04'
EXCEPT
SELECT MaKH FROM PHIEUDATBAO WHERE MaB = 'B05';
~~~

UNION ALL **giữ dòng trùng**. Các vế của toán tử tập hợp phải có số cột tương ứng, kiểu dữ liệu tương thích; tên cột kết quả lấy từ vế đầu.

### Dạng 18 — Correlated subquery

**Đề:** Tìm các phiếu có Thành tiền lớn nhất trong từng khách hàng (giữ đồng hạng).

~~~sql
SELECT P.*
FROM PHIEUDATBAO AS P
WHERE P.ThanhTien = (
    SELECT MAX(P2.ThanhTien)
    FROM PHIEUDATBAO AS P2
    WHERE P2.MaKH = P.MaKH
);
~~~

Khác với subquery độc lập: truy vấn trong tham chiếu đến P.MaKH của dòng bên ngoài.

### Dạng 19 — Subquery trong FROM (Derived Table)

**Đề:** Khách hàng có tổng chi lớn hơn mức trung bình tổng chi của những khách đã từng đặt báo.

~~~sql
SELECT T.MaKH, T.TongChi
FROM (
    SELECT MaKH, SUM(ThanhTien) AS TongChi
    FROM PHIEUDATBAO
    GROUP BY MaKH
) AS T
WHERE T.TongChi > (
    SELECT AVG(CAST(X.TongChi AS DECIMAL(18,2)))
    FROM (
        SELECT SUM(ThanhTien) AS TongChi
        FROM PHIEUDATBAO
        GROUP BY MaKH
    ) AS X
);
~~~

Điểm cần nhớ: Subquery trong FROM cần **alias**. Mẫu này chỉ xét khách **có phiếu đặt**.

### Dạng 20 — CASE WHEN: Phân loại kết quả

~~~sql
SELECT MaKH, ThanhTien,
       CASE
           WHEN ThanhTien >= 5000000 THEN N'Đơn lớn'
           WHEN ThanhTien >= 1000000 THEN N'Đơn vừa'
           ELSE N'Đơn nhỏ'
       END AS NhomDon
FROM PHIEUDATBAO;
~~~

CASE trả về biểu thức, không thay thế cho cấu trúc IF/ELSE của chương trình.

### Dạng 21 — Hàm xử lý chuỗi, số, ngày tháng

~~~sql
SELECT UPPER(TenB) AS TenInHoa,
       LEN(TenB) AS DoDai,
       SUBSTRING(TenB, 1, 3) AS BaKyTuDau
FROM BAO;

SELECT YEAR(NgayDat) AS Nam,
       MONTH(NgayDat) AS Thang,
       DAY(NgayDat) AS Ngay,
       DATEADD(DAY, 7, NgayDat) AS Sau7Ngay
FROM PHIEUDATBAO;

SELECT ROUND(DonGiaTK, 0) AS GiaLamTron
FROM BAO;
~~~

Gặp thêm: LOWER, LTRIM, RTRIM, REPLACE, CAST, CONVERT, DATEDIFF, COALESCE, ISNULL.

### Dạng 22 — VIEW: Lưu định nghĩa truy vấn

~~~sql
CREATE VIEW vw_TongSoToTheoBao
AS
SELECT MaB, SUM(SoTo) AS TongSoTo
FROM PHIEUDATBAO
GROUP BY MaB;
GO

SELECT * FROM vw_TongSoToTheoBao;
~~~

VIEW thông thường lưu **định nghĩa truy vấn**, không phải tự tạo một bảng dữ liệu độc lập.

---

## 3. DDL và DML — Cú pháp buộc phải nhận diện

### DDL: CREATE / ALTER / DROP

Ví dụ minh họa độc lập (không phải lược đồ bài A1.4):

~~~sql
CREATE TABLE KHOA_DEMO (
    MaKhoa CHAR(5) PRIMARY KEY,
    TenKhoa NVARCHAR(100) NOT NULL
);

CREATE TABLE LOP_DEMO (
    MaLop CHAR(8) PRIMARY KEY,
    MaKhoa CHAR(5) NOT NULL,
    SiSo INT CHECK (SiSo >= 0),
    CONSTRAINT FK_Lop_Khoa FOREIGN KEY (MaKhoa)
        REFERENCES KHOA_DEMO(MaKhoa)
);

ALTER TABLE LOP_DEMO ADD NamHoc INT;
ALTER TABLE LOP_DEMO ALTER COLUMN NamHoc SMALLINT;
ALTER TABLE LOP_DEMO DROP COLUMN NamHoc;

-- DROP TABLE LOP_DEMO; -- xóa cấu trúc (và dữ liệu)
~~~

- PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL, CHECK, DEFAULT: các ràng buộc quan trọng.
- DROP TABLE khác với DELETE FROM: DROP loại bỏ cả bảng; DELETE xóa các dòng (tùy ràng buộc).

### DML: INSERT / UPDATE / DELETE

~~~sql
INSERT INTO BAO (MaB, TenB, DonGiaTK)
VALUES ('B99', N'Báo ví dụ', 20000);

UPDATE BAO
SET DonGiaTK = DonGiaTK * 0.9
WHERE MaB = 'B99';

DELETE FROM BAO
WHERE MaB = 'B99';
~~~

Thao tác trên hệ thống thật cần kiểm tra WHERE và các FK liên quan; UPDATE/DELETE không có WHERE có thể tác động **toàn bộ dòng**.

### SELECT INTO: Tạo bảng từ kết quả truy vấn

~~~sql
SELECT MaB, TenB, DonGiaTK
INTO BAO_BACKUP
FROM BAO;
~~~

Đây là cú pháp của SQL Server; không tự sao chép toàn bộ constraint/index của bảng gốc.

---

## 4. Bảng nhận dạng nhanh từ khóa đề bài

| Câu chữ trong đề | SQL pattern nên nghĩ tới |
|---|---|
| “Liệt kê”, “cho biết” | SELECT + WHERE |
| “Không trùng” | DISTINCT |
| “Đã từng”, “có ít nhất một” | EXISTS hoặc JOIN + DISTINCT |
| “Chưa từng”, “không có bất kỳ” | NOT EXISTS hoặc EXCEPT |
| “Cả A và B” | INTERSECT / GROUP BY + HAVING COUNT(DISTINCT) |
| “Tất cả”, “mọi”, “đủ các” | Double NOT EXISTS (Division) |
| “Theo từng ...” | GROUP BY |
| “Có tổng/số lượng lớn hơn ...” | GROUP BY + HAVING |
| “Giá lớn nhất” | MAX subquery (chú ý đồng hạng) |
| “N mức giá cao nhất” | DISTINCT TOP N mức giá; sau đó lấy báo |
| “Bao gồm cả những đối tượng chưa có ...” | LEFT JOIN + COALESCE |
| “Trong năm/tháng/khoảng ngày” | WHERE với khoảng ngày [bắt đầu, kết thúc) |
| “Tăng dần/giảm dần” | ORDER BY ASC / DESC |

## 5. 10 lỗi mất điểm phổ biến

1. **Thiếu điều kiện JOIN** → Cartesian product, dòng bị nhân lên.
2. **Thiếu DISTINCT** → trùng đối tượng khi JOIN từ quan hệ 1–n.
3. **Sai WHERE vs HAVING** → lọc từng phiếu thay vì tổng theo khách.
4. **Lọc bảng bên phải của LEFT JOIN trong WHERE** → mất dòng không khớp.
5. **COUNT(*) vs COUNT(cột)** → nhầm cách xử lý NULL.
6. **Đếm COUNT(MaB) thay vì COUNT(DISTINCT MaB)** → mua một báo nhiều lần bị tính thành nhiều loại.
7. **Dùng TOP (1) khi đề cần mọi phần tử đồng hạng**.
8. **Nhầm TOP 5 dòng với TOP 5 mức giá khác nhau**.
9. **Dùng AND cho hai giá trị khác nhau của cùng một cột trong một dòng**, trong khi đề yêu cầu cùng khách đã mua hai báo.
10. **Dùng NOT IN với subquery có thể trả NULL**, dẫn tới kết quả ngoài mong đợi.

## 6. Thứ tự ưu tiên ôn tự luận IT004

**P0 — Phải thành thạo:** JOIN, LEFT JOIN, GROUP BY/HAVING, SUM/COUNT DISTINCT, EXISTS/NOT EXISTS, Double NOT EXISTS, câu hỏi “cả A và B”, lọc ngày.

**P1 — Cần nắm:** Scalar/correlated subquery, IN, UNION/INTERSECT/EXCEPT, MAX và đồng hạng, TOP/TOP WITH TIES, DDL/DML, CASE.

**P2 — Ôn nhận diện:** Hàm chuỗi/ngày/số, SELECT INTO, VIEW, cú pháp ALTER TABLE chi tiết.

**Trigger và cách mô tả ràng buộc toàn vẹn** sẽ được ôn riêng ở Chương 5; **phụ thuộc hàm, tìm khóa, dạng chuẩn** thuộc Chương 6. Đây là đề xuất phân bổ công sức, **không phải** tỷ lệ điểm thi do giảng viên công bố.

## 7. Mini-check sau khi đọc

1. Khác biệt giữa COUNT(*), COUNT(MaB), COUNT(DISTINCT MaB)?
2. Khi nào dùng HAVING mà WHERE không thay thế được?
3. Làm sao tìm khách hàng mua **cả** hai báo B04 và B05?
4. Làm sao tìm khách hàng mua **tất cả** báo?
5. Vì sao điều kiện WHERE P.NgayDat = ... có thể khiến LEFT JOIN mất những báo chưa bán?
6. Vì sao TOP (5) WITH TIES chưa chắc giải đúng câu “5 mức giá cao nhất”?

> **Nguồn:** Đề cương IT004 – Cơ sở dữ liệu (2022-Rubric) – Update 2026, phần Chương 4 (tr. 4), thực hành SQL (tr. 5–6), bài A1.3/A1.4 (tr. 11–12).
>
> **Ghi chú:** Đề cương xác định nội dung và cung cấp bài luyện, không đưa ra thống kê tần suất câu hỏi trong đề thi cuối kỳ. Vì vậy tên gọi “thường gặp” ở đây là **phân loại mẫu bài nên luyện**, không phải khẳng định đã khảo sát đề nhiều năm.
