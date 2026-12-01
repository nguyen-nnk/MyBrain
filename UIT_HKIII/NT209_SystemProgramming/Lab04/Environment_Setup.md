# NT209 — Lab 04: Environment Setup

> macOS Apple Silicon (M2) · Ghidra · OrbStack Ubuntu · QEMU i386 · GDB Multiarch  
> Phạm vi: chuẩn bị công cụ, import binary và kiểm tra môi trường thực thi. Không bao gồm phân tích hoặc lời giải các phase.

## 1. Chuẩn bị binary trên macOS

Mở iTerm2:

```bash
mkdir -p ~/Documents/SecurityLab/NT209/Lab04
cd ~/Documents/SecurityLab/NT209/Lab04
```

Sao chép file `nt209-uit-bomb` được giảng viên cung cấp vào thư mục này. Có thể kéo file từ Finder vào Terminal để lấy đường dẫn chính xác.

```bash
# Thay /path/to/ bằng đường dẫn thực tế của file nguồn
cp "/path/to/nt209-uit-bomb" ./bomb
chmod +x bomb
ls -lh bomb
file bomb
shasum -a 256 bomb
```

Kỳ vọng: ELF 32-bit, Intel 80386, dynamically linked. Giữ nguyên file nguồn; chỉ thao tác trên bản sao.

## 2. Khởi động Ghidra (macOS)

```bash
open -a Ghidra
```

Nếu không tìm thấy ứng dụng, tìm launcher:

```bash
find /Applications /opt/homebrew -iname ghidraRun 2>/dev/null
```

