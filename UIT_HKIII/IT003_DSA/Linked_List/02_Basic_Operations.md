# IT003 · Linked List — 02. Basic Operations (Basement)

> Mục tiêu: hiểu **ý tưởng → pseudocode → code C++** và tự triển khai được những thao tác cơ bản của Singly Linked List.
> Nguồn chuẩn của buổi học: [Basement.cpp](./Basement.cpp) do sinh viên cung cấp (2026-11-21).
> Quy ước tiếp theo: `Node`, `List`, `data`, `pNext`, `pHead`, `pTail`, `List&`, `nullptr`, camelCase. Không tự chuyển sang `head/next/info` nếu không có đề bài yêu cầu.

## 0. Mental model — đọc trước khi code

```text
List L: pHead ──► [10 | pNext] ──► [20 | pNext] ──► [30 | nullptr]
                                              L.pTail ────────────▲
```

- `Node` là **đối tượng** chứa `data` và con trỏ `pNext`; `Node*` chỉ là biến giữ **địa chỉ** Node.
- Các Node không cần nằm liên tiếp trong bộ nhớ. Thứ tự logic do liên kết `pNext` quyết định.
- `p = p->pNext` **chuyển con trỏ p**; `p->pNext = q` **thay đổi liên kết của Node**.
- Empty List có `L.pHead == L.pTail == nullptr`; nếu không rỗng thì `L.pTail->pNext == nullptr`.
- `List L; createEmptyList(L);` an toàn. Có thể thay bằng `List L{};` để khởi tạo rỗng ngay.
- `new Node{...}` cấp phát đối tượng động, tồn tại sau khi createNode trả về; `delete` giải phóng khi không còn dùng.
- Dùng `List& L` vì nhiều hàm sửa `L.pHead` hoặc `L.pTail` của đối tượng gọi.

### Cấu trúc chung
```cpp
struct Node{
    int data; 
    Node* pNext;
};


struct List{
    Node* pHead;
    Node* pTail;
};
```

## 1. Tất cả hàm cơ bản — Ý tưởng → Pseudocode → C++

**Lưu ý:** Các đoạn code dưới đây trích đúng từ `Basement.cpp`, không tự đổi tên hay thuật toán. Mỗi đoạn giả định đã có cấu trúc và các hàm phụ được định nghĩa ở trên hoặc trong file nguồn.

### 1. Khởi tạo danh sách rỗng — createEmptyList

**Ý tưởng:** Thiết lập trạng thái hợp lệ cho List mới, để hai con trỏ chưa trỏ vào Node nào. Không phải hàm giải phóng bộ nhớ.

**Pseudocode:**
```text
L.pHead ← nullptr
L.pTail ← nullptr
```

**Code mẫu (từ Basement.cpp):**
```cpp
void createEmptyList(List& L){
    L.pHead = nullptr;
    L.pTail = nullptr;
}
```

**Edge cases / chú ý:** Chỉ dùng để khởi tạo khi List chưa sở hữu Node. Nếu List đang có Node đã new, phải clearList trước khi đặt lại head/tail.

**Độ phức tạp:** O(1)

### 2. Cấp phát Node — createNode

**Ý tưởng:** Tạo một Node có lifetime động trên heap; hàm trả về Node* để các thao tác chèn tiếp tục sử dụng Node sau khi createNode kết thúc.

**Pseudocode:**
```text
p ← cấp phát Node
p.data ← x
p.pNext ← nullptr
return p
```

**Code mẫu (từ Basement.cpp):**
```cpp
Node* createNode(int x){
    return new Node{x, nullptr};
}
```

**Edge cases / chú ý:** new tạo Node; khi xóa khỏi danh sách phải delete. Không trả về địa chỉ biến Node cục bộ.

**Độ phức tạp:** O(1)

### 3. Thêm đầu — addHead

**Ý tưởng:** Node mới đứng trước Head cũ. Khi danh sách rỗng, Node mới đồng thời là Head và Tail.

**Pseudocode:**
```text
p ← createNode(x)
NẾU L.pHead = nullptr:
    L.pHead ← p; L.pTail ← p
NGƯỢC LẠI:
    p.pNext ← L.pHead
    L.pHead ← p
```

**Code mẫu (từ Basement.cpp):**
```cpp
void addHead(List& L, int x){
    Node* p = createNode(x);

    if (L.pHead == nullptr){
        L.pHead = L.pTail = p;
    }else{
        p->pNext = L.pHead;
        L.pHead = p;
    }
}
```

**Edge cases / chú ý:** L rỗng: cả hai trỏ đến p; L có Node: p nối trước head cũ. Không cần duyệt.

**Độ phức tạp:** O(1)

### 4. Thêm cuối — addTail

**Ý tưởng:** Nối Node mới sau Tail hiện tại rồi cập nhật Tail. Nếu rỗng, không được dereference pTail.

