# CLAUDE.md — Thiết kế chính: Dashboard theo dõi ôn thi PMP

File này là **tài liệu thiết kế chính** của dashboard và là hướng dẫn cho Claude khi làm việc trong thư mục này. Đọc hết trước khi viết code hoặc tư vấn.

| Tài liệu | Vai trò |
| --- | --- |
| **CLAUDE.md** (file này) | Thiết kế chính: mục tiêu, kỳ thi, ngưỡng, các module và ROADMAP, quy tắc điều chỉnh, script CLI, quy trình hằng ngày |
| [DATABASE.md](DATABASE.md) | Thiết kế lưu trữ dữ liệu: từng bảng, từng trường, lý do lưu, quy tắc toàn vẹn |
| [term-practice-design.md](term-practice-design.md) | Thiết kế gốc của chức năng **ôn thuật ngữ PMP** (2 file CSV, tầng script, 2 Skill); đã cài ngày 19/12/2026, chi tiết bảng ở DATABASE.md mục 4.20–4.21 |
| [BACKLOG.md](BACKLOG.md) | Việc đã chuyển ra khỏi phạm vi hiện tại, làm sau: bảng `study_log`, `wellbeing`, `cards`, `card_reviews`, `adjustments`; mục thói quen và calibration; quy tắc R3–R8; mã nguồn cũ để dựng lại |

Nếu hai file mâu thuẫn: **CLAUDE.md quyết định logic và hành vi, DATABASE.md quyết định tên bảng và tên trường**. Phát hiện lệch thì báo anh rồi sửa cả hai.

## 1. Mục tiêu và cách vận hành

Dashboard cá nhân để theo dõi quá trình ôn thi PMP của người dùng (gọi là "anh"; trả lời bằng **tiếng Việt**, giữ nguyên thuật ngữ PMP bằng tiếng Anh).

- **Ngày thi: thứ Hai 18/01/2027** (giả định năm 2027, chỉnh trong `config.json`, các mốc tự tính lại). Ôn từ 21/11/2026 đến 16/01/2027 = **57 ngày**, 17/01 nghỉ hẳn.
- **Vận hành bằng script:** dữ liệu trong file CSV, một script CLI Python vừa nhập liệu vừa tính toán. **Script chỉ tính số**, không tự sửa kế hoạch. Claude đọc kết quả `report` rồi tư vấn, và chỉ sửa kế hoạch sau khi anh đồng ý.
- **Tác vụ định kỳ "Daily PMP"** (Scheduled Task, chạy buổi sáng): chạy `report` và `dashboard`, **review ROADMAP theo dashboard hiện tại** (giai đoạn đang chạy có kịp không, task nào yếu theo heatmap, đề nào đến hạn, mốc nào sắp tới) rồi viết `out/suggestion.md` (gợi ý cho hôm nay) và sinh lại dashboard để section "Gợi ý hôm nay" có nội dung. Việc quá hạn trong to-do của ROADMAP cũng nằm trong phần review. Tác vụ chỉ được ghi vào `out/` (riêng lệnh `dashboard` do tác vụ chạy còn cập nhật `data/todo.csv` khi anh vừa tích việc trong to-do); điều chỉnh lộ trình chỉ được **đề xuất**, chờ anh duyệt.
- Ngày thi đã dời một lần (từ CN 17/01 sang T2 18/01), nên mọi mốc lùi 1 ngày so với bản đầu: hạn đổi lịch miễn phí là 18/12/2026, hạn khóa lịch 16/01/2027 (cùng giờ với giờ thi, tức 48 giờ trước giờ thi), cổng G1 16–18/12, G2 06/01.

## 2. Cấu trúc thư mục

```
pmp-test/
  .claude/skills/            # hai Skill ôn thuật ngữ: pmp-terms-setup (nạp term, dịch nghĩa, sửa ghi chú), pmp-terms-review (phiên ôn từng term)
  CLAUDE.md                  # thiết kế chính (file này)
  DATABASE.md                # thiết kế lưu trữ dữ liệu
  BACKLOG.md                 # việc đã chuyển ra khỏi phạm vi hiện tại, làm sau (xem mục 6, 8)
  draft.md                   # nháp cá nhân của anh — Claude BỎ QUA (xem mục 14)
  term-practice-design.md    # thiết kế gốc của chức năng ôn thuật ngữ (đọc được, khác draft.md)
  knowledge/                 # 57 file pmp_*.md, mỗi file một chủ đề (đã có)
  question-bank/             # mỗi thư mục con là MỘT BÀI TEST, tên thư mục = tên bài test (hiện 3 bài × 80 câu = 240 câu)
    domain-people/           #   question.md (nội dung đề) · wrong-answer-v1.md, wrong-answer-v2.md... (mỗi lượt một file, chỉ các câu sai + lời giải thích)
    domain-process/          #   · tag-stats.md (thống kê tag anh tự lập, script không đọc). Metadata (đáp án đúng, tag,
    domain-business/         #   đáp án anh chọn, ngày, phút) nằm ở CSV: xem DATABASE.md mục 2, "Quy tắc lưu một bài test"
    pmp_experiement.md       # bảng keyword đã học + quy trình đọc đề + 5 loại bẫy
  config.json                # ngày thi, trọng số ECO, ngưỡng RI và quy tắc, tham số lịch làm lại đề
  data/                      # các file CSV, xem DATABASE.md
    eco_tasks.csv            #   đã có (26 task)
    plan.csv                 #   đã có (57 ngày)
    todo.csv                 #   việc trong to-do ROADMAP anh đã tích (`dashboard` ghi từ dấu tích trong dashboard.md)
    tags.csv                 #   danh mục 45 tag kiến thức (chuyển từ "Bảng Keyword" ngày 23/11/2026): file, audio, tag câu hỏi
    tag_reviews.csv          #   nhật ký học tag: mỗi dòng một lần học lần 1 hoặc ôn (`learned`, `date`, `grade`, `next_date`; ngày học lần 1 là `date` của dòng grade trống; lệnh `tags learn`/`review`/`quiz` ghi)
    terms.csv                #   từ điển thuật ngữ PMP (tĩnh): `term_id`, `term`, `vietnamese`, `context` (ghi chú của anh); lệnh `terms add`/`edit` hoặc anh sửa tay
    term_reviews.csv         #   lịch ôn thuật ngữ (động), một dòng mỗi term: `stage`, `last_reviewed_at`, `next_review_at`, `results`; chỉ lệnh `terms` ghi
                             #   các file còn lại tạo khi viết lệnh nhập liệu
  out/                       # report.json, dashboard.md — file sinh ra (`report --json`, `dashboard`), không sửa tay (trừ ô tích `[x]` ở to-do của dashboard.md); suggestion.md do tác vụ Daily PMP viết
  pmp.py                     # CLI: nhập liệu (error, sets, review, import, import-lms) và report, plan, dashboard
  pmp_report.py              # logic tính số của report: hàm thuần, không đọc hay ghi file
  pmp_sr.py                  # quy tắc lập lịch Spaced Repetition (làm lại đề): hàm thuần
  pmp_tags.py                # lịch ôn kiến thức theo tag (3 lần, khoảng 7/14 ngày, chấm 0/1/2): hàm thuần
  pmp_terms.py               # ôn thuật ngữ (3 mốc, khoảng 7/14 ngày; đạt/chưa đạt không đổi lịch): hàm thuần, lệnh `terms` dùng
  pmp_dashboard.py           # sinh dashboard.md từ kết quả report: hàm thuần, bảng Markdown (không có biểu đồ vẽ)
  pmp_lms_html.py            # đọc trang Attempt review của Moodle LMS (file .html) cho `import-lms`: hàm thuần, chỉ thư viện chuẩn
  pmp_import.py              # chuẩn hóa và kiểm tra dữ liệu cho `import` (CSV nền tảng, file đáp án LMS): hàm thuần
  tests/                     # unittest cho pmp.py, chạy trên thư mục tạm, không đụng data/ thật
```

Các mục ghi "chưa có" sẽ được tạo khi viết code (bước 1 của mục 8 đã xong). Không tạo thêm thư mục ngoài cấu trúc này nếu chưa hỏi anh.

## 3. Cấu trúc kỳ thi (ECO 7/2026)

Bài thi ngày 18/01/2027 theo ECO 7/2026: 180 câu trong 240 phút, trọng tâm là Process 41%, và khoảng 60% số câu thuộc agile/hybrid.