Chạy launcher theo đường dẫn tìm được, hoặc tải Ghidra từ [trang chính thức](https://github.com/NationalSecurityAgency/ghidra/releases) và làm theo yêu cầu JDK của phiên bản đó nếu chưa cài.

Trong Ghidra:

1. File → New Project → Non-Shared Project.
2. Đặt tên project: `NT209_Lab04`.
3. File → Import File → chọn `~/Documents/SecurityLab/NT209/Lab04/bomb` (mở thư mục Home trong hộp thoại).
4. Kiểm tra format ELF và language x86 little-endian 32-bit; giữ cấu hình tự nhận diện nếu đúng.
5. Double-click binary → Analyze? → Yes → Analyze.
6. Symbol Tree → Functions → main. Mở Listing và Decompiler.

## 3. Khởi động OrbStack

Trong tab iTerm2 khác, trên macOS:

```bash
open -a OrbStack
orb list
orb -m ubuntu
```

Thay `ubuntu` bằng tên máy Linux thực tế. Nếu chỉ dùng máy mặc định, có thể chạy `orb`.

Từ đây, các lệnh chạy **trong Ubuntu**:

```bash
uname -m
dpkg --print-architecture
cat /etc/os-release

mkdir -p ~/NT209/Lab04
cd ~/NT209/Lab04

cp /mnt/mac/Users/macm2/Documents/SecurityLab/NT209/Lab04/bomb .
chmod +x bomb
file bomb
sha256sum bomb
```

Đường dẫn chia sẻ trên máy Mac mẫu là `/mnt/mac/Users/macm2/Documents/SecurityLab/NT209/Lab04/bomb`. Nếu khác, sửa theo tên tài khoản macOS; nếu mount không có, kiểm tra `ls /mnt/mac` hoặc chuyển file bằng phương thức chia sẻ khác.

Thử chạy trực tiếp:

```bash
./bomb
```

Nếu hiện lời chào và chờ input, nhấn Ctrl+C để thoát. Nếu không chạy được, chuyển sang bước QEMU.

## 4. Chuẩn bị QEMU i386 (Ubuntu ARM64)

Kiểm tra trước để tránh cài lại:

```bash
command -v qemu-i386
command -v gdb-multiarch
ls -l /usr/i686-linux-gnu/lib/ld-linux.so.2
```

Nếu thiếu công cụ/thư viện, trên Ubuntu ARM64:

```bash
sudo apt update
sudo apt install -y qemu-user libc6-i386-cross gdb-multiarch binutils file
```

Tên package và đường dẫn thư viện có thể phụ thuộc bản Ubuntu. Nếu cần, kiểm tra bằng `apt-cache policy libc6-i386-cross` và `dpkg -L libc6-i386-cross`.

```bash
qemu-i386 --version
find /usr/i686-linux-gnu -name ld-linux.so.2
cd ~/NT209/Lab04
qemu-i386 -L /usr/i686-linux-gnu ./bomb
```

Nếu chương trình chờ input, môi trường chạy đã sẵn sàng. Nhấn Ctrl+C để thoát.

## 5. Khởi động GDB (tùy chọn)

Terminal 1 — Ubuntu, tại thư mục Lab04:

```bash
qemu-i386 -L /usr/i686-linux-gnu -g 1234 ./bomb
```

Terminal 2 — cùng máy Ubuntu:

```bash
cd ~/NT209/Lab04
gdb-multiarch ./bomb
```

Trong GDB:

```gdb
set architecture i386
set disassembly-flavor intel
target remote localhost:1234
break main
continue
info registers
quit
```

Không mở cổng debugger ra Internet. Nếu cổng 1234 đã được sử dụng, chọn một cổng khác và sửa ở cả hai terminal. Dừng phiên QEMU sau khi kết thúc debug.

## 6. Troubleshooting

| Lỗi | Xử lý |
| --- | --- |
| Permission denied | `chmod +x bomb`; kiểm tra quyền và mount |
| Exec format error | Dùng QEMU i386 trong Linux nếu binary là ELF x86 32-bit |
| Could not open /lib/ld-linux.so.2 | Kiểm tra gói libc6-i386-cross và prefix `-L` |
| qemu-i386: command not found | Cài qemu-user trong Ubuntu |
| GDB không kết nối | Kiểm tra QEMU đang chờ, cổng và hai terminal thuộc cùng máy Linux |
| Không thấy file ở /mnt/mac | Kiểm tra đường dẫn chia sẻ hoặc sao chép file vào VM |

## 7. Bố trí workspace

| Công cụ | Thao tác |
| --- | --- |
| Ghidra | Mở project NT209_Lab04 và binary |
| iTerm2 — pane 1 | Ubuntu / QEMU |
| iTerm2 — pane 2 | Ubuntu / GDB hoặc terminal ghi chú |
| Neovim | `nvim notes.md` (nếu đã cài) |

Phím iTerm2: Cmd+D chia dọc; Cmd+Shift+D chia ngang; Cmd+T mở tab mới.

## 8. Preflight checklist

- [ ] Đã sao chép binary và ghi SHA-256.
- [ ] Ghidra import và auto-analyze thành công.
- [ ] Mở được main trong CodeBrowser.
- [ ] Truy cập được Ubuntu qua OrbStack.
- [ ] Binary chạy đến màn hình chờ input (trực tiếp hoặc QEMU).
- [ ] GDB kết nối và dừng tại main (tùy chọn).

Chỉ chạy binary bài thực hành trong môi trường Linux kiểm soát, không dùng sudo để chạy binary. Không đưa binary được giao, thông tin cá nhân hoặc đáp án lên repo công khai nếu chưa được phép.

## Tham khảo

- [NT209 Lab 4 — tài liệu khóa trước](https://github.com/khangtictoc/NT209.M21.ANTN-System-Programming/tree/main/Lab/Lab4)
- [Ghidra](https://ghidra.re/)
- [OrbStack Documentation](https://docs.orbstack.dev/)
- [QEMU Documentation](https://www.qemu.org/docs/master/user/main.html)

Đề gốc dùng IDA Pro trên Windows và Linux; workflow trên chọn Ghidra + OrbStack phù hợp Apple Silicon. Remote debugging là tùy chọn. Các lệnh cần được kiểm chứng trên máy thực hành; nếu giảng viên yêu cầu IDA, tuân theo yêu cầu đó.