**Pseudocode:**
```text
p ← createNode(x)
NẾU L.pHead = nullptr:
    L.pHead ← p; L.pTail ← p
NGƯỢC LẠI:
    L.pTail.pNext ← p
    L.pTail ← p
```

**Code mẫu (từ Basement.cpp):**
```cpp
void addTail(List& L, int x){
    Node* p = createNode(x);

    if (L.pHead == nullptr){
        L.pHead = L.pTail = p;
    }else{
        L.pTail->pNext = p;
        L.pTail = p;
    }
}
```

**Edge cases / chú ý:** Thứ tự nối trước, dời tail sau; chỉ dời tail sẽ làm Node mới không nằm trong chuỗi tính từ head.

**Độ phức tạp:** O(1) nếu có pTail

### 5. Chèn sau một Node — insertAfter

**Ý tưởng:** Giả sử pos là Node có sẵn trong L. Cho Node mới trỏ đến Node sau pos trước, rồi nối pos sang Node mới.

**Pseudocode:**
```text
NẾU pos = nullptr: return
p ← createNode(x)
p.pNext ← pos.pNext
pos.pNext ← p
NẾU pos = L.pTail: L.pTail ← p
```

**Code mẫu (từ Basement.cpp):**
```cpp
void insertAfter(List& L, Node* pos, int x){
    if (pos == nullptr) return;

    Node* p = createNode(x);

    p->pNext = pos->pNext;
    pos->pNext = p;

    if (L.pTail == pos)
        L.pTail = p;
}
```

**Edge cases / chú ý:** Nếu pos là Tail phải cập nhật pTail. Tiền điều kiện: pos thực sự thuộc L; hàm hiện tại không kiểm tra điều đó.

**Độ phức tạp:** O(1) khi đã có pos

### 6. Duyệt và in — printList

**Ý tưởng:** Biến p đi qua từng Node. Gán p = p->pNext chỉ di chuyển con trỏ p, không sửa liên kết của danh sách.

**Pseudocode:**
```text
p ← L.pHead
WHILE p ≠ nullptr:
    in p.data
    p ← p.pNext
```

**Code mẫu (từ Basement.cpp):**
```cpp
void printList(const List& L){
    Node* p = L.pHead;
    
    while (p != nullptr){
        cout << p->data << " ";
        p = p->pNext;
    }
}
```

**Edge cases / chú ý:** List rỗng thì không in gì. Code gốc in dấu cách sau phần tử cuối, không in xuống dòng.

**Độ phức tạp:** O(n)

### 7. Tìm kiếm — search

**Ý tưởng:** Duyệt từ Head, trả về địa chỉ Node đầu tiên có data bằng x; nếu không có trả về nullptr.

**Pseudocode:**
```text
p ← L.pHead
WHILE p ≠ nullptr:
    NẾU p.data = x: return p
    p ← p.pNext
return nullptr
```

**Code mẫu (từ Basement.cpp):**
```cpp
Node* search(const List& L, int x){
    Node* p = L.pHead;

    while(p != nullptr){
        if (p->data == x){
            return p;
        }
        p = p->pNext;
    }
    return nullptr;
}
```

**Edge cases / chú ý:** Khi sử dụng kết quả phải kiểm tra nullptr; trả về Node* chứ không trả về số nguyên.

**Độ phức tạp:** O(n)

### 8. Xóa đầu — removeHead

**Ý tưởng:** Giữ địa chỉ Head cũ để delete sau khi đã chuyển Head tới Node kế tiếp.

**Pseudocode:**
```text
NẾU L.pHead = nullptr: return
temp ← L.pHead
L.pHead ← L.pHead.pNext
NẾU L.pHead = nullptr: L.pTail ← nullptr
delete temp
```

**Code mẫu (từ Basement.cpp):**
```cpp
void removeHead(List& L){
    if (L.pHead == nullptr) return;

    Node* temp = L.pHead;
    L.pHead = L.pHead->pNext;

    if (L.pHead == nullptr){
        L.pTail = nullptr;
    }

    delete temp;
}
```

**Edge cases / chú ý:** Đặc biệt khi có đúng 1 Node: sau xóa phải đặt cả pHead và pTail về nullptr.

**Độ phức tạp:** O(1)

### 9. Xóa cuối — remoteTail (tên gốc)

**Ý tưởng:** Do Singly Linked List không có liên kết ngược, phải duyệt từ Head để tìm Node ngay trước Tail.

**Pseudocode:**
```text
NẾU L rỗng: return
NẾU Head = Tail:
    delete Head; Head ← nullptr; Tail ← nullptr; return
p ← Head
WHILE p.pNext ≠ Tail: p ← p.pNext
delete Tail
Tail ← p
Tail.pNext ← nullptr
```

