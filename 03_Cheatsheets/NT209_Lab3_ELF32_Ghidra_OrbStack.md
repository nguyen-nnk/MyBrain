# NT209 — Lab 03 Cheat Sheet: ELF 32-bit trên Mac M2

> **MyBrain / 03_Cheatsheets** · NT209 System Programming · Lab 3 — Reverse Engineering Basic  
> **Môi trường đã kiểm tra:** macOS Apple Silicon (M2) + OrbStack + Docker CLI + Debian `linux/386` + Ghidra  
> **Nguyên tắc:** Ghidra để *static analysis*; container Linux i386 để *chạy/kiểm chứng* binary.

## 0. TL;DR — Vì sao ta gặp lỗi?

Binary `basic-reverse` là **ELF Linux, x86 32-bit (Intel 80386), dynamically linked**, yêu cầu interpreter `/lib/ld-linux.so.2` và **not stripped**.

| Hiện tượng | Bản chất | Hướng xử lý |
|---|---|---|
| `exec format error` khi chạy trực tiếp trên macOS | macOS ARM64 không chạy ELF Linux x86 trực tiếp | Chạy bằng môi trường Linux i386 |
| `[qemu-i386]: Could not open '/lib/ld-linux.so.2'` trong Ubuntu ARM64 | QEMU dịch lệnh CPU, nhưng thiếu **dynamic loader i386** | Dùng root filesystem/container `linux/386` có loader |
| `docker: command not found` tại `macm2@ubuntu` | Đang ở shell Ubuntu VM, Docker CLI không có trong môi trường đó | Thoát SSH (`exit`), chạy Docker trong terminal **macOS** |
| `chmod: Read-only file system` ở `/lab` | Bind mount nguồn cố tình đặt `:ro` | Copy binary vào `/tmp` |
| `Permission denied` khi chạy `/tmp/basic-reverse` | Thường do mount `/tmp` có `noexec` (kiểm tra với `/proc/mounts`) | Dùng tmpfs có cờ `exec`, sau đó `chmod 755` |

**Nhớ:** CPU emulation (QEMU) ≠ dynamic loader / shared libraries ≠ quyền thực thi filesystem.

## 1. Xác nhận đúng terminal

Chạy ở **terminal macOS** (không chạy trong `ssh ubuntu@orb`):

```bash
uname -s             # Darwin = macOS
orb list             # Kiểm tra machine OrbStack
docker --version     # Kiểm tra Docker CLI
```

> Chỉ copy **nội dung lệnh**, không copy dấu nhắc shell như `>`, `#` hay `macm2@ubuntu:...$`. Dấu `>` của zsh có thể là prompt do lệnh nhập chưa hoàn chỉnh.

## 2. Kiểm tra file và container i386

Thư mục Lab3 được truy cập từ macOS qua filesystem chia sẻ của OrbStack (thay `ubuntu` / `macm2` nếu tên machine/user khác):

```bash
cd ~/OrbStack/ubuntu/home/macm2/Labs/NT209/nt209-reference/Lab/Lab3
file basic-reverse

docker run --rm --platform linux/386 \
  debian:bookworm-slim dpkg --print-architecture
# Kỳ vọng: i386
```

`not stripped` = vẫn còn symbol hữu ích; Ghidra có thể hiển thị một số tên hàm, thuận lợi cho bài đầu tiên.

## 3. Lệnh chạy binary thành công (copy/paste)

Từ terminal **macOS**, đang đứng trong thư mục Lab3 chứa `basic-reverse`:

```bash
docker run --rm -it \
  --platform linux/386 \
  --network none \
  --read-only \
  --tmpfs /tmp:rw,exec,nosuid,nodev,mode=1777 \
  -v "$PWD":/lab:ro \
  -w /lab \
  debian:bookworm-slim sh
```

Bây giờ prompt bên trong container thường là `#`. Chạy:

```sh
cp /lab/basic-reverse /tmp/basic-reverse
chmod 755 /tmp/basic-reverse
/tmp/basic-reverse
```

