---
name: pmp-terms-setup
description: Nạp và quản lý thuật ngữ PMP cho hệ thống ôn thuật ngữ (Spaced Repetition 3 mốc) của dự án pmp-test. Dùng khi anh muốn thêm một hoặc nhiều term mới, dịch nghĩa tiếng Việt, sửa nghĩa hoặc ghi chú (context) của term, kiểm tra dữ liệu hay môi trường chạy của phần ôn thuật ngữ, hoặc chuẩn bị một phiên ôn (nạp các term đến hạn vào queue của phiên). Ví dụ "thêm thuật ngữ", "nạp term", "add terms", "sửa context của term", "kiểm tra dữ liệu term", "setup học 20 từ".
allowed-tools: Bash(python pmp.py terms:*)
---

# Setup Skill: nạp thuật ngữ PMP

Skill này lo phần **thiết lập**: môi trường, nạp term mới, sửa ghi chú, và **tạo queue cho phiên ôn** (mục 5). Phần ôn tập là của Skill `pmp-terms-review`. Thiết kế gốc: `term-practice-design.md`; bảng và trường: `DATABASE.md` mục 4.20–4.21.

## Nguyên tắc bắt buộc

- **Không đọc, không ghi trực tiếp** `data/terms.csv` và `data/term_reviews.csv` (kể cả bằng Read, Edit, Write, Grep hay script tự viết). Mọi thao tác đi qua tầng trung gian `python pmp.py terms ...`.
- `context` là **ghi chú của anh** (ví dụ thực tế, liên hệ kiến thức). Không tự bịa context như thể anh viết. Anh không đưa context thì để trống; nếu anh muốn, có thể gợi ý một bản nháp nhưng phải ghi rõ là gợi ý và chờ anh duyệt.
- Trả lời bằng tiếng Việt, giữ nguyên thuật ngữ PMP tiếng Anh. Ngày nói chuyện dùng `dd/mm/yyyy`.
- Không sửa `config.json` (`term_review_gaps_days`, `term_session_max`, `review_cutoff_date`) trừ khi anh yêu cầu.

## 1. Kiểm tra môi trường (khi chạy lần đầu hoặc khi có lỗi)

```
python --version          # cần Python 3.9 trở lên, chỉ thư viện chuẩn
python pmp.py terms check # kiểm tra hai file CSV; mã thoát 1 nếu có lỗi
```

Có `LỖI` thì nêu từng dòng cho anh và hỏi cách sửa; không tự sửa file CSV.

## 2. Nạp term mới (`bulk_add_terms`)

1. Gom danh sách từ anh: `term` (tiếng Anh, bắt buộc), `vietnamese`, `context`.
2. **Dịch tự động:** term nào thiếu `vietnamese` thì điền nghĩa tiếng Việt ngắn, đúng cách dùng trong PMP (ví dụ "Servant leadership" → "Lãnh đạo phục vụ"). Không dịch được chắc chắn thì để trống và nói rõ.
3. Lập JSON dạng danh sách:

   ```json
   [{"term": "Servant leadership", "vietnamese": "Lãnh đạo phục vụ", "context": "ghi chú của anh"}]
   ```

4. **Xem trước** bằng `--dry-run`, cho anh xem bảng (term_id dự kiến, term, nghĩa, context, term nào bị bỏ vì trùng), rồi chờ anh đồng ý:

   ```bash
   python pmp.py terms add --dry-run --file - <<'EOF'
   [ ... JSON ... ]
   EOF
   ```

5. Anh đồng ý thì chạy lại đúng lệnh đó **không có** `--dry-run`.

Cách truyền JSON:

- **Ưu tiên công cụ Bash** với heredoc `<<'EOF'` như trên (giữ được dấu tiếng Việt).
- Không pipe chuỗi tiếng Việt từ PowerShell vào `python` (PowerShell 5.1 làm hỏng dấu). Nếu không dùng được Bash: ghi JSON ra `import/terms-new.json` (thư mục `import/` đã nằm trong `.gitignore`), chạy `python pmp.py terms add --file import/terms-new.json`, xong thì xóa file tạm đó.
- Một term lẻ thì gọn hơn: `python pmp.py terms add --term "..." --vi "..." --context "..."`.
- Anh có sẵn file CSV (cột `term,vietnamese,context`) thì dùng thẳng `--file đường_dẫn.csv`.

Script tự sinh `term_id` (chữ thường, gạch ngang, bỏ dấu), bỏ qua term trùng (không phân biệt hoa thường) và **tất cả hoặc không gì**: một mục lỗi thì không ghi gì. Term mới ở mốc 1, đến hạn ôn ngay hôm nay.

Báo lại cho anh: số term đã thêm, term bị bỏ vì trùng (kèm mã đã có), term chưa có context. Gợi ý ôn ngay bằng Skill `pmp-terms-review`.

## 3. Sửa nghĩa hoặc ghi chú

```
python pmp.py terms edit <term_id> --context "nội dung mới"   # hoặc --vi "...", --term "..."
```

Cho anh xem nội dung mới trước (có thể chạy kèm `--dry-run`), chỉ chạy thật khi anh đồng ý. `term_id` giữ nguyên nên lịch ôn không bị ảnh hưởng. Lệnh sao lưu `terms.csv` vào `data/backup/<ngày>/` trước khi ghi. Anh tự sửa `terms.csv` bằng tay cũng được; sau đó chạy `python pmp.py terms check`.

## 4. Xem nhanh

```
python pmp.py terms list   # mọi term kèm mốc, hạn, số lần đạt
python pmp.py terms due    # term đến hạn hôm nay
```

## 5. Chuẩn bị phiên ôn: tạo queue

Dùng khi anh muốn nạp các term vào một phiên ôn (ví dụ "setup học 20 từ", hoặc vừa thêm term xong và muốn ôn luôn).

1. Lấy các term đến hạn:

   ```
   python pmp.py terms due --json              # tối đa term_session_max term
   python pmp.py terms due --json --limit N    # anh nói rõ số term N cho phiên này
   ```

   `due_total = 0` thì báo không có term đến hạn và dừng; `bad_rows` khác rỗng thì báo anh và chạy `python pmp.py terms check`.
2. **Tạo queue của phiên** từ `terms[]`, giữ nguyên thứ tự script trả về (quá hạn lâu nhất trước). Mỗi mục trong queue ghi: `term_id`, `term`, `stage`, `results`, số lượt đã hỏi trong phiên (ban đầu 0) và đã commit hôm nay chưa (ban đầu chưa).
3. Báo anh ngắn gọn: queue có mấy term, bao nhiêu term quá hạn, còn mấy term (`hidden`) để phiên sau, và term đầu tiên sẽ hỏi (chỉ tên tiếng Anh). **Không** liệt kê nghĩa hay context (đó là đáp án).
4. Phiên ôn chạy theo Skill `pmp-terms-review` trên đúng queue này: term chưa đạt bị đẩy lại cuối queue, phiên kết thúc khi queue rỗng.

Queue chỉ sống trong cuộc trò chuyện hiện tại, **không ghi ra file** (lịch ôn thật vẫn nằm ở `term_reviews.csv`, chỉ đổi qua `terms commit`). Muốn đổi số term mặc định của mọi phiên thì sửa `term_session_max` trong `config.json`, chỉ khi anh yêu cầu.