**Code mẫu (từ Basement.cpp):**
```cpp
void remoteTail(List& L){
    if (L.pHead == nullptr){
        return;
    }

    if (L.pHead == L.pTail){
        delete L.pHead;
        L.pHead = L.pTail = nullptr;
        return;
    }

    Node* p = L.pHead;

    while(p->pNext != L.pTail){
        p = p->pNext;
    }
    delete L.pTail;

    L.pTail = p;
    L.pTail->pNext = nullptr;
}
```

**Edge cases / chú ý:** Tên hàm trong Basement.cpp là remoteTail (có thể là lỗi gõ); nếu muốn đúng nghĩa xóa nên đổi đồng bộ thành removeTail. Hai trường hợp rỗng và 1 Node phải xử lý riêng.

**Độ phức tạp:** O(n)

### 10. Xóa giá trị đầu tiên — deleteValue

**Ý tưởng:** Tìm Node đứng trước Node có giá trị x đầu tiên để đổi liên kết, tránh phải truy cập ngược từ Node bị xóa.

**Pseudocode:**
```text
NẾU L rỗng: return
NẾU Head.data = x: removeHead; return
prev ← Head
WHILE prev.next ≠ nullptr VÀ prev.next.data ≠ x:
    prev ← prev.next
NẾU prev.next = nullptr: return
temp ← prev.next
prev.next ← temp.next
NẾU temp = Tail: Tail ← prev
delete temp
```

**Code mẫu (từ Basement.cpp):**
```cpp
void deleteValue(List& L, int x){
    if (L.pHead == nullptr) return;

    if (L.pHead->data == x){
        removeHead(L);
        return;
    }

    Node* prev = L.pHead;

    while(prev->pNext != nullptr &&
            prev->pNext->data != x){
        prev = prev->pNext;
    }
    if (prev->pNext == nullptr) return;

    Node* temp = prev->pNext;
    prev->pNext = temp->pNext;
    
    if (temp == L.pTail){
        L.pTail = prev;    
    }
    delete temp;
}
```

**Edge cases / chú ý:** Chỉ xóa lần xuất hiện đầu tiên; giá trị không có thì List không đổi; nếu xóa Tail nhớ cập nhật Tail.

**Độ phức tạp:** O(n)

### 11. Xóa theo chỉ số — deleteIndex

**Ý tưởng:** Với i > 0, đi đến Node thứ i−1 (0-based), rồi bỏ qua Node thứ i và giải phóng nó.

**Pseudocode:**
```text
NẾU i < 0 HOẶC List rỗng: return
NẾU i = 0: removeHead; return
prev ← Head
LẶP đến Node i−1 (hoặc hết danh sách): prev ← prev.next
NẾU không có Node i: return
temp ← prev.next
prev.next ← temp.next
NẾU temp = Tail: Tail ← prev
delete temp
```

**Code mẫu (từ Basement.cpp):**
```cpp
void deleteIndex(List& L, int i){
    if (i < 0 || L.pHead == nullptr){
        return;
    }

    if (i == 0){
        removeHead(L);
        return;
    }

    Node* prev = L.pHead;

    for (int j = 0; j < i-1 && prev->pNext != nullptr; ++j){
        prev = prev->pNext;
    }

    if (prev ==  nullptr || prev->pNext == nullptr){
        return;
    }

    Node* temp = prev->pNext;
    prev->pNext = temp->pNext;
    
    if (temp == L.pTail){
        L.pTail = prev;
    }

    delete temp;
}
```

**Edge cases / chú ý:** Sau mỗi lần xóa, các chỉ số thay đổi. Bản gốc có chặn i không hợp lệ bằng việc dừng ở Tail.

**Độ phức tạp:** O(n)

### 12. Đảo danh sách — reverseList

**Ý tưởng:** Dùng ba con trỏ prev, curr, after; lưu next trước khi đảo mũi tên để không mất phần chưa duyệt.

**Pseudocode:**
```text
prev ← nullptr; curr ← Head
Tail ← Head
WHILE curr ≠ nullptr:
    after ← curr.next
    curr.next ← prev
    prev ← curr
    curr ← after
Head ← prev
```

**Code mẫu (từ Basement.cpp):**
```cpp
void reverseList(List& L){
    Node* prev = nullptr;
    Node* curr = L.pHead;

    L.pTail = L.pHead;

    while(curr != nullptr){
        Node* after = curr->pNext;
        curr->pNext = prev; // Dao nguoc mui ten
        // di chuyen cac pointer tu trai qua phai
        prev = curr;
        curr = after;
    }

    L.pHead = prev;
}
```

**Edge cases / chú ý:** List rỗng hoặc 1 Node vẫn hoạt động; sau khi đảo, Head cũ là Tail mới.

