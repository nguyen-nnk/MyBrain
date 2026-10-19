# Bài 09 - Merge Sort danh sách sản phẩm

**Chủ đề:** Merge sort + comparator nhiều điều kiện · **Độ khó:** Trung bình

## Vấn đề

Cho danh sách `n` sản phẩm, mỗi sản phẩm gồm **mã** (số nguyên), **tên** (chuỗi không chứa khoảng trắng) và **giá** (số nguyên). Hãy sắp xếp danh sách bằng thuật toán **Merge Sort** theo quy tắc:

- Tăng dần theo giá.
- Nếu cùng giá thì tăng dần theo mã.

## Input

- Dòng đầu chứa số nguyên `n`.
- `n` dòng tiếp theo, mỗi dòng gồm: mã, tên, giá (cách nhau bởi khoảng trắng).

## Output

- In ra `n` dòng, mỗi dòng gồm mã, tên, giá của một sản phẩm theo thứ tự đã sắp xếp.

## Ràng buộc

- `1 ≤ n ≤ 10^5`
- `1 ≤ mã ≤ 10^9`, các mã đôi một khác nhau.
- `0 ≤ giá ≤ 10^9`
- Tên gồm tối đa 20 ký tự, không chứa khoảng trắng.

## Sample 1

Input

```
3
3 Sua 20000
1 Banh 15000
2 Keo 20000
```

Output

```
1 Banh 15000
2 Keo 20000
3 Sua 20000
```

## Sample 2

Input

```
4
10 A 500
20 B 300
30 C 500
40 D 100
```

Output

```
40 D 100
20 B 300
10 A 500
30 C 500
```

## Sample 3

Input

```
1
7 Nuoc 5000
```

Output

```
7 Nuoc 5000
```

## Gợi ý

Tự cài đặt Merge Sort theo nguyên lý chia để trị: chia mảng làm đôi, sắp xếp từng nửa rồi trộn (merge) hai nửa đã sắp xếp. Khi trộn, so sánh giá trước, nếu bằng thì so sánh mã. Không dùng `sort()`.

[IT003.R12.1] Assignment 2  

7 problems with a total score of 70

|#|Problem|Score|
|---|---|---|
|1|[merge.2.sorted.subarray](https://khmt.uit.edu.vn/wecode25/it00x/assignment/1756/1521)|10|
|2|[MergeSort](https://khmt.uit.edu.vn/wecode25/it00x/assignment/1756/860)|10|
|3|[Merge Sort danh sách sản phẩm](https://khmt.uit.edu.vn/wecode25/it00x/assignment/1756/2349)|10|
|4|[QuickSort (descending)](https://khmt.uit.edu.vn/wecode25/it00x/assignment/1756/2050)|10|
|5|[Bài 08 - Quick Sort điểm thi](https://khmt.uit.edu.vn/wecode25/it00x/assignment/1756/2348)|10|
|6|[Chenh Lech Nho Nhat](https://khmt.uit.edu.vn/wecode25/it00x/assignment/1756/1515)|10|
|7|[Honor Roll Integrity](https://khmt.uit.edu.vn/wecode25/it00x/assignment/1756/2660)|10|

Submit

upload source code

C++ (1s, 50MB ) Python 3 (2s, 50MB ) C (0.5s, 50MB ) Java (0.5s, 50MB ) Free Pascal (0.5s, 50MB ) Select language

[Code editor](https://khmt.uit.edu.vn/wecode25/it00x/submissions/create/assignment/1756/problem/2349)