 ***Từ một dòng code bị comment đến nghi vấn phân quyền trong G4br13l***

Nhật ký tự học và điều tra bảo mật của một sinh viên năm 02 An toàn Thông tin.

## 0. Cơ hội để nghịch code

Làm Huynh trưởng và đã xài cái website quản lý Thiếu nhi này suốt ba năm trời, nay tôi có cơ hội tham gia Team dev website này. Mấy khi được chạm tay vào một hệ thống lớn thực tế thế này, nên sau khi được invite collaborator, tôi bắt đầu mổ xẻ đống code để xem bên trong có gì.

P/s: Tôi hoàn toàn mù tịt về website development… cũng dễ hiểu thôi, sinh viên năm 2 ATTT, mà học kỳ này tôi lại đang tập trung vào vọc vạch Low level nữa chứ…

Để học nhanh và tiện, tôi clone --mirror kéo toàn bộ mã nguồn về, rồi lại đẩy lên một repo GitHub private để ChatGPT có thể access được hỗ trợ tôi. Chiến thuật học rất đơn giản: không hiểu chỗ nào thì hỏi chỗ đó, hổng kiến thức nào thì đắp ngay lỗ hổng đó. 

- Bản gốc: Gabriel.
    
- Bản sao tôi clone về: G4br13l.
    

## 1. Hữu duyên với @permission

Trong lúc bị code đè và đang học về decorator Python, tôi tình cờ thấy một decorator tên @permission đang bị comment out.

Ủa, bộ team dev viết dư function này hả ta?

Có chút máu Séc(-cu-ri-ty) trong người, cứ thấy chữ “permission” là tôi tò mò rồi. Đằng này nó còn đang bị vô hiệu hóa ngay tại một route. Tôi hỏi bắt đầu tìm hiểu đến hai khái niệm:

- Authentication - AuthN(xác thực): Hệ thống xác định người dùng là ai, chẳng hạn thông qua một phiên đăng nhập hợp lệ.
    
- Authorization - AuthZ (phân quyền): Hệ thống quyết định người dùng đó được phép làm gì, trên tài nguyên nào.
    

Tôi bắt đầu đặt câu hỏi: Nếu route vẫn cho người dùng đăng nhập đi qua (pass AuthN), nhưng cơ chế kiểm tra quyền tại đây đang bị comment out (AuthZ disabled), vậy điều gì ngăn người dùng yêu cầu dữ liệu mà họ không được phép xem?

Vậy là tôi có giả thuyết đầu tiên để kiểm chứng.

## 2. Hypothesis 1: Tra cứu người dùng

Giả thuyết H1: Route trả về dữ liệu của một đối tượng khác chỉ dựa trên phiên đăng nhập hợp lệ của đối tượng hiện tại mà không kiểm tra quyền truy cập của đối tượng hiện tại.

### Thí nghiệm

Tôi dựng G4br13l trên localhost và tạo hai tài khoản thử nghiệm: User A và User B.

Tôi đăng nhập bằng User A, sau đó dùng curl gửi yêu cầu đến endpoint tra cứu với phiên đăng nhập của User A nhưng ID được yêu cầu là của User B.

### Kết quả quan sát

Server trả về HTTP 200 OK cùng một phản hồi JSON.

[Chèn lệnh đã sử dụng và kết quả đã được loại bỏ thông tin nhạy cảm tại đây.]

Kết quả này ủng hộ giả thuyết ban đầu: yêu cầu đã được xử lý thành công và có phản hồi dữ liệu. Khoan đã! Việc này chỉ ra rằng một Huynh trưởng có thể GET thông tin của một Huynh trưởng khác, đây là điều bình thường hợp với thiết kế phân quyền của hệ thống, chưa chắc đã là lỗi phân quyền.

Tôi cần một ranh giới tuyệt đối. Một kịch bản mà ở đó, Huynh trưởng chắc chắn 100% không được phép nhúng tay vào: Tính năng Điểm danh (Attendance). Rõ ràng, Huynh trưởng lớp A không có lý do (và quyền hạn) gì để xem sổ điểm danh của lớp B.