- `--platform linux/386`: dùng userspace i386; OrbStack hỗ trợ chạy qua emulation trên Apple Silicon.
- `--network none`: không cấp networking cho binary.
- `--read-only`: root filesystem của container ở chế độ read-only.
- `-v "$PWD":/lab:ro`: bảo vệ bản gốc khỏi ghi đè từ container.
- `--tmpfs /tmp:...exec...`: vùng tạm có thể ghi và thực thi; `nosuid,nodev` giảm bớt quyền truy cập không cần thiết.
- `cp` + `chmod`: file được thực thi từ `/tmp`, không sửa file gốc.
- `--rm`: xóa container khi kết thúc; gõ `exit` để thoát.

**Nếu lỗi tiếp:** kiểm tra `grep ' /tmp ' /proc/mounts` và `ls -l /tmp/basic-reverse`. Nếu thiếu shared library, đọc chính xác tên thư viện được báo, không đoán mò.

> Đây là cách ly tương đối để thực hành, **không phải sandbox bảo đảm an toàn tuyệt đối**. Chỉ chạy binary từ nguồn được tin cậy và tránh mount thư mục nhạy cảm của host.

## 4. Ghidra — workflow thay IDA Pro

1. **New Project → Import File**: mở chính file `basic-reverse` (có thể mở từ đường dẫn `~/OrbStack/ubuntu/...` trên macOS).
2. **Analyze**: chấp nhận Auto Analysis, chọn `main` từ **Symbol Tree / Functions**.
3. Đọc song song **Listing** (Assembly) và **Decompiler** (C-like pseudocode).
4. **Window → Defined Strings** / **Search → for Strings**: tìm chuỗi thông báo, truy ngược nơi sử dụng (Xrefs).
5. Lần theo ba nhánh: `hardCode()`, `otherhardCode()`, `userpass()`. Đặt lại tên biến và kiểu dữ liệu khi cần.
6. Tự suy ra điều kiện input hợp lệ → kiểm chứng bằng container i386 → chụp evidence và ghi lại suy luận.

| IDA | Ghidra |
|---|---|
| Functions | Symbol Tree / Functions |
| Disassembly | Listing |
| F5 / Pseudocode | Decompiler panel |
| Strings | Defined Strings / Search for Strings |
| Xrefs | References (phím `X` khi focus phù hợp) |
| Graph | Function Graph |

**Đừng chỉ copy pseudocode:** tại chỗ so sánh input, đọc lệnh `cmp`, `test` và nhánh `je`, `jne`, `jg`, `ja` để hiểu *vì sao* một input được chấp nhận.

## 5. Assembly 32-bit — Mini Cheat Sheet

| Cú pháp (Intel) | Ý nghĩa |
|---|---|
| `mov eax, [ebp-0x14]` | Đọc **giá trị** từ ô nhớ ở `EBP-0x14` |
| `lea eax, [ebp-0x14]` | Tính **địa chỉ** `EBP-0x14` (như `&local`) |
| `push arg` | Đẩy tham số lên stack |
| `call func` | Đẩy return address, chuyển điều khiển sang hàm |
| `ret` | Lấy return address và quay lại |
| `cmp a, b` / `test a, b` | Cập nhật FLAGS để nhảy có điều kiện |
| `je / jne` | Nhảy nếu bằng / khác (ZF = 1 / 0) |
| `jg / ja` | Lớn hơn theo **signed / unsigned** (khác nhau!) |

**Ví dụ:** `EBP = 0x1000`, tại `0x0FEC` chứa `3`:  
`mov eax, [ebp-0x14]` → `EAX = 3`; `lea ebx, [ebp-0x14]` → `EBX = 0x0FEC`.

## 6. Checklist trước buổi thực hành

- [x] Xác nhận file `basic-reverse` là ELF i386, dynamically linked, not stripped.
- [x] Docker CLI hoạt động trong terminal macOS.
- [x] Container `linux/386` trả về `i386`.
- [x] Chạy được binary trong container với `/tmp:exec`.
- [ ] Import binary vào Ghidra và tìm `main()`.
- [ ] Tự giải thích từng method trước khi đối chiếu `solve.py` của khóa trước.

**Tài liệu tham chiếu:** [Lab3 (đề / binary / báo cáo / solve)](https://github.com/khangtictoc/NT209.M21.ANTN-System-Programming/tree/main/Lab/Lab3).

---
*Quick mental model: **ELF file → architecture → interpreter & libraries → filesystem permissions → program execution → static/dynamic analysis**.*
