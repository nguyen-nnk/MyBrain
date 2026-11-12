# Neovim Cheat Sheet — Terminal-First Coding

> **MyBrain / 04_NeoVim** · macOS Apple Silicon · C / C++ / Assembly · DSA  
> *Learn the grammar, not just the keybindings.*  
> **Scope:** Default Neovim commands unless explicitly stated. No plugin required.

[![Neovim](https://img.shields.io/badge/Editor-Neovim-57A143?logo=neovim&logoColor=white)](https://neovim.io/)
![Platform](https://img.shields.io/badge/Platform-macOS%20ARM64-333333)
![Focus](https://img.shields.io/badge/Focus-DSA%20%7C%20C%20%7C%20C%2B%2B%20%7C%20ASM-blue)

**Jump to:** [Survival](#0-survival-kit--học-đầu-tiên) · [Modes](#1-modes--chế-độ) · [Navigation](#2-navigation--di-chuyển) · [Editing](#4-editing--thao-tác-sửa) · [Text objects](#5-the-vim-grammar--text-objects) · [Search](#6-search--replace) · [Files](#8-files--buffers--windows) · [DSA workflow](#12-workflow-c--c--assembly-trên-terminal) · [Diagnostic](#13-system-diagnostic--macos)

---

## Legend — cách đọc phím

| Ký hiệu | Ý nghĩa |
|:--|:--|
| `<Esc>` | Phím Escape; quay về Normal mode |
| `<C-r>` | Giữ Control và nhấn `r` (không phải gõ chuỗi chữ C-r) |
| `<CR>` | Enter |
| `gg`, `dd`, `ciw` | Nhấn lần lượt từng phím |
| `{x}`, `{motion}`, `{N}` | Thay bằng ký tự, chuyển động hoặc số thích hợp |
| `[N]` | Số lần lặp tùy chọn; ví dụ `5j` |
| `N` / `I` / `V` / `C` | Normal / Insert / Visual / Command-line mode |
| `★` | Phím cần thuộc trong tuần đầu |

> **Case matters:** `i` khác `I`; `a` khác `A`. Với phím trong bảng, mặc định bắt đầu ở **Normal mode**, trừ khi ghi khác. Các lệnh bắt đầu bằng `:` phải nhấn Enter để thực thi.

## 0. Survival Kit — học đầu tiên

| Phím | Tác dụng | Mode |
|:--|:--|:--:|
| `i` ★ | Bắt đầu gõ trước con trỏ | N → I |
| `<Esc>` ★ | Thoát về Normal | I/V → N |
| `h j k l` ★ | Trái, xuống, lên, phải | N |
| `:w` ★ | Lưu file | C |
| `:q` ★ | Thoát (nếu không có thay đổi chưa lưu) | C |
| `:wq` ★ | Lưu và thoát | C |
| `:q!` ★ | Thoát, bỏ thay đổi chưa lưu | C |
| `u` ★ | Undo | N |
| `<C-r>` ★ | Redo | N |
| `:help {topic}` ★ | Tra cứu help tích hợp | C |

**Exit emergency:** nhấn `<Esc>`, gõ `:q!`, nhấn Enter. Lệnh này **bỏ những sửa đổi chưa lưu**, không xóa file gốc.

## 1. Modes — chế độ

| Phím | Chức năng | Mode |
|:--|:--|:--:|
| `i` ★ / `a` ★ | Insert trước / sau con trỏ | N |
| `I` / `A` ★ | Insert tại ký tự không trắng đầu dòng / cuối dòng | N |
| `o` ★ / `O` | Mở dòng mới bên dưới / bên trên rồi Insert | N |
| `v` ★ | Visual chọn theo ký tự | N |
| `V` | Visual chọn cả dòng | N |
| `<C-v>` | Visual Block: chọn cột, khối | N |
| `:` ★ | Vào Ex command-line | N |
| `R` | Replace mode (ghi đè khi gõ) | N |
| `<Esc>` ★ | Về Normal | I/V/C |

**Mental model:** Normal = *ra lệnh*; Insert = *gõ nội dung*; Visual = *chọn*; `:` = *thực thi Ex command*.

## 2. Navigation — di chuyển

| Phím | Tác dụng | Ưu tiên |
|:--|:--|:--:|
| `h` / `l` | Trái / phải một ký tự | ★ |
| `j` / `k` | Xuống / lên một dòng | ★ |
| `w` / `b` / `e` | Từ tiếp theo / đầu từ trước / cuối từ | ★ |
| `W` / `B` / `E` | Tương tự nhưng WORD phân tách theo khoảng trắng | |
| `0` / `^` / `$` | Đầu dòng tuyệt đối / ký tự khác trắng đầu tiên / cuối dòng | ★ |
| `gg` / `G` | Đầu file / cuối file | ★ |
| `{N}G`, `:{N}` | Đến dòng N (ví dụ `42G`, `:42`) | ★ |
| `{N}j` / `{N}k` | Di chuyển N dòng | ★ |
| `%` | Đến dấu ngoặc tương ứng `()[]{}` (tùy ngữ cảnh) | ★ |
| `f{x}` / `F{x}` | Tìm ký tự x tới trước / lùi trên cùng dòng | |
| `t{x}` / `T{x}` | Đến ngay trước / ngay sau ký tự x | |
| `;` / `,` | Lặp lại tìm ký tự / tìm ngược chiều | |
| `{` / `}` | Lùi / tiến một đoạn văn (thường cách bằng dòng trống) | |
| `<C-d>` / `<C-u>` | Cuộn nửa trang xuống / lên | ★ |
| `<C-f>` / `<C-b>` | Cuộn nguyên trang xuống / lên | |
| `zz` | Đưa dòng hiện tại ra giữa màn hình | ★ |
| `<C-o>` / `<C-i>` | Nhảy về vị trí cũ / đi tới vị trí mới hơn | |

**C++ tip:** Đứng trên `{` hoặc `(` rồi bấm `%` để lần đến dấu đóng. Cực hữu ích khi đọc hàm dài hay vòng lặp lồng nhau.

## 3. Insert & quick changes — nhập và sửa nhanh

| Phím | Tác dụng |
|:--|:--|
| `i` / `a` | Gõ trước / sau con trỏ |
| `I` / `A` ★ | Gõ tại đầu nội dung / cuối dòng |
| `o` / `O` ★ | Mở dòng mới |
| `s` / `S` | Thay một ký tự / thay cả dòng và vào Insert |
| `r{x}` ★ | Thay một ký tự bằng x, **không vào Insert** |
| `cw` | Thay từ vị trí con trỏ đến cuối từ |
| `ciw` ★ | Thay toàn bộ từ dưới con trỏ |
| `C` | Thay từ con trỏ đến cuối dòng |

## 4. Editing — thao tác sửa

| Phím | Tác dụng | Ưu tiên |
|:--|:--|:--:|
| `x` ★ | Xóa một ký tự tại con trỏ | ★ |
| `dd` ★ | Xóa (cut) dòng hiện tại | ★ |
| `dw` | Xóa theo motion `w` (thường gồm khoảng trắng phía sau) | |
| `diw` ★ | Xóa từ đang đứng, không lấy khoảng trắng xung quanh | ★ |
| `D` / `d$` | Xóa từ con trỏ tới hết dòng | |
| `yy` ★ | Yank (copy) dòng hiện tại | ★ |
| `yw` / `yiw` | Yank theo motion / yank nội dung từ | |
| `p` / `P` ★ | Paste sau / trước vị trí tương ứng | ★ |
| `cc` | Thay toàn bộ dòng, chuyển Insert | |
| `J` | Ghép dòng sau vào dòng hiện tại | |
| `>>` / `<<` ★ | Thụt vào / lùi vào một cấp | ★ |
| `==` | Re-indent dòng theo indent expression hiện tại | |
| `u` / `<C-r>` ★ | Undo / redo | ★ |
| `.` ★ | Lặp lại thay đổi gần nhất | ★ |
| `~` | Đảo hoa/thường ký tự | |

**Example:** `3dd` xóa 3 dòng; `2yy` copy 2 dòng; `4p` paste nội dung register 4 lần (kiểm tra trước vì có thể nhân bản nhiều dòng).

## 5. The Vim Grammar — text objects

**Công thức nền tảng:** `[count] + operator + motion/text object`.

| Thành phần | Ví dụ | Giải thích |
|:--|:--|:--|
| Operator | `d` / `c` / `y` | Delete / change / yank |
| Motion | `w` / `$` / `}` | Từ tiếp / cuối dòng / đoạn tiếp |
| Text object | `iw` / `i(` / `a{` | Bên trong từ / ngoặc tròn / cả khối ngoặc nhọn |
| Count | `2`, `3`, ... | Số lần/đơn vị |

| Phím | Ý nghĩa / Use case |
|:--|:--|
| `diw` / `ciw` ★ | Xóa / đổi nội dung một từ |
| `ci(` hoặc `ci)` ★ | Sửa phần **bên trong** cặp `(...)` |
| `di{` / `ci{` ★ | Xóa / sửa bên trong block `{...}` |
| `da(` / `da{` | Xóa **bao gồm** cả dấu ngoặc |
| `yi"` / `ci"` | Copy / thay nội dung trong cặp dấu ngoặc kép |
| `vip` | Chọn đoạn văn hiện tại |
| `d2w` | Xóa qua hai motion `w` |

> `i` = **inner** (không lấy delimiter); `a` = **around** (thường gồm delimiter). Với C++: `ci(` để sửa arguments, `ci{` để sửa nội dung block. Có thể đặt con trỏ bên trong cặp delimiter mà không cần ngay tại dấu ngoặc.

## 6. Search & Replace

| Lệnh | Tác dụng |
|:--|:--|
| `/pattern<CR>` ★ | Tìm xuôi |
| `?pattern<CR>` | Tìm ngược |
| `n` / `N` ★ | Tới match kế / match ngược chiều |
| `*` / `#` | Tìm từ dưới con trỏ xuôi / ngược |
| `:noh` | Tắt highlight tìm kiếm hiện tại |
| `:s/old/new/` | Thay occurrence đầu tiên trên dòng |
| `:s/old/new/g` | Thay tất cả occurrence trên dòng |
| `:%s/old/new/g` ★ | Thay tất cả occurrence trong file |
| `:%s/old/new/gc` ★ | Thay cả file, **hỏi xác nhận** từng match |

**Safety:** với refactor tên biến, ưu tiên bản có `c` để tránh thay nhầm trong comment/string; Vim search dùng pattern riêng (không hoàn toàn giống regex của mọi ngôn ngữ).

## 7. Visual Mode

| Phím | Tác dụng |
|:--|:--|
| `v` / `V` / `<C-v>` | Chọn theo ký tự / dòng / khối |
| `y` / `d` / `c` | Copy / xóa / thay lựa chọn |
| `>` / `<` | Tăng / giảm indent vùng được chọn |
| `gv` | Chọn lại vùng Visual gần nhất |
| `<Esc>` | Bỏ chọn |
| `<C-v>` → chọn cột → `I` → gõ → `<Esc>` | Chèn cùng tiền tố vào nhiều dòng (Visual Block; thay đổi có thể xuất hiện sau Escape) |

## 8. Files, Buffers & Windows

| Lệnh | Tác dụng |
|:--|:--|
| `:e path/to/file.cpp` ★ | Mở file trong buffer |
| `:w` / `:wq` / `:q!` ★ | Lưu / lưu rồi thoát / thoát bỏ sửa |
| `:x` | Lưu nếu cần rồi thoát |
| `:ls` / `:buffers` | Liệt kê buffer |
| `:bn` / `:bp` | Buffer kế / buffer trước |
| `:b {N}` | Chuyển sang buffer N |
| `:bd` | Xóa buffer khỏi danh sách (lưu trước nếu có sửa đổi) |
| `<C-^>` | Chuyển qua lại giữa hai buffer (cũng có thể `<C-6>`) |
| `:sp` / `:vsp` ★ | Chia cửa sổ ngang / dọc |
| `<C-w>h/j/k/l` ★ | Chuyển giữa các split |
| `<C-w>=` | Cân bằng kích cỡ split |
| `<C-w>q` | Đóng window hiện tại |
| `:tabnew` / `gt` / `gT` | Tab mới / tab tiếp / tab trước |
| `:terminal` | Mở terminal tích hợp |
| `<C-\><C-n>` | Trong terminal-mode của Neovim: quay về Normal |

**Phân biệt:** *buffer* = nội dung file đã mở; *window* = vùng nhìn vào buffer; *tab* = bố cục của một hoặc nhiều window. Không phải mỗi tab tương ứng một file.

## 9. Marks, Registers, Macros

| Phím | Tác dụng |
|:--|:--|
| `ma` / `'a` | Đánh dấu `a` / nhảy về dòng của mark |
| `\`a` | Nhảy về đúng vị trí mark a |
| `"ayy` | Yank một dòng vào register a |
| `"ap` | Paste register a |
| `:reg` | Xem registers |
| `qa` → thao tác → `q` | Ghi macro vào register a |
| `@a` / `@@` | Chạy macro a / chạy lại macro vừa chạy |
| `5@a` | Chạy macro a 5 lần |

**Practical:** một macro có thể xử lý hàng loạt dòng có cấu trúc giống nhau; hãy kiểm tra trên 1 dòng trước khi lặp.

## 10. Folding & Viewing (optional)

| Phím / lệnh | Tác dụng |
|:--|:--|
| `zc` / `zo` | Fold đóng / mở tại con trỏ (cần fold đã có) |
| `za` | Toggle fold |
| `zM` / `zR` | Đóng / mở các fold |
| `:set number` | Hiện số dòng |
| `:set relativenumber` | Số dòng tương đối |
| `:set nowrap` / `:set wrap` | Tắt / bật wrap |
| `:set list` | Hiện whitespace đặc biệt |
| `:set paste?` | Hỏi giá trị option `paste` |
| `<C-g>` | Thông tin file và vị trí con trỏ |

## 11. Built-in Neovim vs Plugins

| Lệnh | Có sẵn trong Neovim gốc? | Ghi chú |
|:--|:--:|:--|
| `:help`, `:checkhealth` | ✅ | Tra cứu và kiểm tra trạng thái |
| `:terminal` | ✅ | Terminal tích hợp |
| `:!{shell-command}` | ✅ | Chạy shell, ví dụ `:!pwd` |
| `:r !{shell-command}` | ✅ | Chèn output shell sau dòng hiện tại |
| `:set number` | ✅ | Thay đổi option phiên hiện tại |
| `gd`, `grr`, `grn` cho LSP | ⚠️ Phụ thuộc cấu hình / phiên bản | Cần LSP client + server và keymap thích hợp; không mặc định giả định hoạt động |
| `:Lazy` / `:Mason` | ❌ | Lệnh của plugin manager/tool installer riêng |
| `<leader>ff` / `<leader>fg` | ❌ | Keymap thường do cấu hình/plugin tạo (không phải chuẩn gốc) |

**Nguyên tắc bootcamp:** làm chủ motions + operators + file workflow trước, cấu hình LSP/plugin sau.

## 12. Workflow C / C++ / Assembly trên terminal

### A. DSA C++ — terminal-first

```bash
mkdir -p ~/neovim-bootcamp
cd ~/neovim-bootcamp
nvim main.cpp
# Sau khi lưu & thoát:
clang++ -std=c++17 -Wall -Wextra -g main.cpp -o main
./main
```

> Nếu muốn dùng GCC từ Homebrew, cần chọn đúng compiler được cài (ví dụ `g++-15`); trên macOS, `g++` có thể chỉ là alias/driver của Apple Clang. Kiểm tra bằng `g++ --version`.

### B. C systems programming

```bash
nvim hello.c
clang -std=c11 -Wall -Wextra -g hello.c -o hello
./hello
lldb ./hello
```

### C. Assembly / reverse engineering

```bash
nvim hello.s
# Chỉ assemble object khi source dùng đúng cú pháp/kiến trúc target:
clang -c hello.s -o hello.o
file hello.o
otool -tvV hello.o
```

> Apple Silicon mặc định hướng tới ARM64 Mach-O. Code AT&T x86 / Linux syscall `int 0x80` trong NT209 **không thể mặc định build/run y hệt** trên macOS ARM64; dùng môi trường Linux x86 phù hợp nếu cần.

### D. Mở terminal trong Neovim

```vim
:terminal
```

Sau đó trong terminal buffer: `<C-\><C-n>` để ra Normal, rồi `<C-w>h/j/k/l` để sang split khác.

## 13. System Diagnostic — macOS

**Chạy tại repo root:**

```bash
bash 04_NeoVim/diagnostic.sh
```

Hoặc chỉ kiểm tra Neovim gốc (không load cấu hình cá nhân):

```bash
nvim --clean
```

Trong Neovim: `:checkhealth` để xem các vấn đề hệ thống/plugin. Để xem đường dẫn config đang dùng: `:echo stdpath('config')`.

Script `diagnostic.sh` **không sửa cấu hình, không cài phần mềm, không gửi thông tin lên mạng**; nó in kiến trúc CPU, Neovim, vị trí config, toolchain và những công cụ tùy chọn. Trước khi chia sẻ output công khai, hãy kiểm tra lại các đường dẫn chứa tên tài khoản cá nhân.

## 14. Day 1 — practice checklist

- [ ] Mở `nvim --clean` và thoát bằng `:q`
- [ ] Tạo `main.cpp` với `i`, lưu bằng `:w`
- [ ] Di chuyển qua 5 dòng bằng `5j`, tới cuối file bằng `G`
- [ ] Đổi một biến với `ciw`, undo bằng `u`, redo bằng `<C-r>`
- [ ] Xóa 1 dòng bằng `dd`, hoàn tác bằng `u`
- [ ] Tìm `main` bằng `/main` rồi `n`
- [ ] Nhảy giữa cặp `{` và `}` bằng `%`
- [ ] Lưu & thoát `:wq`, biên dịch và chạy bằng `clang++`
- [ ] Chạy `bash 04_NeoVim/diagnostic.sh` từ repo root

**Micro-challenge:** mở một file C++ có vòng `for`, dùng `ci(` để thay điều kiện/vòng lặp; `u` để phục hồi. Không dùng chuột.

---

### References & attribution

- [Neovim Cheatsheet](https://neovimcheatsheet.com/) — tham khảo cách tổ chức theo nhóm lệnh; bảng và diễn giải ở đây được biên soạn lại theo hướng DSA/low-level.
- [Neovim Official Quick Reference](https://neovim.io/doc/user/quickref/) — nguồn đối chiếu phím.
- [Neovim User Manual](https://neovim.io/doc/user/) — chi tiết về buffers, motions, change, Ex commands.

*Last reviewed: 2026-11-12 · Cheat sheet ưu tiên thao tác phổ biến, không phải toàn bộ Neovim API.*
