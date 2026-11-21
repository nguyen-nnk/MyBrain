# Tetris — Module xoay Tetromino (`Rotation.h`)

> Mini-task NT209: Xoay Tetromino 90° theo chiều kim đồng hồ, tách riêng khỏi source game.  
> Căn cứ tích hợp: `CodeTetris.cpp` của nhóm, với `board[20][15]`, `blocks[][4][4]`, `x`, `y`, `b`, `boardDelBlock()`, `block2Board()`, `canMove()`.

## 1. Cấu trúc và API

```text
Tetris_Rotation/
├── Rotation.h       # Module duy nhất chứa thuật toán
└── README.md        # Hướng dẫn tích hợp + giải thích + test
```

**Header-only**: chỉ dùng `#include "Rotation.h"`; **không** `#include` một file `.cpp` và không cần thêm `Rotation.cpp` vào lệnh build.

```cpp
#include "Rotation.h"

// currentBlock: char[4][4]; board: char[H][W]
bool ok = tetris::tryRotateClockwise(currentBlock, board, x, y);
```

- `currentBlock`: **tham chiếu đến mảng 4×4**, được cập nhật *in-place* nếu phép xoay hợp lệ.
- `board`: **tham chiếu const đến mảng 2 chiều**; chiều cao/rộng tự suy ra từ kiểu mảng; hàm không sửa board.
- `(x, y)`: tọa độ **góc trên-trái** của khung 4×4, theo hệ tọa độ board (`x` là cột, `y` là hàng).
- Trả `true` nếu xoay hợp lệ; `false` nếu chạm tường hay khối đã cố định. Khi trả `false`, dữ liệu `currentBlock` giữ nguyên.
- Quy ước của source gốc: `' '` là ô trống; biên ngoài của board là tường, nên chỉ các hàng `1..H-2`, cột `1..W-2` được chiếm.
- **Tiền điều kiện bắt buộc**: trước khi gọi, block đang rơi đã được xóa khỏi `board`. `board` lúc kiểm tra chỉ chứa tường và các block cố định.

## 2. Tích hợp tối thiểu vào `CodeTetris.cpp`

### Bước A — Khai báo và khởi tạo block đang rơi

Ngay đầu file, sau các `#include` hiện có:

```cpp
#include "Rotation.h"
```

Ở khu vực biến toàn cục:

```cpp
char currentBlock[4][4];

void loadBlock() {
    for (int i = 0; i < 4; ++i)
        for (int j = 0; j < 4; ++j)
            currentBlock[i][j] = blocks[b][i][j];
}
```

`blocks` chỉ là các **mẫu ban đầu**; `currentBlock` là **trạng thái hiện tại**. Không xoay trực tiếp `blocks[b]`, vì như vậy lần sau sinh lại một loại khối sẽ kế thừa hình đã xoay.

### Bước B — Cho các hàm hiện tại thao tác với `currentBlock`

Trong **ba hàm** `canMove()`, `block2Board()`, `boardDelBlock()`, thay tất cả chỗ đọc mẫu:

```diff
- blocks[b][i][j]
+ currentBlock[i][j]
```

Ví dụ ở `block2Board()`:

```cpp
void block2Board() {
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++)
            if (currentBlock[i][j] != ' ')
                board[y + i][x + j] = currentBlock[i][j];
}
```

**Chú ý:** đây là những thay đổi bắt buộc. Nếu `rotateBlock()` thay `currentBlock` nhưng `draw`/di chuyển vẫn lấy `blocks[b]`, block sẽ không xoay trên màn hình hoặc xóa sai vị trí.

### Bước C — Chọn đủ 7 Tetromino và gọi `loadBlock()`

Trong source được gửi, bảy mẫu phân biệt **I, O, T, S, Z, J, L** nằm lần lượt ở index **9..15**; `rand() % 7` hiện chỉ chọn 0..6 (I/O lặp lại).

Ở đầu `main()`:

```cpp
srand(time(0));
x = 5; y = 0;
b = 9 + rand() % 7;
initBoard();
loadBlock();
```

Khi một block đã được cố định và game chuẩn bị sinh khối tiếp theo, thay đoạn cập nhật block mới bằng:

```cpp
x = 5; y = 0;
b = 9 + rand() % 7;
loadBlock();
```

Đặt `loadBlock()` *sau* khi cập nhật `b`. Game nên kiểm tra **Game Over / spawn collision** trước khi ghi block mới lên board; đây là logic của engine, không phải của module xoay.

### Bước D — Xử lý phím `w` trong game loop

Trong đoạn xử lý input hiện có, **sau khi `boardDelBlock()` đã chạy**, thêm:

```cpp
if (c == 'w') {
    tetris::tryRotateClockwise(currentBlock, board, x, y);
}
```

Thứ tự bắt buộc trong vòng lặp là:

```text
boardDelBlock()        Xóa phần hình đang rơi ra khỏi board
    ↓
Đọc phím w
    ↓
tryRotateClockwise()   Tạo ma trận xoay, kiểm tra va chạm, commit nếu hợp lệ
    ↓
Logic trọng lực cũ
    ↓
block2Board()          Ghi hình mới lên board
    ↓
draw()
```