## 3. Đổi hướng — Nếu là điểm danh thì sao?

Huynh trưởng được phân công phụ trách lớp A không mặc nhiên có quyền xem sổ điểm danh của lớp B. 

Giả thuyết H2: Một tài khoản Huynh trưởng có thể đọc dữ liệu điểm danh của lớp nằm ngoài phạm vi quyền được cấp bằng cách yêu cầu API với mã của lớp đó, nếu server chỉ kiểm tra đăng nhập mà không kiểm tra quyền trên lớp được yêu cầu.

Tôi đã tìm thấy route lấy điểm danh theo mã lớp trong mã nguồn. Route này sử dụng @authn; việc kiểm soát quyền truy cập ở cấp lớp cần được xem xét thêm.

## 4. Thử nghiệm trên hệ thống đang chạy

Tôi đã xin phép sếp, tôi dùng tài khoản Huynh trưởng của mình để thử yêu cầu dữ liệu điểm danh của một lớp khác trên hệ thống đang chạy.

Phản hồi nhận được không phải là 403 Forbidden. Thay vào đó, server trả về dữ liệu điểm danh của lớp được yêu cầu.

[Chèn kết quả đã che toàn bộ thông tin cá nhân và mã định danh nhạy cảm tại đây.]

Đây là một dấu hiệu đáng chú ý hơn nhiều so với thí nghiệm đầu tiên. Theo phạm vi quyền mà tôi hiểu, tài khoản của mình không được phép xem dữ liệu điểm danh của lớp đó.

Tuy nhiên, tôi cần đối chiếu lại chính sách phân quyền và tái hiện hành vi trên môi trường thử nghiệm để xác nhận kết luận. Tôi không tiếp tục thử nghiệm hoặc thu thập thêm dữ liệu trên hệ thống đang chạy ngoài phạm vi được cho phép.

## 5. Điều tôi nhận ra về mã định danh

Trong quá trình tìm hiểu, tôi còn nhận thấy mã định danh của người dùng có thể được tra cứu hoặc quan sát thông qua hệ thống. Điều này khiến tôi đặt thêm câu hỏi về khả năng người dùng tìm ra những đối tượng khác.

Nhưng mã định danh có thể nhìn thấy không tự nó tạo thành lỗi phân quyền. Vấn đề cốt lõi vẫn là liệu server có kiểm tra người gửi yêu cầu được phép truy cập đối tượng đó hay không.

Nếu mã định danh dễ tìm và việc kiểm tra quyền không đầy đủ cùng tồn tại, nguy cơ có thể lớn hơn một lần truy cập đơn lẻ. Tôi chưa thực hiện việc tự động hóa để thu thập dữ liệu hàng loạt; trước hết cần xác nhận phạm vi ảnh hưởng bằng một thí nghiệm có kiểm soát.

## 6. Việc tiếp theo

Tôi sẽ quay lại môi trường localhost, dựng dữ liệu giả cho hai lớp và tái hiện trường hợp truy cập điểm danh ngoài phạm vi được phép.

Song song với thí nghiệm, tôi sẽ đối chiếu route, decorator và cơ chế phân quyền trong mã nguồn, ghi lại bằng chứng, rồi đề xuất một bản sửa lỗi phù hợp nếu xác nhận được vấn đề.

Mục tiêu của tôi không phải là tìm càng nhiều lỗi càng tốt. Tôi muốn hiểu tại sao hành vi đó xảy ra, bằng chứng thực sự chứng minh được điều gì và làm thế nào để kiểm tra giải pháp.

Đây là cách tôi bắt đầu học bảo mật ứng dụng từ một dự án thực tế: gặp một câu hỏi, tìm hiểu kiến thức còn thiếu, hình thành giả thuyết, kiểm chứng, rồi tiếp tục đặt câu hỏi khi kết quả đầu tiên chưa đủ để kết luận.

  
**