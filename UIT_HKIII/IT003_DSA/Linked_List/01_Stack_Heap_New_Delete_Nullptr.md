# IT003 · Linked List — 01. Stack, Heap, `new/delete`, `nullptr`

> Ngày học: 2026-11-14  
> Trạng thái: Buổi học lý thuyết + checkpoint; cần tự giải mini practice để xác nhận nắm chắc  
> Giáo trình nền: [28Tech — Danh sách liên kết đơn](https://blog.28tech.com.vn/dslk-don-danh-sach-lien-ket-don-singly-linked-list)  
> Tham khảo: [LearnCpp — Dynamic memory allocation](https://www.learncpp.com/cpp-tutorial/dynamic-memory-allocation-with-new-and-delete/), [Stanford CS Education Library](https://cs.stanford.edu/people/nick/csel.pdf)

## 0. Chữa checkpoint

Ban đầu: `head -> [10] -> [20] -> [30] -> nullptr`.

```cpp
Node* q = head;      // q và head cùng giữ địa chỉ node 10
q->next = nullptr;   // sửa trường next của node 10
```

- Duyệt từ `head` chỉ còn `10 -> nullptr`.
- Node 20, 30 **không tự động bị delete**.
- Nếu các node được tạo bằng `new` và không còn con trỏ/đường đi nào tới chúng thì đó là **memory leak**.
- `q = nullptr` chỉ đổi biến con trỏ `q`; `q->next = nullptr` thay đổi nội dung node.

## 1. Stack và Heap — mental model

- **Stack (thường gặp):** bộ nhớ phục vụ lời gọi hàm, local variables có automatic storage duration. Biến local hết lifetime khi ra khỏi scope. Không suy diễn rằng *mọi* biến đều nằm trên stack: compiler có thể dùng register/optimization.
- **Heap / dynamic storage:** `new` tạo đối tượng có dynamic storage duration; đối tượng không tự biến mất chỉ vì local pointer ra khỏi scope. Khi dùng raw pointer, cần `delete` phù hợp để hủy đối tượng và giải phóng storage.
- **Pointer** là biến giữ địa chỉ; **pointee** là đối tượng được trỏ đến. Pointer local có thể ở stack và pointee được `new` ở heap.
- Node tự động (ví dụ `Node local{7, nullptr};`) cũng hợp lệ; linked list **không bắt buộc** mọi node ở heap. Tuy nhiên cách triển khai môn học thường dùng `new` để node sống qua lời gọi hàm.

```cpp
struct Node {
    int data;
    Node* next;
};

Node local{7, nullptr};             // local object; automatic lifetime
Node* p = new Node{10, nullptr};     // dynamically allocated Node
```

Các địa chỉ `0x100`, `0x200` trong hình minh họa không phải địa chỉ thực.

## 2. Các câu lệnh nền tảng

| Code | Tác động |
|---|---|
| `Node* p = nullptr;` | p chưa trỏ đến node hợp lệ nào |
| `p = new Node{10, nullptr};` | cấp phát + khởi tạo node, p giữ địa chỉ |
| `Node* q = p;` | sao chép địa chỉ, **không** sao chép node |
| `q->data = 50;` | sửa dữ liệu **cùng** node mà p trỏ tới |
| `q->next = ...;` | sửa liên kết trong node |
| `q = nullptr;` | chỉ đổi địa chỉ trong biến q |
| `delete p;` | hủy node p từng trỏ tới (khi hợp lệ); p và alias có thể dangling |
| `p = nullptr;` | đưa **riêng p** về null; không sửa các alias khác |

`p->data` tương đương `(*p).data` khi p hợp lệ.

## 3. Lifecycle qua code

```cpp
Node* head = nullptr;                 // (1) empty list
head = new Node{10, nullptr};         // (2) one node
Node* alias = head;                   // (3) two pointers to same node
alias->data = 99;                     // (4) head->data == 99
delete head;                          // (5) destroy the node
head = nullptr;                       // (6) head is safe to test
alias = nullptr;                      // (7) clear remaining dangling alias
```

Sau `delete head`, **KHÔNG** dùng `head->data`, `alias->data`, hoặc `delete alias`: undefined behavior. Gán `head = nullptr` không tự biến `alias` thành null.

> `new Node{10, nullptr}` an toàn vì đã khởi tạo đủ field. `new Node;` để các field số/nguyên và pointer ở trạng thái chưa được khởi tạo (khi không có default member initializer); đừng đọc `next` nếu chưa gán.

## 4. `nullptr` khác dangling pointer

- `nullptr`: giá trị null pointer rõ ràng, không chỉ tới object nào.
- **Dangling pointer**: pointer có giá trị từng trỏ tới object nhưng lifetime object đó đã kết thúc.
- Dereference `nullptr` **hoặc** dangling pointer: undefined behavior.
- `delete nullptr;` hợp lệ, không làm gì.
- `delete` cùng một object hai lần: undefined behavior.
- `delete head;` **không xóa cả danh sách**; chỉ object được trỏ tới. Nếu `head` là đường duy nhất đến chuỗi node phía sau, xóa head mà không lưu con trỏ kế tiếp sẽ làm rò rỉ các node phía sau.

## 5. Ba lỗi rất hay thi

```cpp
// Lỗi 1: mất địa chỉ được cấp phát
Node* p = new Node{10, nullptr};
p = new Node{20, nullptr}; // node 10 bị leak nếu không còn pointer khác

// Lỗi 2: dereference nullptr
Node* q = nullptr;
// q->data = 5; // undefined behavior; KHÔNG CHẠY

// Lỗi 3: dangling alias
Node* a = new Node{1, nullptr};
Node* b = a;
delete a;
a = nullptr;
// b->data = 2; // undefined behavior; b vẫn dangling
b = nullptr;
```

## 6. Checklist code an toàn

1. Trước `p->data` / `p->next`: `p` có trỏ tới **object còn sống** không?
2. Trước khi viết `p->next = ...`: có đang làm mất liên kết duy nhất tới node khác không?
3. Sau `delete`: có alias nào còn giữ địa chỉ node đã chết không?
4. `delete` đúng đối tượng được cấp phát bằng `new` và đúng một lần.
5. Khi danh sách rỗng: `head == nullptr`; node cuối: `tail->next == nullptr` (khi tail hợp lệ).

## 7. Mini practice chưa chấm

Với:
```cpp
Node* a = new Node{5, nullptr};
Node* b = a;
b->data = 8;
b = nullptr;
```
1. `a->data` bằng mấy?  
2. `a` có null không? Node có bị xóa không?  
3. Cần làm gì để không leak node trước khi `a` ra khỏi scope?

## 8. Lần sau

- `struct Node`, `head`, `next` trong singly linked list;
- `Node*` truyền by value vs `Node*&` (reference to pointer);
- Tracing các thao tác insert/delete; edge cases.

---
**Rule:** *Đổi pointer khác với sửa pointee; cắt liên kết khác với giải phóng bộ nhớ; `delete` khác với `= nullptr`.*