Không gọi `tryRotateClockwise()` **sau** `block2Board()`, vì `board` sẽ chứa chính block đang rơi và kiểm tra va chạm sẽ bị sai.

## 3. Thuật toán — 90° clockwise

Với ma trận `N×N`, phần tử tại `(row, col)` đi đến `(col, N - 1 - row)`.

Ở đây `N = 4`, nên:

```cpp
rotated[col][3 - row] = shape[row][col];
```

Ví dụ với T (`.` biểu thị `' '`):

```text
Trước xoay      Sau xoay
. . . .         . T . .
. T . .         . T T .
T T T .         . T . .
. . . .         . . . .
```

Thuật toán thực hiện 3 giai đoạn:

1. **Transform**: tính `rotated[4][4]` từ hình cũ mà chưa cập nhật hình gốc.
2. **Validate**: duyệt từng ô không rỗng của hình xoay. Nếu ra khỏi khu vực chơi hoặc trùng ô đã cố định (`board[boardY][boardX] != ' '`) thì trả `false` ngay. Phải kiểm tra biên **trước** khi truy cập mảng board.
3. **Commit**: chỉ khi mọi ô hợp lệ mới chép toàn bộ ma trận xoay ngược vào `currentBlock`.

Thiết kế này giúp thao tác xoay có tính **all-or-nothing**: hoặc toàn bộ hình xoay hợp lệ, hoặc hình cũ không đổi. Hàm **không** thay đổi `board`, `x` hay `y`.

**Độ phức tạp:** với ma trận tổng quát `N×N`, thời gian `O(N²)` và bộ nhớ phụ `O(N²)`; vì `N = 4` cố định, cả hai là `O(1)`.

## 4. Edge cases và giới hạn

| Trường hợp | Kết quả |
|---|---|
| Xoay T/I/S/Z/J/L ở vị trí trống | Xoay 90° clockwise |
| Xoay block O | Hình O không đổi (ma trận của source được đặt ở giữa) |
| Xoay 4 lần trong vùng trống | Trở lại ma trận gốc |
| Xoay vượt tường trái/phải/trên/dưới | Trả `false`, giữ shape cũ |
| Xoay chạm block đã cố định | Trả `false`, giữ shape cũ |
| Xoay không hợp lệ | Không làm thay đổi `board` |
| Xoay tại y=0 dẫn tới ô ở hàng biên trên | Bị từ chối; cần rơi sâu hơn để xoay |

**Chưa hỗ trợ:** SRS (*Super Rotation System*) hay **wall kick**, xoay ngược chiều kim đồng hồ, nút giữ để xoay liên tục. Các hướng này có thể bổ sung mà không thay đổi API chính.

### Lưu ý riêng về source nhóm

- File gốc dùng `conio.h`, `kbhit()/getch()`, `_sleep()` và `system("cls")`: phần game console dành cho **Windows**, trong khi `Rotation.h` chỉ dùng C++ chuẩn và có thể được kiểm thử trên macOS/Linux.
- Có thể cần bổ sung kiểm tra vị trí sinh khối để không ghi đè các ô đã được cố định; đó là tính năng game engine độc lập với Rotation.
- Bộ xoay này giữ nguyên khung 4×4 (không tự đổi `x`,`y`), nên một số trường hợp sát tường bị từ chối thay vì tự dịch sang bên như Tetris hiện đại.

## 5. Quick check khi ghép nhóm

- [ ] Source có `#include "Rotation.h"`.
- [ ] `loadBlock()` được gọi mỗi lần sinh block mới.
- [ ] `canMove()`, `block2Board()`, `boardDelBlock()` đều dùng `currentBlock`.
- [ ] `tryRotateClockwise()` chỉ gọi khi hình đang rơi đã được xóa khỏi `board`.
- [ ] Bảy mẫu được chọn từ index `9..15` theo **source hiện tại**, hoặc mảng `blocks` được nhóm chuẩn hóa sau này.
- [ ] Nhấn `w` xoay T và không thể xoay xuyên tường hoặc các khối đã cố định.

## 6. Câu hỏi thường gặp khi thuyết trình

**Tại sao không xoay trực tiếp `blocks[b]`?** Vì nó là template chung. Cần tách *definition* (mẫu) khỏi *instance* (khối đang rơi).

**Tại sao dùng một ma trận tạm?** Để kiểm tra toàn bộ kết quả trước khi cập nhật, tránh trạng thái xoay dở gây lỗi.

**Tại sao khai báo hàm trong `.h`?** Vì dùng `template` để tự suy ra `H`, `W` từ kiểu mảng `board[H][W]`. Định nghĩa trong header giúp compiler instantiate hàm ở nơi được gọi. Cũng thuận tiện cho nhóm: chỉ include một file.

**Tại sao `board` là `const`?** Rotation chỉ đọc trạng thái của những ô đã cố định, không được sửa dữ liệu bàn chơi.

**Tại sao không phải một hàm `void rotateBlock()` như gợi ý ban đầu?** Trả `bool` giúp bên điều khiển game biết thao tác được chấp nhận hay từ chối, thuận tiện thêm âm thanh / UI về sau.
