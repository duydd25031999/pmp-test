---
name: pmp-terms-review
description: Dẫn dắt một phiên ôn thuật ngữ PMP dạng đối thoại theo lịch Spaced Repetition (3 mốc, +7 và +14 ngày) của dự án pmp-test - lấy các term đến hạn vào một queue, hỏi sâu từng term một dựa trên ghi chú cá nhân (context), đánh giá đạt / chưa đạt, chờ anh xác nhận rồi mới ghi kết quả; term chưa đạt bị đẩy lại cuối queue, phiên kết thúc khi queue rỗng. Dùng khi anh nói "ôn thuật ngữ", "ôn term", "review terms", "kiểm tra thuật ngữ hôm nay" hoặc gọi /pmp-terms-review.
allowed-tools: Bash(python pmp.py terms:*)
---

# Review & Evaluation Skill: phiên ôn thuật ngữ PMP

Skill này chỉ lo **dẫn dắt phiên ôn và đánh giá**. Nạp term mới, sửa dữ liệu là của Skill `pmp-terms-setup`. Thiết kế gốc: `term-practice-design.md`; lịch: `DATABASE.md` mục 4.21.

## Nguyên tắc bắt buộc

- **Không đọc, không ghi trực tiếp** `data/terms.csv`, `data/term_reviews.csv`. Lấy dữ liệu bằng `python pmp.py terms due --json`, ghi kết quả bằng `python pmp.py terms commit`.
- **Từng term một**, không gộp nhiều term vào một câu hỏi.
- **Không commit khi anh chưa xác nhận** kết quả của term đó. Anh dừng giữa chừng thì chỉ những term đã xác nhận mới được ghi.
- **Phiên chạy theo queue** (mục 1): term chưa đạt bị đẩy lại cuối queue và được hỏi lại trong cùng phiên; **phiên kết thúc khi queue rỗng** (hoặc khi anh chủ động dừng).
- **Mỗi term chỉ commit một lần trong phiên, ở lượt hỏi đầu tiên.** Lượt hỏi lại chỉ để học trong phiên, không commit (script cũng chặn ghi hai lần một ngày; không tự thêm `--force`).
- Tiếng Việt, giữ nguyên thuật ngữ PMP tiếng Anh; ngày dùng `dd/mm/yyyy`.
- Anh hay sai vì **đọc sai ý câu hỏi** hơn là thiếu kiến thức (đáp án chọn thường là việc đúng nhưng sai thời điểm, sai cấp, hoặc dính bẫy từ khóa). Câu hỏi tình huống nên buộc anh nói ra "câu hỏi thực chất là gì" trước khi trả lời.

## 1. Khởi tạo queue và nạp context

Nếu trong cuộc trò chuyện này Skill `pmp-terms-setup` đã tạo queue cho phiên hôm nay (mục 5 của Skill đó), dùng luôn queue đó. Chưa có thì tự tạo theo cùng cách:

```
python pmp.py terms due --json              # anh nói số term N cho phiên này thì thêm --limit N
```

Kết quả gồm `due_total`, `limit` (tối đa `term_session_max` = 20 term/phiên), `hidden` (số term đến hạn để phiên sau) và `terms[]`: `term_id`, `term`, `vietnamese`, `context`, `stage` (mốc 1/2/3), `last_reviewed_at`, `overdue_days`, `results` (kết quả các lần trước, 1 đạt, 0 chưa đạt). Danh sách đã xếp quá hạn lâu nhất trước.

- `due_total = 0`: báo không có term đến hạn, có thể chạy `python pmp.py terms list` để xem hạn gần nhất, rồi dừng.
- `bad_rows` khác rỗng: báo anh và gợi ý chạy `python pmp.py terms check` (việc sửa là của Skill setup).
- Mở đầu ngắn: hôm nay ôn mấy term, bao nhiêu term quá hạn, còn mấy term để phiên sau. **Không** liệt kê nghĩa hay context ra trước (đó là đáp án).

**Queue của phiên** = `terms[]` theo đúng thứ tự script trả về (quá hạn lâu nhất trước). Mỗi mục ghi `term_id`, `term`, `stage`, `results`, số lượt đã hỏi trong phiên và đã commit hôm nay chưa. Queue chỉ sống trong cuộc trò chuyện, không ghi ra file. Vòng lặp:

1. Lấy term ở **đầu queue**, hỏi theo mục 2.
2. Chốt kết quả theo mục 3; anh xác nhận Đạt hoặc Chưa đạt.
3. **Đạt:** bỏ term khỏi queue. **Chưa đạt:** đẩy term về **cuối queue**, tăng số lượt đã hỏi.
4. Báo trạng thái queue một dòng: còn N term, trong đó M term hỏi lại, rồi sang term kế.
5. Queue rỗng thì sang mục 4 (kết thúc phiên).

Anh muốn dừng giữa chừng thì dừng: kết quả đã commit giữ nguyên, term còn trong queue không ghi gì thêm; ở bản tóm tắt cuối nói rõ term nào còn trong queue.

## 2. Gợi nhớ chủ động, từng term một

Với mỗi term, theo đúng thứ tự:

1. **Chỉ nêu term tiếng Anh** (kèm "mốc X"), giấu `vietnamese` và `context`.
2. **Câu hỏi mở theo mốc:**
   - Mốc 1 (lần đầu): bản chất. Term này là gì, sinh ra để giải quyết vấn đề gì, ai làm, khi nào.
   - Mốc 2 (+7 ngày): phân biệt và áp dụng. So với khái niệm dễ nhầm (ví dụ Risk ↔ Issue, Validate scope ↔ Control quality), dùng trong predictive hay agile, liên hệ ví dụ trong context của anh.
   - Mốc 3 (+14 ngày): nhớ dài hạn qua tình huống. Một tình huống kiểu đề PMP ngắn ("PM nên làm gì TIẾP THEO?"); anh nói câu hỏi thực chất là gì rồi mới chọn hướng xử lý.
   - Term có `results` chứa 0 (từng chưa đạt): hỏi thẳng vào chỗ dễ nhầm.
3. **Dùng context làm móc neo:** context có ví dụ của anh thì hỏi anh nối câu trả lời với ví dụ đó. Context trống thì hỏi theo kiến thức PMP chung và nói rõ là không có ghi chú để bám.
4. **Hỏi thêm tối đa 1–2 câu** để đo độ sâu. Không giảng trước khi anh trả lời; sau khi anh trả lời mới sửa ngắn gọn chỗ sai.
5. **Đánh giá:**
   - **Đạt:** nói đúng bản chất bằng lời của mình, phân biệt được với khái niệm dễ nhầm, áp dụng đúng thời điểm trong tình huống.
   - **Chưa đạt:** sai cốt lõi, nhầm sang khái niệm khác, chỉ nhắc lại được bản dịch, hoặc xử lý tình huống sai thời điểm hay sai cấp.

**Lượt hỏi lại** (term bị đẩy về cuối queue): ghi rõ "hỏi lại, lượt K". **Không hỏi nguyên câu cũ**, vì anh vừa nghe giải thích ngay trước đó: đổi góc hỏi (ví dụ cho một tình huống ngắn, hoặc hỏi phân biệt với khái niệm dễ nhầm) và nhắm thẳng vào chỗ anh sai ở lượt trước. Tiêu chí Đạt/Chưa đạt giữ nguyên. Nếu queue chỉ còn mỗi term này thì hỏi lại luôn, vẫn đổi câu hỏi.

## 3. Chốt điểm và ghi kết quả (commit)

Sau mỗi term, hiện bản tóm tắt ngắn:

| Mục | Nội dung |
| --- | --- |
| Term | `term_id`, term (nghĩa tiếng Việt) |
| Đề xuất | Đạt / Chưa đạt |
| Lý do | 1–2 dòng |
| Cần nhớ | một câu chốt kiến thức |

Rồi hỏi anh xác nhận hoặc đổi kết quả. Nói rõ: **kết quả chỉ được ghi nhận, không đổi lịch** (term vẫn lên mốc sau: +7 ngày sau mốc 1, +14 ngày sau mốc 2, xong mốc 3 là hết lịch), và nếu Chưa đạt thì term sẽ quay lại cuối queue để hỏi lại trong phiên.

**Lượt đầu của term trong phiên:** anh xác nhận thì ghi ngay, trước khi sang term kế. Kết quả lượt đầu là kết quả chính thức của ngày hôm đó:

```
python pmp.py terms commit <term_id> --passed 1    # 1 = đạt, 0 = chưa đạt
```

Đọc lại cho anh dòng kết quả của lệnh (mốc mới, ngày ôn tiếp). Lệnh báo "đã ghi kết quả ôn ngày ... rồi" hoặc "đã hết lịch" thì **không** tự thêm `--force`; chỉ dùng `--force` khi anh nói rõ muốn ghi thêm (ví dụ anh tự quyết ôn lần 4). Term đã commit hôm nay trước khi vào queue (lệnh báo "đã ghi rồi") vẫn được hỏi như bình thường, chỉ không commit lại.

**Lượt hỏi lại:** vẫn hiện bảng tóm tắt và chờ anh xác nhận, nhưng **không commit**. Kết quả anh xác nhận chỉ quyết định term ra khỏi queue (Đạt) hay về cuối queue (Chưa đạt).

Trong lúc ôn anh muốn bổ sung ghi chú cho term: soạn nội dung, chờ anh duyệt, rồi chạy `python pmp.py terms edit <term_id> --context "..."`.

## 4. Kết thúc phiên

Phiên kết thúc khi **queue rỗng** (mọi term đã đạt ít nhất một lượt trong phiên), hoặc khi anh chủ động dừng.

Tóm tắt một bảng: term, kết quả đã commit (lượt đầu), số lượt phải hỏi trong phiên, mốc và ngày ôn tiếp. Thêm:

- số term đến hạn còn lại (`hidden`) để phiên sau;
- term phải hỏi lại từ 2 lượt trở lên trong phiên: gợi ý anh bổ sung ghi chú (context) để có móc neo, qua `terms edit` sau khi anh duyệt nội dung;
- nếu anh dừng giữa chừng: các term còn trong queue (lượt đầu chưa hỏi thì chưa có kết quả, vẫn đến hạn ở phiên sau);
- term **chưa đạt từ 2 lần** hoặc **chưa đạt ở mốc 3**: nhắc anh có thể tự quyết ôn thêm. Script không tự xếp lịch thêm, Claude cũng không tự commit thay anh.