**Độ phức tạp:** O(n), O(1) extra space

### 13. Giải phóng toàn bộ — clearList

**Ý tưởng:** Lặp removeHead để delete từng Node đã được new, tránh memory leak.

**Pseudocode:**
```text
WHILE L.pHead ≠ nullptr:
    removeHead(L)
```

**Code mẫu (từ Basement.cpp):**
```cpp
void clearList(List& L){
    while(L.pHead != nullptr){
        removeHead(L);
    }
}
```

**Edge cases / chú ý:** Sau khi clear, cả pHead lẫn pTail đều nullptr. Khác với createEmptyList vốn chỉ reset hai con trỏ.

**Độ phức tạp:** O(n)

## 2. Sơ đồ mũi tên phải thuộc

### AddHead vào `10 → 20`
```text
p = [5 | nullptr]
p.pNext ← old Head [10]
Head ← p
Kết quả: 5 → 10 → 20
```

### AddTail vào `10 → 20`
```text
p = [30 | nullptr]
old Tail [20].pNext ← p
Tail ← p
Kết quả: 10 → 20 → 30
```

### Xóa Node giữa `10 → 20 → 30`
```text
prev = Node 10; temp = Node 20
prev.pNext ← temp.pNext (Node 30)
delete temp
Kết quả: 10 → 30
```

### Reverse `10 → 20 → 30`
```text
Lưu after → Đảo curr.pNext → prev = curr → curr = after
Cuối cùng: 30 → 20 → 10
```

## 3. Bảng Big-O

| Function | Time | Extra Space |
|---|---:|---:|
| createEmptyList / createNode | O(1) | O(1) |
| addHead / addTail (có pTail) | O(1) | O(1) |
| insertAfter (biết pos) | O(1) | O(1) |
| printList / search | O(n) | O(1) |
| removeHead | O(1) | O(1) |
| remoteTail / deleteValue / deleteIndex | O(n) | O(1) |
| reverseList / clearList | O(n) | O(1) |

**Ghi chú:** Bộ nhớ O(1) ở các hàm chèn chỉ tính *auxiliary space*, không tính Node mới là dữ liệu của danh sách.

## 4. Code review của bản gốc — lưu ý, KHÔNG tự ý sửa file nguồn

1. `remoteTail` nhiều khả năng là lỗi chính tả của `removeTail`. Bản gốc và đoạn trích ở trên giữ **đúng tên do người học đặt**; khi chuẩn hóa sẽ cần sửa cả tên khai báo và mọi nơi gọi.
2. `printList` hiện in một dấu cách sau phần tử cuối và không xuống dòng. Các đề WeCode có thể yêu cầu định dạng riêng (`Empty List.`, số lượng phần tử, dấu tab...).
3. `createEmptyList` **không** giải phóng các Node đã cấp phát. Khi muốn giải phóng List đang có dữ liệu, gọi `clearList`.
4. `insertAfter` giả định `pos` thực sự thuộc `L`. Nếu `pos` là Node bên ngoài, hàm có thể làm sai invariant của List.
5. `main` bản gốc đang thử `addTail(30)`, `addTail(20)`, `printList(L)` và chưa gọi `clearList(L)` trước khi thoát; có thể bổ sung dọn bộ nhớ khi luyện tập.
6. Không dereference con trỏ null hoặc truy cập Node sau `delete` (**use-after-free**).

## 5. Mini-practice tự code (không xem đáp án)

- Tự viết `addHead` không dùng hai nhánh dài; giải thích tại sao phải cập nhật `pTail` khi rỗng.
- Trace `30 → 20`: `addHead(10)` → `deleteValue(20)` → `reverseList` và vẽ `pHead`, `pTail`.
- Viết `removeTail` từ trí nhớ; nêu ba case: 0, 1, nhiều Node.
- Test `deleteIndex` với i=0, i=n−1, i vượt phạm vi và sau hai lần xóa liên tiếp.
- Tự tạo các thao tác từ `main`, sau đó gọi `clearList` và xác minh `pHead == pTail == nullptr`.

## 6. Chạy thử local

```bash
clang++ -std=c++17 -Wall -Wextra Basement.cpp -o basement
./basement
```

Output hiện tại của `main` gốc: `30 20 ` (có dấu cách cuối).

## 7. Lộ trình ghi chú

- [00. Pointer & Memory Foundations](./00_Pointers_and_Memory_Foundations.md)
- [01. Stack, Heap, new/delete, nullptr](./01_Stack_Heap_New_Delete_Nullptr.md)
- **02. Basic Operations** (tài liệu hiện tại)
- Source of truth: [Basement.cpp](./Basement.cpp)

---
*Cách học khuyến nghị: tự vẽ con trỏ → nói pseudocode thành lời → code lại không nhìn mẫu → test 0/1/n Nodes.*