| Hạng mục | Thông tin | Độ chắc chắn |
| --- | --- | --- |
| Domain | People 33% · Process 41% · Business Environment 26%; 26 task (8/10/8) | Chính thức (ECO 2026) |
| Approach | ~40% predictive, ~60% agile + hybrid | Chính thức |
| Số câu / thời gian | 180 câu (170 tính điểm + 10 pretest), 240 phút, 2 lần nghỉ × 10 phút | Chính thức; bỏ qua con số "185 câu" trên một số trang |
| Dạng câu | Case/scenario, graphic-based, multiple-choice, multiple-response, matching, enhanced matching, hotspot, pull-down | Chính thức; không có fill-in-the-blank |
| Chấm điểm | **Không công bố điểm đỗ**; kết quả đỗ/trượt + chẩn đoán theo domain | Chính thức (Handbook 6/2026) |
| Tốc độ | 80 giây/câu (240 ÷ 180); tập ở mức ≤75 giây/câu | Phép tính + khuyến nghị |

**Lưu ý taxonomy:** ECO mới đưa risk (BE5) và change control (BE3) về Business Environment. Nếu đề gắn nhãn ECO 2021 thì script ánh xạ lại khi `import`. File `eco_tasks.csv` lấy nguyên văn tên 26 task từ ECO tháng 7/2026 (People 8, Process 10, Business Environment 8). ECO chỉ in "Task N" trong từng domain, nên mã task là quy ước của dự án: `PE1`–`PE8` (People), `PR1`–`PR10` (Process), `BE1`–`BE8` (Business Environment). Ví dụ BE3 = Manage and control changes, BE5 = Plan and manage risk.

**Chỗ lệch cần biết:** `question-bank/pmp_experiement.md` ghi "180 câu trong 230 phút". Dùng **240 phút** và nhắc anh kiểm tra lại trên trang PMI trước khi thi.

## 4. Ngưỡng sẵn sàng thi

PMI không công bố điểm đỗ. Bảng dưới là **ngưỡng tham khảo theo nguồn đề**, chỉ tính lượt làm lần đầu. Từ 22/11/2026 script **không còn ngưỡng theo nguồn** (bảng mock đã bỏ, `readiness_by_source` đã gỡ khỏi `config.json`, xem BACKLOG.md B9): mọi bài test dùng chung đèn RI xanh ≥75%, vàng 65–74%, đỏ <65% (mục 5) và các cổng G1/G2 (mục 6).

| Nguồn đề | Ngưỡng tổng (mặc định) | Ngưỡng domain sàn | Căn cứ |
| --- | --- | --- | --- |
| PMI Study Hall | ≥65% | ≥60% | PMI cho biết phần lớn người đạt ≥60% ổn định đã đỗ lần đầu (tài liệu 10/2023, không dự đoán được kết quả) |
| PM PrepCast | ≥75% | ≥70% | PrepCast: ≥75% ổn định ở lần làm đầu là dấu hiệu tốt |
| TIA (Andrew Ramdayal) | ≥75–80% | ≥70% | Truyền miệng, độ tin cậy thấp |
| Nguồn khác | ≥75% | ≥70% | PMTI: 70–75% mỗi domain trên mock có bấm giờ |

Tất cả là ngưỡng kinh nghiệm, không phải điểm đỗ. **Sau 2 mock đầu nên hiệu chỉnh lại theo dữ liệu thực của anh.**

## 5. Các module của dashboard

Mọi module tính từ các file CSV (xem [DATABASE.md](DATABASE.md), mục 7 có bảng liệt kê bảng nào nuôi module nào). Cột cuối cho biết khóa nào trong `report --json` chứa kết quả để Claude đọc. Các module cũ "Log mock", "Nhật ký học & sức khỏe" và "Calibration" đã chuyển sang [BACKLOG.md](BACKLOG.md).

| # | Module | Chỉ số chính | Ngưỡng cảnh báo | Nguồn dữ liệu | Khóa JSON |
| --- | --- | --- | --- | --- | --- |
| 1 | Tổng quan & mức sẵn sàng | Ngày còn lại; Readiness Index (RI) = Σ(độ chính xác domain × 0,33/0,41/0,26) trên khoảng 150 câu gần nhất (chia theo tỷ trọng domain); domain sàn; cổng Go/No-go | RI xanh ≥75%, vàng 65–74%, đỏ <65%; domain <70% | attempts, questions | `overview` |
| 2 | Tiến độ | Ô Câu lượt đầu `{số câu}/1000` (mục tiêu 1.000) so với mức kỳ vọng theo số ngày ôn đã trôi qua; phút thi thử 7 ngày qua (từ `sets.minutes`) | chưa có ngưỡng riêng | attempts, plan, sets, review_sessions | `progress` (phút: `review_queue.sets.minutes_7d`) |
| 3 | Heatmap điểm mạnh/yếu | Độ chính xác theo 26 task (30 câu gần nhất), theo dạng câu; top 5 điểm ưu tiên ôn | Task <65% đỏ; <10 câu = chưa đủ dữ liệu | attempts, questions | `heatmap`, `priorities` |
| 4 | Nguyên nhân sai | Cơ cấu nguyên nhân R1–R5 (Pareto; một lượt sai có thể mang nhiều mã); ba nhóm hiểu đề (R1+R2), kiến thức (R3), từ khóa (R4+R5); tỷ lệ lượt sai lần đầu đã phân loại | chưa có ngưỡng riêng | attempts (cột `trap_type`, `key_phrase`, `why_best`), questions | `errors` |
| 5 | Ôn tập ngắt quãng | Đề làm lại đến hạn / quá hạn và điểm qua các lượt; nhóm câu sai dai dẳng (`persistent`) | Đề quá hạn >3 ngày | review_schedule, review_sessions, sets, questions, attempts | `review_queue` |
| 6 | ROADMAP | **To-do theo tuần có ô tích** (thứ 7 đến thứ 6): mục tiêu của tuần hiện tại từ `plan.csv` và các lần làm lại đề đến hạn trong tuần từ `review_schedule.csv`; mục **Quá hạn** riêng gồm mục tiêu các tuần trước chưa tích, lịch làm lại đề quá hạn và tag quá hạn ôn (mỗi mục kèm số ngày trễ); giai đoạn đang chạy và tiến độ từng giai đoạn; mốc sắp tới (mock, G1/G2, hạn khóa lịch, ngày dự phòng, ngày thi) | việc quá hạn; quy tắc R1, R2, G1, G2 đang kích hoạt | plan, review_schedule, sets, todo, kết quả module 1–5 | `roadmap` (`roadmap.todo`), `triggered_rules` |
| 7 | Ôn kiến thức (tag) | Số tag đã học `x/45`; tag đến hạn ôn hôm nay và quá hạn; tag chưa học nên học trước (theo số câu sai); tag hay quên (quên ≥2 lần); số tag theo số lần đã học (1–3); số lần ôn 7 ngày qua | Tag quá hạn (⚠️ ở ô "Đến hạn") | tags, tag_reviews, questions, attempts | `tag_review` |

**Nguyên nhân trả lời sai (`attempts.trap_type`):** năm mã R1–R5 ở mục "Nguyên nhân Trả lời sai" trong `question-bank/pmp_experiement.md`: **R1** không hiểu các lựa chọn · **R2** không hiểu câu hỏi · **R3** không nắm rõ kiến thức của Tag · **R4** bị lừa bởi từ khóa trong câu hỏi · **R5** bị lừa bởi từ khóa trong lựa chọn. Một lượt sai có thể có **nhiều mã** (cách nhau `;`, sắp theo mã, ví dụ `R2;R4`). Chỉ lượt sai (`correct = 0`) mới có `trap_type`, `key_phrase` (từ khóa đã bỏ sót hoặc đã lừa mình; bắt buộc khi có R4/R5) và `why_best` (dòng "Câu hỏi thực chất là gì?"). Đây là hệ phân loại **duy nhất**: hệ ①–⑥ (`root_cause`) và 5 loại bẫy đánh số 1–5 không còn được lưu (bảng "Năm loại bẫy" trong `pmp_experiement.md` vẫn là tài liệu để đọc đề). Mã R1–R5 khác với mã quy tắc R1, R2 của mục 6; hai thứ không liên quan.

**Module 7 (độ phủ kiến thức):** từ 23/11/2026 nguồn là `data/tags.csv` (danh mục 45 chủ đề ↔ file trong `knowledge/`) và `data/tag_reviews.csv` (nhật ký học/ôn), không còn là bảng keyword trong `question-bank/pmp_experiement.md` (bảng đó giữ nguyên để tham khảo, **không còn được cập nhật**). `python pmp.py tags due` / `tags list` cho biết đã học bao nhiêu chủ đề, tag nào quá hạn ôn, tag nào chưa học mà anh hay sai. Có khóa `tag_review` trong `report --json` và mục "Ôn kiến thức (tag)" trong dashboard.

## 6. Bộ quy tắc điều chỉnh lộ trình

