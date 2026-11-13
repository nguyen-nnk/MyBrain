# IT003 · Linked List — 00. Pointer & Memory Foundations

> Ngày học: 2026-11-13  
> Trạng thái: Đã học phần khởi động (pointer aliasing), cần luyện tiếp phần cấp phát động  
> Giáo trình nền: [28Tech — Singly Linked List](https://blog.28tech.com.vn/dslk-don-danh-sach-lien-ket-don-singly-linked-list)  
> Tham khảo chuyên sâu: [Stanford CS106B — Introduction to Linked Lists](https://web.stanford.edu/class/archive/cs/cs106b/cs106b.1256/lectures/18-lists1/), [VisuAlgo — Linked List](https://visualgo.net/en/list)

## 1. Tư duy cốt lõi

- **Node** là một đối tượng chứa dữ liệu và liên kết. **`Node*`** là kiểu con trỏ chứa địa chỉ của Node; *node không phải là con trỏ*.
- Một singly linked list có **thứ tự logic** xác định bởi các liên kết `next`. Các node **không cần liên tiếp** trong bộ nhớ.
- Biến `head` lưu địa chỉ node đầu tiên; `head == nullptr` nghĩa là danh sách rỗng.
- `p = head` **sao chép địa chỉ** sang biến pointer `p`, không sao chép node.
- `p = p->next` **chỉ gán lại p**; không di chuyển hay xóa node và không thay đổi `head`.
- `p->data = 99` **thay đổi nội dung node** mà `p` đang trỏ đến, dù nhiều pointer cùng trỏ tới node đó.
- `p->next = ...` **thay đổi liên kết** nằm bên trong node, có thể làm thay đổi cấu trúc danh sách.

## 2. Memory model (giản lược)

```text
STACK / local pointer variables            HEAP / dynamically allocated nodes

head = 0x100 ──────────────────────────┐
p    = 0x200 ─────────────────┐        │
                             │        ▼
                             │   [10 | 0x200] ──> [20 | 0x300] ──> [30 | nullptr]
                             └──────────────▲

Các địa chỉ 0x100, 0x200, 0x300 chỉ minh họa.
```

> Cẩn thận: stack/heap là mô hình thường gặp khi `head`/`p` là biến cục bộ và node được tạo bằng `new`. Không phải *mọi* Node đều bắt buộc nằm trên heap.

## 3. C++ tối thiểu

```cpp
struct Node {
    int data;
    Node* next;
};

Node* head = new Node{10, new Node{20, nullptr}};
Node* p = head;       // head, p cùng trỏ node chứa 10
p = p->next;          // p trỏ node chứa 20; head không đổi
p->data = 99;         // dữ liệu node thứ hai đổi thành 99

// Dọn bộ nhớ (sau khi không còn sử dụng node):
delete head->next;
delete head;
head = nullptr;
p = nullptr;          // tránh giữ dangling pointer
```

## 4. Phân biệt 3 câu lệnh

| Lệnh | Thay đổi ở đâu? | Có thay đổi `head`? |
|---|---|---|
| `p = p->next;` | Giá trị địa chỉ lưu trong biến `p` | Không |
| `p->data = 99;` | `data` trong node mà `p` trỏ tới | Không, nhưng dữ liệu đọc qua `head` có thể thay đổi nếu cùng trỏ một node |
| `p->next = nullptr;` | Trường `next` trong node mà `p` trỏ tới | Không đổi địa chỉ `head`, nhưng có thể cắt đứt danh sách |

## 5. Lỗi hay gặp

1. Nhầm `Node` (đối tượng) và `Node*` (địa chỉ).
2. Nghĩ `p = p->next` làm `head` dịch chuyển.
3. Nghĩ các node phải được cấp phát liên tiếp như mảng.
4. Dereference `nullptr`: `p->data` khi `p == nullptr` là **undefined behavior**.
5. Mất con trỏ duy nhất trỏ tới vùng nhớ được cấp phát: có thể dẫn đến **memory leak**.
6. Dùng pointer sau `delete`: **dangling pointer**, undefined behavior nếu dereference.

## 6. Mini check (tự trả lời)

Danh sách ban đầu: `head → 10 → 20 → 30 → nullptr`.

```cpp
Node* q = head;
q->next = nullptr;
```

- Từ `head`, còn truy cập được những node nào?
- Các node chứa 20 và 30 đã tự động bị giải phóng chưa?
- Phân biệt `q = nullptr` và `q->next = nullptr`.

**Mục tiêu:** giải thích bằng sơ đồ địa chỉ, không học thuộc kết quả.

---
*Quy ước khóa học: Theory → Visual Example → Practice → Review. Chưa bắt đầu 10 bài WeCode.*
