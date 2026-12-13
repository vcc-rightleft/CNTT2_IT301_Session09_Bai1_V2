# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Phan Đức Anh — Mã sinh viên: B24DTCN302.

| Hàm | Trường hợp biên đã thử | Test bổ sung có AI hỗ trợ | Kết quả với bản AI ban đầu | Quyết định đề xuất | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `remove_all` | Rỗng, trùng đầu, trùng cuối, trùng liên tiếp, tất cả trùng, một node, không có mã | `test_em_remove_empty`, `test_em_remove_head`, `test_em_remove_tail`, `test_em_remove_adjacent`, `test_em_remove_all_match`, `test_em_remove_single`, `test_em_remove_missing`, `test_em_remove_adjacent_tail` | Trùng cuối: `AttributeError: 'NoneType' object has no attribute 'next'`. Trùng liên tiếp và trùng liên tiếp cuối: `AssertionError: assert 1 == 2`. Các test còn lại xanh. | Sửa | `prev = prev.next` chạy kể cả sau khi xóa, làm bỏ sót node hoặc đưa `prev` về `None`. Chuyển dòng này vào `else`; khi xóa node cuối, cập nhật `board.tail = prev`. | 8 test đều xanh; kiểm tra cả `head`, `tail`, `size` và thứ tự node. |
| `count_with_prefix` | Rỗng, một node, khớp ở đầu/cuối, khớp liền nhau, tất cả khớp, không khớp | `test_em_count_prefix_edges` | Xanh | Giữ | Duyệt từ `head`, dùng `startswith`, không thay đổi bảng tin. | Xanh |
| `oldest` | Rỗng, một node, sau khi xóa node cuối | `test_em_oldest_empty`, `test_em_oldest_single`, `test_em_oldest_after_remove` | Rỗng: `AttributeError: 'NoneType' object has no attribute 'value'`. Test một node xanh; test sau xóa thất bại do lỗi `remove_all`. | Sửa | `return board.tail.value` chưa kiểm tra `tail is None`. Thêm điều kiện để trả `None` khi rỗng. | 3 test đều xanh. |

## Kết quả kiểm thử

Lệnh: `python -m pytest -q test_ai_bang_tin.py`

- Trước khi bổ sung test: `4 passed`.
- Sau khi bổ sung test, trước khi sửa mã: `5 failed, 11 passed`.
- Sau khi sửa mã: `16 passed`.

## Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Các test ban đầu chưa bao phủ việc xóa node cuối, xóa các node trùng liên tiếp và đọc thông báo cũ nhất khi bảng rỗng. Vì thế, lỗi cập nhật con trỏ và lỗi truy cập `None` không bị phát hiện.

## Nhật ký sử dụng AI

- Câu lệnh đã gửi: Người dùng gửi đề IT-301 Session 08, tệp starter ZIP và nhận xét về phần A, B chưa hoàn thành và nhật ký còn placeholder. ChatGPT được dùng để phân tích mã và hỗ trợ kiểm thử, sửa phần C.
- Bằng chứng phản biện mã AI ban đầu: `test_em_remove_adjacent`, `test_em_remove_tail` và `test_em_oldest_empty` cho thấy các kết quả sai hoặc ngoại lệ như bảng trên.
- Phần kiểm thử và sửa mã trong bản nháp do ChatGPT hỗ trợ thực hiện; không khẳng định sinh viên đã tự viết hoặc tự chạy các test này.
- Điểm phản biện đối với mã AI ban đầu: kết luận “test đều xanh” chưa đủ để chứng minh mã đúng. Các test bổ sung đã phát hiện lỗi nêu trong bảng. Đây là phân tích có AI hỗ trợ, chưa phải nhận xét cá nhân được sinh viên xác nhận.

## Kiểm thử tổng hợp bản tham khảo

- `python -m pytest -q test_bang_tin.py test_ai_bang_tin.py`: 24 passed.