Script kiểm tra các điều kiện mỗi lần chạy `report` và trả về danh sách quy tắc đang kích hoạt. **Claude đề xuất hành động và chỉ sửa `plan.csv` khi anh đồng ý** (sao lưu trước vào `data/backup/<ngày>/`; bảng `adjustments.csv` ghi lịch sử điều chỉnh đã hoãn, BACKLOG.md B4). Không tự kích hoạt quy tắc nào. Các quy tắc R3–R8 (cần `study_log`, `wellbeing`, thẻ hoặc dữ liệu mock theo phần) đã chuyển sang BACKLOG.md B8; **R9 đã bỏ**.

| Mã | Điều kiện | Hành động |
| --- | --- | --- |
| R1 | Một domain <65% (30 câu gần nhất) | 3 ngày tới dành 50% thời gian luyện câu cho domain đó |
| R2 | Task <60% với ≥10 câu | Học lại task + 20 câu chọn lọc; test lại sau 3 ngày |
| G1 (16–18/12) | RI <60% (`rules.G1.ri_pct`) và RI không tăng so với 7 ngày trước | Cân nhắc dời lịch **trước hết ngày 18/12** (miễn phí) |
| G2 (06/01) | RI <65% hoặc có domain <65% (RI tính trên các bài test gần nhất, kể cả mock) | Cân nhắc dời lịch (US$70); quyết định trước 16/01 |

Mọi ngưỡng ở đây là khuyến nghị kinh nghiệm, chỉnh được trong `config.json`. Không tư vấn đổi lịch thi như một lệnh: nêu số liệu, quy tắc G1/G2 nói gì, hạn chót và chi phí để anh quyết.

## 7. Dữ liệu

Toàn bộ thiết kế lưu trữ (các bảng CSV hiện có: `eco_tasks`, `plan`, `questions`, `attempts`, `sets`, `review_sessions`, `review_schedule`, cùng `config.json`; từng trường và lý do lưu, quan hệ, quy tắc toàn vẹn, sao lưu) nằm ở **[DATABASE.md](DATABASE.md)**. Các bảng `study_log`, `wellbeing`, `cards`, `card_reviews`, `adjustments` đã chuyển sang [BACKLOG.md](BACKLOG.md); bảng `mocks` đã bỏ (một bài mock là một bài test trong `sets`); **bảng `errors` đã gộp vào `attempts` ngày 22/11/2026** (xem DATABASE.md mục 4.6). Những điều Claude phải nhớ khi chạm vào dữ liệu:

- Chỉ tính **lượt làm lần đầu** (`first_attempt = 1`) vào độ chính xác và RI. Các lượt làm lại đề theo Spaced Repetition (`round` ≥ 2) chỉ dùng cho module 5, vì làm lại cùng đề thì điểm tăng một phần do nhớ đáp án.
- **Vòng lặp ôn tập (anh đổi 08/12/2026), dùng chung cho làm lại bài test, ôn tag và ôn thuật ngữ (từ 19/12/2026):** chỉ 3 lần: lần 2 cách lần 1 ít nhất 7 ngày, lần 3 cách lần 2 ít nhất 14 ngày (tính từ ngày làm thật của lần trước). Đủ 3 lần thì hết lịch; điểm số, chấm 0/1/2 và kết quả đạt/chưa đạt của thuật ngữ không đổi lịch. Nếu 3 lần vẫn kém thì **anh tự quyết thêm lần 4**; script không tự xếp, Claude có thể nhắc nhưng không tự thêm.
- Ôn tập chia ba tầng: cả đề (`sets`, `review_schedule`), các câu sai của một đề (`review --scope missed_only`, mỗi lượt làm lại là một dòng `attempts` có `round` ≥ 2; hết lịch D+2/D+7 theo từng câu, BACKLOG.md B12), khái niệm (thẻ; **hoãn**, BACKLOG.md B3). Lịch làm lại đề do script tính; Claude chỉ đọc và nhắc, không tự sửa `review_schedule.csv`.
- Mã task phải nằm trong `eco_tasks.csv`; script từ chối dòng sai và nói rõ dòng nào.
- File CSV là dữ liệu của anh: **không xóa, không ghi đè hàng loạt** khi chưa hỏi. Trước khi sửa hàng loạt hoặc `import`, sao lưu vào `data/backup/`.
- **Bài test:** mỗi thư mục trong `question-bank/` là một bài test; tên thư mục là tên bài test, cũng là `set_id` và phần đầu của `question_ref` (ví dụ `domain-people-Q6`). Không đặt tên thứ hai.
- **Markdown chỉ lưu nội dung, CSV lưu metadata.** `question.md` chỉ có câu hỏi và lựa chọn; `wrong-answer-v{x}.md` chỉ có lời giải thích của các câu sai (câu đúng không ghi) theo mục 12. Đáp án đúng, số đáp án phải chọn và tag nằm ở `questions.csv`; đáp án anh chọn ở mỗi lượt nằm ở `attempts.answer`; ngày, số phút của lượt ở `review_sessions.csv`. Không ghi các thông tin đó vào file Markdown. Mẫu file: DATABASE.md mục 4.15, bảng `questions.csv`: mục 4.16. Sửa một đáp án đã nhập thì sửa `attempts.csv` (sao lưu trước) và chạy `python pmp.py sets check`.
- *Trạng thái:* quy tắc bài test này là thiết kế mới, **chưa cài** trong code và chưa chuyển dữ liệu hiện có (xem DATABASE.md mục 9, #33–#37). Các lệnh `sets scan`, `import --lms` và các ví dụ có `domain-people` ở dưới còn theo bản cũ cho đến khi chuyển.
- Không điền dữ liệu mẫu vào `data/` như thể là dữ liệu thật của anh. Dữ liệu mẫu để trong `tests/`.

## 8. Script `pmp.py`

Script chỉ tính số, không tự sửa kế hoạch. **Python 3, chỉ dùng thư viện chuẩn** (csv, json, datetime, argparse, statistics), không cài gói ngoài.

### Lệnh CLI

| Lệnh | Ai dùng | Tác dụng |
| --- | --- | --- |
| `error --ref <mã> --trap R1,R4 [--phrase ...] --why ... [--round N]` | Anh | Ghi nguyên nhân sai vào **chính dòng `attempts.csv`** của lượt sai: `trap_type` (mã R1–R5, nhiều mã cách nhau dấu phẩy), `key_phrase` (bắt buộc khi có R4/R5), `why_best`. Mặc định ghi lượt mới nhất của câu (`--round` để chọn lượt khác); lượt làm đúng bị từ chối; dòng đã có nguyên nhân cần `--force` để ghi đè. Sửa tại chỗ nên sao lưu `attempts.csv` vào `data/backup/<ngày>/` trước. Thiếu tham số mà đang ở terminal thì script hỏi từng trường. Các lệnh `log`, `well`, `mock`, `card` đã gỡ (BACKLOG.md B10); lệnh `retest` đã gỡ cùng bảng `errors` (B12) |
| `sets scan` / `sets add ...` / `sets list` | Anh | Đăng ký các đề có thể làm lại. `scan` tự nhận 3 bộ trong `question-bank/` (`domain-people`, `lms-process`, `lms-business`, mỗi bộ đếm theo các dòng `## Question N`) |
| `sets check` | Anh, Claude | Chỉ đọc. Kiểm tra `question.md` và mọi `wrong-answer-vN.md` của từng đề: đúng mẫu (báo theo dòng), khớp nhau (đáp án nằm trong lựa chọn, số đáp án đúng bằng `Select`, `Correct Answer` không đổi giữa các lượt), và khớp `attempts.csv` (phát hiện file sửa sau khi nhập). Thoát với mã 1 nếu có vấn đề |
| `tags [due\|list\|learn\|review\|quiz\|check\|wrong] [mã_tag...] [--grade 0\|1\|2] [--date D] [--limit N] [--first-only]` | Anh | **Ôn kiến thức theo tag** (tầng 3 của ôn tập ngắt quãng; DATABASE.md mục 4.18–4.19). `due` (mặc định): tag đến hạn hôm nay (tối đa `tag_daily_max`) và vài tag chưa học nên học trước (theo số câu sai); `list`: mọi tag; `learn <mã>`: ghi học lần 1 (thêm một dòng vào `tag_reviews.csv`, ôn lần 2 sau ít nhất 7 ngày; `--force --date D` đổi ngày học, có sao lưu); `review <mã...> --grade G`: ghi kết quả tự nhớ lại (0 quên, 1 mơ hồ, 2 nhớ chắc), in số lần đã học và ngày ôn tiếp (hết lịch sau lần 3; ôn sớm hơn quy định thì cảnh báo nhưng vẫn ghi); `quiz`: ôn tương tác trong terminal (hiện tên tag, anh tự nói định nghĩa, Enter để lật tiêu đề file, rồi chấm); `check`: chỉ đọc, kiểm tra `tags.csv`/`tag_reviews.csv`; `wrong <mã_tag>...`: chỉ đọc, liệt kê các lượt làm sai của những câu gắn với tag (nối `questions.csv` và `attempts.csv` qua `question_ref`, tag nối câu qua cột `qtags`), mỗi dòng có lượt, ngày, đáp án chọn → đúng, task, nguyên nhân R1–R5; `--first-only` chỉ tính lượt đầu. Mã tag là `tag_id` hoặc một phần tên nếu chỉ khớp một tag. Số lần đã học tính lại từ nhật ký; ngày đến hạn lấy từ `next_date` của dòng mới nhất (thiếu thì tính lại). Mục này có trong `report` (khóa `tag_review`) và dashboard |
| `terms [due\|add\|commit\|list\|edit\|check] [mã_term...] [--json] [--limit N] [--term T --vi V --context C] [--file F\|-] [--passed 1\|0] [--date D]` | Skill ôn thuật ngữ, anh | **Ôn thuật ngữ PMP** (thiết kế `term-practice-design.md`; DATABASE.md mục 4.20–4.21; logic `pmp_terms.py`). Đây là **tầng trung gian duy nhất** giữa AI và `terms.csv`/`term_reviews.csv`: Claude không đọc hay ghi hai file đó trực tiếp. `add` (= `bulk_add_terms`): một term (`--term`) hoặc nhiều term (`--file` JSON `[{term, vietnamese, context}]` hoặc CSV; `-` đọc JSON từ stdin), tự sinh `term_id`, bỏ qua term trùng, tất cả hoặc không gì; term mới ở mốc 1, đến hạn ngay. `due` (mặc định, = `get_due_terms`): term có `next_review_at <= hôm nay` hoặc chưa ôn, quá hạn lâu nhất trước, tối đa `term_session_max` (20); `--json` in `term`, `vietnamese`, `context`, `stage`, `results` cho Skill đọc. `commit <mã> --passed 1\|0` (= `commit_review_result`): ghi kết quả **anh đã xác nhận**, lên mốc sau (+7 rồi +14 ngày từ ngày ôn thật, không vượt `review_cutoff_date`; xong mốc 3 là hết lịch); kết quả chỉ thêm vào `results`, không đổi lịch; một ngày một lần và term hết lịch cần `--force`. `edit <mã>`: sửa `--term`/`--vi`/`--context`, giữ `term_id` (có sao lưu). `list`: mọi term kèm mốc và hạn. `check`: chỉ đọc, kiểm tra hai file. Hai Skill: `/pmp-terms-setup`, `/pmp-terms-review` |
| `review --set <set_id> --correct N [--n N] [--scope full\|missed_only] [--date D]` | Anh | Ghi một lượt làm cả đề (lượt đầu cũng dùng lệnh này), rồi tự xếp lịch lượt sau theo DATABASE.md mục 4.10 (chỉ 3 lượt: lượt 2 cách lượt 1 ít nhất 7 ngày, lượt 3 cách lượt 2 ít nhất 14 ngày; đủ 3 lượt thì hết lịch, lượt 4 anh tự làm và ghi như bình thường). `missed_only` chỉ ghi lượt làm lại câu sai, không đổi lịch |
| `import <file.csv> --source <tên> [--date D] [--map "cột=trường,..."] [--eco 2026\|2021] [--skip-invalid]` | Anh | Nhập kết quả từng câu xuất từ nền tảng luyện đề vào `attempts.csv` (8 cột: `date, session_id, round, question_ref, first_attempt, item_type, answer, correct`); domain và task của câu mới được ghi vào `questions.csv`. Tự nhận dạng cột theo tên (hoặc chỉ rõ bằng `--map`), tự đặt `round` và `first_attempt`, **bỏ qua dòng trùng** (cùng mã câu, ngày, kết quả) nên nhập lại cùng file không nhân đôi. **Tất cả hoặc không gì**: một dòng lỗi thì không ghi gì và báo số dòng, trừ khi có `--skip-invalid` |
| `import --set <set_id> --answer-template [--out FILE]` | Anh | Tạo `question-bank/<set_id>/answer-v{N}.md` mẫu cho **lượt kế tiếp** (N tính từ `attempts.csv`): đủ `## Question N` và `- My Answer:` để trống. Không ghi đè file đã có; `--out x.csv` thì tạo file CSV `q_no,answer` thay vì Markdown |
| `import --set <set_id> [--answers FILE] [--round N] [--date D]` | Anh | Nhập **một lượt** từ file đáp án tạm: mặc định `answer-v{N}.md` trong thư mục bài test (hoặc `--answers` `.md`/`.csv`). Đáp án đúng lấy từ `questions.csv`, script ghi `attempts` (có `answer`), `review_sessions` và lịch lượt sau; từ lượt 2 in so sánh với lượt trước. **Tất cả hoặc không gì**: thiếu câu hay chưa điền thì không ghi gì. Nhập xong, `answer-v{N}.md` được chuyển vào `data/backup/<ngày>/<set_id>-answer-v{N}.md` (vì `My Answer` là metadata, không để trong `question-bank/`); việc kế tiếp là viết `wrong-answer-v{N}.md`. `sets check` chỉ báo "file đáp án tạm" cho `answer-v{N}.md` chưa nhập, không tính là lỗi |
| `import --lms <set_id> [--round N] [--date D]` | Anh | Nhập **một lượt** của bộ LMS từ `question-bank/.../wrong-answer-vN.md` (mặc định lượt kế tiếp sau lượt cuối đã có trong `attempts.csv`; không nhảy cóc, không nhập hai lần). Script tự tính đúng/sai bằng cách so `My Answer` với `Correct Answer`, ghi `attempts` (có `answer`), ghi `review_sessions` nếu chưa có lượt đó và xếp lịch lượt sau; từ lượt 2 trở đi in so sánh với lượt trước. **Tất cả hoặc không gì**: file sai mẫu hoặc chưa điền hết `My Answer` thì không ghi gì và báo số dòng |
| `import --lms <set_id> --answer-template [--date D]` | Anh | Tạo `wrong-answer-vN.md` mẫu cho lượt kế tiếp: `Correct Answer` chép sẵn từ lượt trước, `My Answer` để trống. Không ghi đè file đã có |
| `import --set <set_id> --tag-template` / `--update-tasks` | Anh | Câu LMS chỉ có tag kiến thức, không có task ECO. `--tag-template` tạo `data/tag_map.csv` liệt kê các tag; anh điền `task_code`. Từ đó `import --set` tự ghi task theo `tag_map.csv` vào `questions.csv` cho các câu chưa có `task_code` khi nhập lượt (có sao lưu); `--update-tasks` gán task cho các câu đã nhập trước khi điền `tag_map.csv` (để vào heatmap theo task và R2) |
| `import-lms <file.html> [--set tên] [--date D] [--set-minutes M] [--domain d] [--classify f.csv] [--correct 84=A] [--force]` | Anh | Nhập trang "Attempt review" của Moodle LMS (file `.html` lưu từ trình duyệt) thành một bài test đầy đủ theo DATABASE.md (thư mục `question-bank/`, `sets`, `questions`, `attempts`, `review_sessions`, lịch làm lại, khung `wrong-answer-v1.md`). Bài test đã có thì là lượt làm lại. Mã: `pmp_lms_html.py` (đọc HTML, hàm thuần). Chỉ dạng multichoice. `--correct N=X`: đáp án đúng cho câu mà trang LMS không in dòng "The correct answer is" (câu sai đôi khi bị thiếu); câu có đáp án đã chọn khác đáp án in trên trang mà LMS vẫn chấm đúng thì lệnh dừng, `--force` để nhập theo so khít đáp án |
| `report` / `report --json` | Claude | In bản tóm tắt; `--json` ghi thêm `out/report.json` (chỉ đọc `data/`, `out/suggestion.md` và các ô tích trong `out/dashboard.md`). Gồm: data_status, overview, progress, heatmap, priorities, errors, review_queue, roadmap, triggered_rules, rule_checks; `modules_pending` liệt kê khóa chưa tính (hiện rỗng) |
| `plan --show N` | Claude | Chỉ đọc: N ngày tới (mặc định 3) cùng đề và câu lỗi đến hạn làm lại |
| `plan --apply <rule>` | Claude | **Chưa làm.** Sẽ áp điều chỉnh đã duyệt vào `plan.csv` (bảng `adjustments.csv` đã hoãn, BACKLOG.md B4) |
| `dashboard [--open] [--out đường_dẫn]` | Anh, tác vụ Daily PMP | Sinh `out/dashboard.md` (một file Markdown; `--open` mở bằng ứng dụng mặc định của `.md`). Đọc `data/` và `out/suggestion.md`; tính lại toàn bộ từ dữ liệu mỗi lần chạy, nên chạy lại sau khi nhập liệu. **Ngoại lệ duy nhất ghi `data/`:** trước khi sinh lại, đọc các ô `[x]` anh vừa tích trong `dashboard.md` cũ và ghi vào `data/todo.csv`. Giải thích từng phần ở [DASHBOARD.md](DASHBOARD.md) |

### Quy tắc cài đặt

- `report` là lệnh **chỉ đọc**: không được ghi vào `data/`, chỉ ghi `out/report.json` (và đọc thêm `out/suggestion.md`).
- `plan --apply` (khi làm) là lệnh duy nhất sửa `plan.csv`. Chỉ chạy sau khi anh duyệt; trước đó sao lưu `plan.csv` vào `data/backup/<ngày>/`.
- `dashboard` sinh `out/dashboard.md` một file Markdown, không tải gì từ mạng. Ngưỡng và số đích (như `75` trong `RI/75%`) lấy từ kết quả `report` (tức `config.json`), không hard-code. Cách trình bày ở "Dashboard Markdown" bên dưới. `out/suggestion.md` chỉ được dùng khi dòng `date:` bằng hôm nay. **Dấu tích to-do:** mỗi dòng việc là `- [ ] nội dung <!--todo:KHÓA-->`; anh đổi `[ ]` thành `[x]` trong `dashboard.md`, lệnh `dashboard` kế tiếp ghi KHÓA vào `data/todo.csv` (bỏ tích thì xóa) rồi sinh lại file, nên dấu tích không mất. Lệnh `report` và `--dry-run` chỉ đọc dấu tích, không ghi. Lượt làm lại đề đã ghi bằng `import-lms`/`review` tự hiện đã tích (từ `review_schedule.status = done`).
- Mọi ngưỡng, trọng số, ngày thi nằm trong `config.json`; không hard-code ngày trong code.
- Khi dữ liệu chưa đủ (task <10 câu, chưa đủ 150 câu) trả `null` kèm lý do `insufficient_data`, không bịa số và không chia cho 0.
- Viết test nhỏ bằng `unittest` cho các hàm tính toán (RI, kích hoạt quy tắc, ROADMAP) với dữ liệu mẫu, chạy trước khi báo xong.
- Tùy chọn chung của mọi lệnh nhập liệu: `--dry-run` (chỉ kiểm tra và hiển thị, không ghi), `--force` (bỏ qua các cảnh báo có thể bỏ qua, như trùng dòng hoặc mã câu chưa có trong `attempts.csv`), `--root` (thư mục dự án, dùng cho test). Lệnh sửa dòng đã có (`error`) luôn sao lưu vào `data/backup/<ngày>/` trước.
- Làm theo từng bước nhỏ (bước 1–6 đã xong; các phần nhập liệu `log/well/mock/card` đã gỡ ngày 22/11/2026): (1) `config.json` + `eco_tasks.csv` + `plan.csv`, (2) nhập liệu `error`, (3) `report`, (4) ôn tập ngắt quãng + quy tắc, (5) `dashboard`, (6) `import`; sau đó thêm ROADMAP. Xong mỗi bước, cho anh thấy kết quả chạy thật rồi mới sang bước sau.

### Dashboard Markdown (`pmp_dashboard.py`)

Bố cục từ trên xuống: tiêu đề; **Readiness Index dạng `{điểm hiện tại}/75%`** (số 75 là ngưỡng đèn xanh lấy từ `config.json`) cùng 2 ô số (ngày còn lại, câu lượt đầu dạng `{số câu}/1000` kèm phần trăm); **Các bài test trong question-bank** (bảng: tên, số câu đúng/tổng của lần làm gần nhất, ngày làm gần nhất, ngày dự định làm tiếp theo; sắp giảm dần theo ngày dự định làm tiếp theo); **Gợi ý hôm nay** (section riêng: nội dung `out/suggestion.md`); **ROADMAP** (to-do của tuần hiện tại, có ô tích; mục Quá hạn; lưu ý từ số liệu; các giai đoạn; tiêu chí hoàn thành; mốc sắp tới; timeline 8 tuần của `plan.csv`); **Tiến độ** (phút thi thử 7 ngày qua); **Điểm mạnh, điểm yếu** (heatmap 26 task, top 5 ưu tiên, độ chính xác theo domain); **Thống kê lỗi sai** (từ `attempts.csv`: nguyên nhân `trap_type` R1–R5, ba nhóm, theo bài test, theo domain, top task sai nhiều); **Ôn tập ngắt quãng**; **Ôn kiến thức (tag)** (đã học, tag đến hạn hôm nay, tag nên học trước, tag hay quên). Chân trang ghi giờ tạo và số dòng từng bảng. Đã bỏ khỏi dashboard: ô SPI, Task đã chạm, Mock gần nhất, Buffer còn lại, burndown 26 task, mục "Mock và sổ lỗi" (nguyên nhân sai nay hiện ở mục "Thống kê lỗi sai"), mục "Thói quen và calibration" và thẻ Active Recall (chuyển sang BACKLOG.md), mục "Việc cần quyết hôm nay" (quy tắc vẫn nằm trong `report` và hiện ở khối "Lưu ý từ số liệu" của ROADMAP; xem DASHBOARD.md mục 9).

Quy tắc trình bày (file là Markdown thuần, không có SVG, CSS hay JS):

- Biểu đồ được thay bằng **bảng số liệu**: độ lớn là số và phần trăm, không có thanh khối hay đường xu hướng.
- Trạng thái luôn có **biểu tượng và chữ** (🟢 🟡 🟠 🔴 ℹ️, ⚠️ trước chỉ số vượt ngưỡng), không bao giờ chỉ có một dấu hiệu.
- **Tên và nhãn lấy từ CSV luôn đi qua `esc()`** (trong ô bảng thì `table()` tự làm): không thể tạo bảng, in đậm, liên kết hay thẻ HTML. Chuỗi chính tả viết bao Markdown phải bọc `raw()`.
- Ngưỡng và số đích lấy từ kết quả `report`, không hard-code. Chưa đủ dữ liệu thì hiện `–` hoặc dòng chữ nghiêng nói rõ lý do, không bịa số.
- Phút thi thử liệt kê các bài test đã làm trong từng ngày (7 ngày gần nhất); số phút của mỗi bài lấy từ `sets.minutes`, tổng phút = tổng số phút của các bài test đó. Bài test chưa có `minutes` hiện "chưa có phút" và không tính là 0.
- Muốn đổi bố cục hay thêm bảng: sửa `pmp_dashboard.py`, giữ hàm `render(report)` thuần túy, thêm test trong `tests/test_pmp_dashboard.py` (có test kiểm tra mọi bảng đúng cấu trúc và không có HTML chưa escape), cập nhật [DASHBOARD.md](DASHBOARD.md), rồi chạy `python pmp.py dashboard` và đọc lại file.

### Định nghĩa số liệu trong `report`

Mỗi khối trong `report.json` có `status`: `ok` hoặc `insufficient_data` kèm `reason`. Khối thiếu dữ liệu thì giá trị là `null`, Claude phải nói "chưa đủ dữ liệu", không suy đoán.

- **RI (module 1):** khoảng 150 câu lượt đầu gần nhất trong `attempts`, **chia theo tỷ trọng domain** (People 50, Process 62, Business Environment 39 câu gần nhất của từng domain), để không bị lệch khi vừa làm liền một loạt câu của một domain. Domain của câu lấy từ `questions.csv` (domain của task, hoặc cột `domain` khi nguồn đề không cho nhãn task). Độ chính xác từng domain nhân trọng số 0,33/0,41/0,26; mỗi domain cần ít nhất `min_n_per_task` (10) câu, chưa đủ thì `null` kèm lý do (RI không còn tạm tính từ bài mock: bảng mock đã bỏ, câu của bài mock đã nằm trong `attempts`). `ri_delta_7d` so với RI của 7 ngày trước.
- **Đèn:** xanh ≥75, vàng ≥65, còn lại đỏ (`rules.ri_*`), áp dụng cho mọi bài test. Chưa kết luận G1/G2 ở đây; hai cổng đó là việc của `triggered_rules`, `overview.gates` chỉ cho biết cổng đang mở hay còn mấy ngày.
- **Tiến độ (module 2, khóa `progress`):** đếm câu lượt đầu so với mức kỳ vọng = mục tiêu thấp (1.000) × tỷ lệ số ngày ôn đã trôi qua (đến hết hôm qua; ngày dự phòng không tính, 52 ngày ôn); kèm mốc hôm nay và các mốc `plan.csv` sắp tới. Phút thi thử 7 ngày qua nằm ở `review_queue.sets.minutes_7d` (từ `sets.minutes`). SPI, burndown task và buffer đã hoãn (BACKLOG.md B7).
- **Heatmap (module 3):** 30 câu lượt đầu gần nhất của từng task; dưới 10 câu là `insufficient_data`, dưới 65% là `red`. Top 5 ưu tiên xếp theo `expected_loss_pts = trọng số task × (100 − %) ÷ 100`, trọng số task = trọng số domain ÷ số task trong domain.
- **Nguyên nhân sai (module 4, khóa `errors`):** đọc từ các lượt sai (`correct = 0`) có `trap_type` trong `attempts`. `total` là số lượt sai đã phân loại, `wrong_total` là mọi lượt sai; `by_cause` đếm từng mã R1–R5 (một lượt nhiều mã thì mỗi mã đếm một lần, nên tổng `n` có thể lớn hơn `total`; `pct` = `n` ÷ `total`); `groups` gộp hiểu đề (R1, R2), kiến thức (R3), từ khóa (R4, R5) để biết nên luyện đọc đề hay học kiến thức; `analyzed_rate` là số lượt sai **lần đầu** đã có nguyên nhân; `incomplete_entries` là lượt chưa có `why_best`, `missing_key_phrase` là lượt R4/R5 chưa có từ khóa. Cột nguyên nhân ở lượt đúng hoặc mã lạ bị bỏ và đếm vào `data_status.invalid_rows.attempts_trap_type`. Đã bỏ: tỷ lệ lỗi lặp 7 ngày, quy tắc "②+③+④ >50%" và các số D+2/D+7 (cùng bảng `errors`).
- **Ôn tập ngắt quãng (module 5, khóa `review_queue`):** hai khối. `sets`: đề đến hạn, quá hạn (cảnh báo khi trễ quá `set_review_overdue_warn_days`), điểm qua các lượt, đề chưa bắt đầu, đề đã đủ 3 lượt (`mastered`), `gaps_days`, và phút thi thử 7 ngày qua (`minutes_7d`). `question_outcomes`: mỗi câu làm từ 2 lượt trở lên được xếp `stable`, `learned`, `regressed` hoặc `persistent` (sai hai lượt gần nhất). Mỗi câu `persistent` có `answers` (đáp án qua các lượt) và `same_wrong_answer`: `true` là chọn lại đúng đáp án sai cũ (bị một bẫy hấp dẫn kéo lại, cần đọc lại đề và lý do loại đáp án đó), `false` là đổi sang đáp án sai khác (chưa nắm hoặc đoán, cần học lại kiến thức), `null` là chưa biết đáp án ở lượt nào đó. Thẻ và hàng đợi "tự tin nhưng sai" đã hoãn (BACKLOG.md B3, B6).
- **Ôn kiến thức (module 7, khóa `tag_review`):** `status` `ok` hoặc `insufficient_data` (chưa có `tags.csv`). Gồm `total`, `learned`, `unlearned`, `due` (tag đến hạn, `due <= hôm nay`), `overdue` (quá hạn), `gaps_days`, `by_times` (số tag theo số lần đã học, từ 1 đến số lần quy định), `reviews_7d`, `queue` (tối đa `tag_daily_max` tag đến hạn, mỗi tag có `times` (số lần đã học), `due`, `overdue_days`, `lapses`, `questions_n`, `questions_wrong`) kèm `queue_hidden` (số tag đến hạn không hiện), `to_learn` (5 tag chưa học nhiều câu sai nhất), `forgetful` (tag quên từ 2 lần). Số câu sai là câu **lượt đầu** nối qua cột `qtags` của `tags.csv`; tag không có câu nào có `questions_n = 0`, không suy đoán. Lịch xem DATABASE.md mục 4.19.
- **ROADMAP (module 6, khóa `roadmap`):** lấy từ `plan.csv`. `phases`: mỗi giai đoạn có ngày bắt đầu/kết thúc, số ngày, số ngày ôn (`study_days`), `status` (`done`, `current`, `upcoming`), và `questions` (số câu lượt đầu làm được trong khoảng ngày của giai đoạn so với mức kỳ vọng theo tỷ lệ số ngày ôn). `milestones`: mock (đánh số theo thứ tự trong `plan.csv`), G1, G2, hạn khóa lịch, ngày dự phòng, ngày thi, chỉ gồm mốc từ hôm nay trở đi. `goal_phase`: giai đoạn theo tiêu chí (giai đoạn đầu tiên còn tiêu chí chưa đạt: `phase`, `code`, `met`, `total`, `missing`); mỗi giai đoạn trong `phases` có thêm `code` và `goals` (`goals[]` mỗi tiêu chí có `key`, `text`, `have`, `need`, `met`, tùy chọn `missing`; `met`, `total`, `all_met`, P6 là `null`). `todo`: to-do **theo tuần** (tuần của `plan.csv`, thứ 7 đến thứ 6; tuần cuối 8 ngày): `from`, `to`, `days`, `week` (số tuần, `day_from`, `day_to`, `phases`; `null` khi hôm nay ngoài kế hoạch), `items` (mỗi việc có `key`, `kind` = `week` hoặc `review`, `date` = hạn, `text`, `minutes`, `done`, `overdue`, `days_late`), `open`, `overdue`, `done`, `tags_overdue` (mọi tag quá hạn ôn kèm `overdue_days`). Việc `week` là milestone của tuần (khóa `week:<ngày đầu tuần>`), việc `review` là lượt làm lại đề trong `review_schedule.csv` (`pending` hoặc `done`) đến hạn hết tuần. **Quá hạn** = milestone của tuần đã qua mà chưa tích, lịch làm lại đề quá hạn chưa xong, và tag quá hạn; mỗi mục có số ngày trễ (tuần đã qua: tính từ thứ 6 cuối tuần). Xong = đã tích (`data/todo.csv`) hoặc dòng lịch đã `done`; việc xong của tuần đã qua thì không hiện nữa. `today`, `next_days`: phút kế hoạch và mốc (`milestone`, `checkpoint`) của hôm nay và 3 ngày kế tiếp (chỉ để Claude đọc trong JSON; dashboard không còn bảng riêng). `plan.csv` chỉ ghi **mốc** của từng ngày (cột `milestone`), không gán việc cần học từng ngày (to-do chỉ có milestone của tuần), và task ưu tiên lấy từ heatmap (`focus_now`). `timeline`: toàn bộ `plan.csv` để dashboard vẽ timeline (`weeks`: 8 tuần, mỗi tuần một milestone, giai đoạn, mốc và trạng thái; `days`: từng ngày kèm mốc Mock k, G1, G2, dự phòng, hạn khóa lịch và trạng thái `past`/`today`/`future` (chỉ có trong JSON, dashboard không còn bảng từng ngày); `after_plan`: ngày nghỉ và ngày thi). `reviews_due`: đề đến hạn/quá hạn và số câu lỗi cần làm lại D+2, D+7. `focus_now`: top 3 task ưu tiên. `questions.before_study_start`: số câu làm trước ngày bắt đầu ôn. `suggestion`: nội dung `out/suggestion.md` kèm `fresh` (đúng ngày hôm nay) hoặc `null` nếu chưa có file hay sai mẫu.
- **Quy tắc (khóa `triggered_rules` và `rule_checks`):** mỗi lần chạy `report` xét cả 4 quy tắc R1, R2, G1, G2; `rule_checks` cho trạng thái từng quy tắc (`triggered`, `clear`, `insufficient_data`, `not_yet`, `expired`), `triggered_rules` chỉ gồm các quy tắc đang kích hoạt kèm giá trị và hành động đề xuất. R1 xét 30 câu gần nhất của từng domain; R2 dùng heatmap; G1 chỉ xét trong 16–18/12 (RI dưới `rules.G1.ri_pct` và không tăng so với 7 ngày trước), G2 từ 06/01 đến hạn khóa lịch (RI dưới ngưỡng vàng hoặc domain dưới 65%). R3–R8 đã hoãn (BACKLOG.md B8), R9 đã bỏ.

## 9. Quy trình hằng ngày

Mỗi ngày gồm một lần nhập liệu buổi tối, một lần tác vụ tự động buổi sáng và một lần "check PMP" khi anh cần.

0. **Ôn kiến thức (≈10–15 phút, bất kỳ lúc nào trong ngày):** `python pmp.py tags quiz` ôn các tag đến hạn; xong một bài học mới trong `knowledge/` thì `python pmp.py tags learn <mã>`. Claude đọc `python pmp.py tags due` khi anh nhắn "check PMP" để nhắc tag quá hạn, nhưng chỉ nhắc, không tự ghi kết quả ôn thay anh (chấm 0/1/2 là việc của anh). **Ôn thuật ngữ:** gọi `/pmp-terms-review` (tối đa 20 term đến hạn mỗi phiên, xếp vào một queue; hỏi từng term một, anh xác nhận đạt/chưa đạt rồi Claude mới `terms commit`, chỉ commit lượt đầu của term; term chưa đạt bị đẩy lại cuối queue để hỏi lại, phiên kết thúc khi queue rỗng); thêm term mới hoặc chuẩn bị queue cho phiên bằng `/pmp-terms-setup`.
1. **Tối (≤10 phút), anh nhập:** `error` (nguyên nhân R1–R5 cho các câu sai hôm đó, sau khi kết quả đã vào `attempts.csv`), và `import-lms` hoặc `review` nếu hôm đó làm xong một bài test hay làm lại một đề; tích `[x]` các việc đã xong ở to-do trong `out/dashboard.md`, rồi chạy `python pmp.py dashboard` để lưu dấu tích.
2. **Sáng, tác vụ Daily PMP tự chạy** (`report --json`, `dashboard`, review ROADMAP, ghi `out/suggestion.md`, sinh lại dashboard): mở `out/dashboard.md` là thấy section Gợi ý hôm nay, to-do của tuần hiện tại và mục Quá hạn của ROADMAP. **Khi anh nhắn "check PMP"**, Claude chạy `python pmp.py report --json` và `python pmp.py plan --show 3`, đọc `out/report.json`, rồi trả lời theo mẫu dưới.
3. Anh đồng ý hoặc sửa đề xuất → Claude ghi điều chỉnh. Cho đến khi có `plan --apply`, Claude sửa `plan.csv` trực tiếp sau khi anh duyệt (sao lưu trước vào `data/backup/<ngày>/`) và nói rõ đã đổi gì; chưa có bảng `adjustments.csv` (BACKLOG.md B4).
4. **Chủ nhật:** tổng kết tuần: xu hướng RI, Pareto lỗi, các giai đoạn ROADMAP đã qua so với mức câu hỏi kỳ vọng.

### Ví dụ nhập liệu buổi tối

Chạy trong thư mục dự án (Python 3.9 trở lên, không cần cài gì):

```powershell
python pmp.py error --ref domain-people-Q6 --trap R2,R4 --phrase "submit a change request" --why "Phải phân tích tác động trước khi nộp CR"
```

Ôn tập ngắt quãng (đăng ký đề một lần, rồi ghi mỗi lượt làm lại):

```powershell
python pmp.py sets scan
python pmp.py review --set domain-people --correct 62
python pmp.py plan --show 3
```

Làm lại một đề LMS và lưu đáp án đã chọn của từng câu (thay cho `review --correct`, vì script tự đếm đúng/sai):

```powershell
python pmp.py import --lms domain-people --answer-template
```

Điền `My Answer` cho cả 80 câu trong `question-bank/domain-people/wrong-answer-v2.md`, rồi:

```powershell
python pmp.py import --lms domain-people
python pmp.py sets check
```

Thêm `--dry-run` vào bất kỳ lệnh nào để xem trước mà chưa ghi.

### Mẫu trả lời "check PMP"

| Phần | Nội dung |
| --- | --- |
| Trạng thái | Còn X ngày · RI · domain sàn · đèn Go/No-go · giai đoạn ROADMAP đang chạy |
| Điểm yếu | Top 3 task cần xử lý, kèm số câu làm nền |
| Quy tắc kích hoạt | Mã quy tắc + giá trị kích hoạt + hành động đề xuất |
| Kế hoạch hôm nay | Trọng tâm trong `plan.csv`, việc quá hạn trong to-do (`roadmap.todo`), đề đến hạn làm lại, task ưu tiên theo heatmap; đối chiếu với gợi ý trong `out/suggestion.md` nếu có |
| Cần anh quyết | Điều chỉnh cần duyệt; gần G1/G2 thì nêu hạn chót cụ thể |

Nguyên tắc khi tư vấn:

- **Chỉ dùng số liệu từ `report.json`.** Dữ liệu chưa đủ (ví dụ task <10 câu) thì nói rõ là chưa đủ, không suy đoán.
- Không gọi bất kỳ ngưỡng nào là "điểm đỗ"; điểm mock giữa các nguồn không quy đổi cho nhau được.
- Gọn: một màn hình là đọc xong, không lặp lại cả bảng dữ liệu.

## 10. Lộ trình 57 ngày

Từ 28/11/2026 các giai đoạn **đi theo tiêu chí hoàn thành** (bảng dưới), không chỉ theo ngày: lịch ngày trong `plan.csv` là khung dự kiến, còn giai đoạn thực tế là giai đoạn đầu tiên chưa đạt đủ tiêu chí (khóa `roadmap.goal_phase`). Tổng cộng 6 giai đoạn, 4 mock, 2 cổng quyết định; mock cuối là **09/01**, cách ngày thi 9 ngày.

- G1 (hết 18/12) là lần cuối dời lịch miễn phí; G2 (06/01) dời lịch mất US$70.
- Ngân sách thời gian gợi ý: 1,5 giờ ngày thường, 3–4 giờ cuối tuần, dự phòng Giáng sinh, Tết Dương lịch và đợt chốt release cuối năm.
- Lịch từng ngày nằm trong `data/plan.csv` (57 dòng, 21/11/2026 đến 16/01/2027): chỉ có **mốc** của ngày (mock, cổng G1/G2, ngày dự phòng, bắt đầu giai đoạn, hạn chót), **không gán việc cần học**; anh tự chọn việc mỗi ngày (đổi ngày 23/11/2026, bản cũ có nội dung từng ngày ở `data/backup/2026-11-23/plan-before-milestone-only.csv`). Sáu giai đoạn (khung ngày dự kiến, mỗi giai đoạn bám các tuần của milestone): P1 Initial - Bắt đầu và thử nghiệm (21–27/11, D1–D7) · P2 Đạt đủ tài liệu ôn tập và heatmap (28/11–04/12, D8–D14) · P3 Đạt đủ tài nguyên ôn tập tối thiểu, có Mock 1 và G1 (05–18/12, D15–D28) · P4 Vá lỗ hổng, có Mock 2 (19/12–01/01) · P5 Luyện bền và ôn lỗi, có Mock 3 và G2 (02–08/01) · P6 Giai đoạn cuối, có Mock 4 (09–16/01).
- **Tiêu chí hoàn thành từng giai đoạn** (anh đặt 28/11/2026; ngưỡng nằm ở `config.json` mục `phase_goals`, kết quả ở `roadmap.phases[].goals`). **Mục tiêu câu hỏi là 1.000 câu** (`question_target`, trước đó 1.200):
  - **P1:** làm ít nhất 1 bài test full (180 câu; anh ghi "180 phút", hiểu là bài đủ 180 câu) · làm lại ít nhất 1 bài test (bất kỳ) lần 2 · ôn ít nhất 3 tag kiến thức · ôn ít nhất 1 tag đến lần thứ 2.
  - **P2:** heatmap đủ dữ liệu ở cả 26 task (mỗi task từ 10 câu) · ôn 10 tag có nhiều câu sai nhất (số câu sai lượt đầu nối qua `tags.csv`).
  - **P3:** làm ít nhất 700 câu lượt đầu (70% mục tiêu).
  - **P4:** ít nhất 10 task heatmap đạt mức chấp nhận được (từ 65%, `rules.task_red_pct`) · học qua lần 1 tất cả 45 tag (dòng `learned = 1` trong `tag_reviews.csv`).
  - **P5:** đạt 100% mục tiêu câu hỏi (1.000 câu lượt đầu).
  - **P6:** không đặt tiêu chí số (Mock cuối, ôn lỗi và tag, tinh chỉnh).
  - Quy ước đếm (đổi ngày 29/11/2026): **trạng thái "đã ôn" bắt đầu ngay khi học lần 1.** Số lần học của một tag = số dòng của tag trong nhật ký `tag_reviews.csv` (1 dòng học lần 1 + mỗi lần `tags review`/`tags quiz` một dòng). "Ôn tag" = tag có từ 1 lần học; "ôn đến lần thứ 2" = tag có từ 2 lần học (đã học và ôn ít nhất 1 lần); áp dụng cả cho tiêu chí P1 và P2. "Học qua lần 1 tất cả 45 tag" của P4 là số tag có dòng học lần 1; "làm lại lần 2" là lượt `round` ≥ 2 của một bài test (cả đề hoặc `missed_only`). Script chỉ đếm; đạt hay chưa đạt không tự đổi `plan.csv`. Bản cũ: `data/backup/2026-11-28/plan-before-goal-phases.csv`, `config-before-phase-goals.json`.
- Bốn mock: **T7 12/12, CN 27/12, CN 03/01, T7 09/01** (Mock 2 dời từ 20/12 sang 27/12 ngày 28/11/2026 để có 15 ngày học từ lỗi của Mock 1). Mock 1 nằm trước G1; Mock 2 + 3 nằm trước G2. Chỉnh được trong `plan.csv` hoặc qua `plan --apply`.
- Năm ngày dự phòng (`is_buffer = 1`): 04/12, 11/12, 25/12 (Giáng sinh), 31/12 (chốt release), 01/01 (Tết Dương lịch, đúng D42). Không ngày dự phòng nào xếp việc: to-do bỏ qua các ngày này và lịch làm lại đề không xếp vào đó.
- **Milestone theo tuần (điều chỉnh 28/11/2026):** cột `milestone` của `plan.csv` chỉ còn **một milestone mỗi tuần**, đặt ở ngày đầu tuần (thứ Bảy; 8 tuần: 21/11, 28/11, 05/12, 12/12, 19/12, 26/12, 02/01, 09/01). Mock, G1/G2, ngày dự phòng và hạn khóa lịch vẫn được nhận từ cột `checkpoint`, `is_buffer` và `config.json`, nên không cần chữ trong `milestone`. Lý do điều chỉnh: sau 8 ngày anh đã làm 460 câu nhưng RI chỉ 42,4%, 6 đề làm lại và 14 tag quá hạn chưa xong, quỹ giờ thực tế khoảng 1 giờ ngày thường và 6–8 giờ cuối tuần. **Dữ liệu ôn tập từng tag (`tags.csv`, `tag_reviews.csv`) và lịch làm lại đề (`review_schedule.csv`) giữ nguyên, không đổi.** Bản cũ: `data/backup/2026-11-28/plan-before-weekly-milestones.csv`.
- **Dời mốc giai đoạn (điều chỉnh 30/11/2026):** P1 còn D1–D7 (21–27/11), P2 D8–D14 (28/11–04/12), P3 bắt đầu từ D15 (05/12) và vẫn kết thúc D28 (18/12) nên dài 14 ngày; P4–P6 giữ nguyên. Tiêu chí từng giai đoạn trong `config.json` không đổi, chỉ đổi cột `phase` và chữ `milestone` của tuần 1–3 trong `plan.csv`. Bản cũ: `data/backup/2026-11-30/plan-before-phase-shift.csv`.
- **Không còn phút kế hoạch** (đã bỏ cột `planned_min` ngày 23/11/2026; bản cũ có ngân sách 6.485 phút ở `data/backup/2026-11-23/plan-before-drop-planned-min.csv`): mức câu hỏi kỳ vọng tính theo số ngày ôn, không theo giờ. Lịch làm lại đề SR (`review_schedule`) xếp riêng.
- **Điều chỉnh đã duyệt 22/11/2026, nay chỉ còn là lịch sử** (số phút và nội dung từng ngày đã bỏ khỏi `plan.csv`; sao lưu `data/backup/2026-11-22/plan-before-sap-lai-23-25-11.csv`): hôm đó hai đề 80 câu (`domain-process`, `domain-business`) cùng đến hạn 23/11, cần khoảng 265 phút so với 90 phút kế hoạch. Sắp lại: 23/11 làm lại `domain-process` (120 phút), 25/11 làm lại `domain-business` (120 phút, trễ 2 ngày so với hạn; `review_schedule.csv` giữ nguyên); 40 câu mới của hai ngày này (20 câu PR2, 20 câu PR4) dời sang 04/12 (50 phút). Đổi: 23/11 và 25/11 từ 90 lên 120 phút, 04/12 từ 0 lên 50 phút; thẻ (đã hoãn) bỏ khỏi 23/11.

## 11. Cần chốt

Bốn câu hỏi quyết định cách viết script. Nếu anh chưa trả lời, dùng mặc định dưới đây nhưng nói rõ là đang dùng mặc định:

| Câu hỏi | Mặc định |
| --- | --- |
| Ngôn ngữ | Python 3 thư viện chuẩn |
| Nơi để dữ liệu | Ngay trong `E:\Project\pmp-test` |
| Nguồn đề chính | Chưa rõ: hỏi anh (Study Hall / TIA / PrepCast / khác, và có xuất được kết quả từng câu không). Ngưỡng sẵn sàng phụ thuộc nguồn |
| Flashcard | Hoãn (BACKLOG.md B3); khi làm: hàng đợi Leitner trong `cards.csv`, đổi sang Anki nếu anh đang dùng |

## 12. Khi giải thích đáp án hoặc ôn kiến thức

Áp dụng cho các file `wrong-answer-v*.md` và `knowledge/*.md`, không chỉ riêng dashboard.

Anh sai chủ yếu do **đọc sai ý câu hỏi**, không phải thiếu kiến thức: đáp án chọn thường là việc đúng của PM nhưng sai thời điểm, sai cấp, bỏ qua quyết định đã có, hoặc dính bẫy từ khóa. Vì vậy mỗi lời giải cần có:

1. Dòng **"Câu hỏi thực chất là gì?"** (một câu).
2. Tên **loại bẫy** nếu anh chọn sai (bảng 5 bẫy trong `pmp_experiement.md`).
3. Đáp án đúng và lý do ở đúng thời điểm trong đề.

Văn phong: tiếng Việt, viết cho sinh viên năm nhất hiểu được, ví dụ cụ thể, giữ định dạng các file `wrong-answer-v*.md` hiện có (xem Question 6 của bộ People làm mẫu: bối cảnh → vì sao đáp án sai sai → vì sao đáp án đúng đúng).

## 13. Giới hạn đã biết

- Chưa thấy việc PMI chính thức ghi PMBOK 8 là tài liệu tham chiếu, cũng chưa thấy tên 4 mức đánh giá trong Handbook 2026.
- Ngưỡng 60% của Study Hall lấy từ tài liệu 10/2023.
- Điểm mock giữa các nguồn không quy đổi cho nhau được; không con số nào là "điểm đỗ".
- Ngày thi giả định là 18/01/2027. Nếu giờ thi hoặc ngày khác, chỉ cần sửa `config.json`.
- **Bộ LMS không có nhãn task, approach, độ tự tin, thời gian.** `import-lms` điền được domain và task (theo `--classify` hoặc `--domain`), dạng câu (theo số đáp án phải chọn), đáp án đã chọn và đúng/sai. Heatmap theo task và R2 cần câu đã gán task (qua `questions.csv`, `tag_map.csv` hoặc `--classify`); RI, R1, G1, G2 chỉ cần domain.
- **Chưa có bảng ánh xạ ECO 2021 sang 2026.** PMI không công bố; cột `legacy_code` của `eco_tasks.csv` đang trống. File xuất từ nền tảng dùng nhãn ECO 2021 chỉ nhập được sau khi anh điền cột đó (nhiều nhãn cách nhau bằng `;`) và chạy `import --eco 2021`. Nhãn ECO 2026 (`PE3`, `People Task 3`...) nhập được ngay.
- Định dạng file xuất của nền tảng luyện đề anh dùng (Study Hall, TIA, PrepCast...) chưa được thử với file thật; `import` dựa trên tên cột phổ biến. Nếu cột đặt tên khác, dùng `--map`, và gửi một file mẫu để tôi bổ sung nhận dạng.
- `plan --apply` chưa làm, và bảng `adjustments.csv` đã hoãn (BACKLOG.md B4): Claude sửa `plan.csv` sau khi anh duyệt, sao lưu trước và nói rõ đã đổi gì; `report` chưa đánh dấu quy tắc vừa áp dụng.

## 14. Điều không làm

- **Bỏ qua `draft.md`** (file nháp cá nhân của anh ở thư mục gốc). Khi quét hoặc tìm kiếm dự án (Glob, Grep, Explore, liệt kê file), không đọc, không trích dẫn, không tính nội dung của nó vào phân tích, và không sửa hay xóa nó. Ngoại lệ duy nhất: anh nhắc đích danh `draft.md` trong yêu cầu.
- Không bịa số liệu, không đưa dữ liệu mẫu vào `data/`.
- Không sửa `plan.csv`, hay file trong `knowledge/` và `question-bank/` khi chưa được yêu cầu hoặc chưa được duyệt. Tác vụ định kỳ Daily PMP chỉ được ghi vào `out/` (ngoại lệ: lệnh `dashboard` cập nhật `data/todo.csv` khi anh vừa tích việc; tác vụ không tự sửa file nào khác).
- Không tự kích hoạt quy tắc R1–R2/G1–G2: script báo, Claude đề xuất, anh quyết.
- Không hứa hẹn kết quả thi ("chắc chắn đỗ"). Chỉ nói về mức sẵn sàng theo ngưỡng kinh nghiệm.
- Không cài thêm thư viện, dịch vụ cloud hay đẩy dữ liệu học ra ngoài máy anh nếu chưa hỏi.
- Ngày tháng dùng `dd/mm/yyyy` khi nói chuyện, `YYYY-MM-DD` trong CSV.

## 15. Nguồn

[ECO PMP 2026](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/new-pmp-examination-content-outline-2026.pdf) · [PMI Certification Handbook](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/generic-certification-handbook.pdf?rev=50817fae4cd644b2b29df06898e27a33) · [PMI: PMP Exam Preparation](https://www.pmi.org/certifications/project-management-pmp/pmp-exam-preparation) · [PM PrepCast: sample test](https://www.project-management-prepcast.com/pmp-practice-exam-questions-sample-test) · [PMTI: exam simulator guide](https://www.4pmti.com/learn/pmp-exam-simulator-guide/) · [Roediger & Karpicke 2006](https://journals.sagepub.com/doi/10.1111/j.1467-9280.2006.01693.x)
