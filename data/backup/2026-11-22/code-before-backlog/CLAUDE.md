# CLAUDE.md — Thiết kế chính: Dashboard theo dõi ôn thi PMP

File này là **tài liệu thiết kế chính** của dashboard và là hướng dẫn cho Claude khi làm việc trong thư mục này. Đọc hết trước khi viết code hoặc tư vấn.

| Tài liệu | Vai trò |
| --- | --- |
| **CLAUDE.md** (file này) | Thiết kế chính: mục tiêu, kỳ thi, ngưỡng, 8 module, quy tắc điều chỉnh, script CLI, quy trình hằng ngày |
| [DATABASE.md](DATABASE.md) | Thiết kế lưu trữ dữ liệu: từng bảng, từng trường, lý do lưu, quy tắc toàn vẹn |

Nếu hai file mâu thuẫn: **CLAUDE.md quyết định logic và hành vi, DATABASE.md quyết định tên bảng và tên trường**. Phát hiện lệch thì báo anh rồi sửa cả hai.

## 1. Mục tiêu và cách vận hành

Dashboard cá nhân để theo dõi quá trình ôn thi PMP của người dùng (gọi là "anh"; trả lời bằng **tiếng Việt**, giữ nguyên thuật ngữ PMP bằng tiếng Anh).

- **Ngày thi: thứ Hai 18/01/2027** (giả định năm 2027, chỉnh trong `config.json`, các mốc tự tính lại). Ôn từ 21/11/2026 đến 16/01/2027 = **57 ngày**, 17/01 nghỉ hẳn.
- **Vận hành bằng script:** dữ liệu trong file CSV, một script CLI Python vừa nhập liệu vừa tính toán. **Script chỉ tính số**, không tự sửa kế hoạch. Claude đọc kết quả `report` rồi tư vấn, và chỉ sửa kế hoạch sau khi anh đồng ý.
- Ngày thi đã dời một lần (từ CN 17/01 sang T2 18/01), nên mọi mốc lùi 1 ngày so với bản đầu: hạn đổi lịch miễn phí là 18/12/2026, hạn khóa lịch 16/01/2027 (cùng giờ với giờ thi, tức 48 giờ trước giờ thi), cổng G1 16–18/12, G2 06/01.

## 2. Cấu trúc thư mục

```
pmp-test/
  CLAUDE.md                  # thiết kế chính (file này)
  DATABASE.md                # thiết kế lưu trữ dữ liệu
  draft.md                   # nháp cá nhân của anh — Claude BỎ QUA (xem mục 14)
  knowledge/                 # 57 file pmp_*.md, mỗi file một chủ đề (đã có)
  question-bank/             # mỗi thư mục con là MỘT BÀI TEST, tên thư mục = tên bài test (hiện 3 bài × 80 câu = 240 câu)
    domain-people/           #   question.md (nội dung đề) · wrong-answer-v1.md, wrong-answer-v2.md... (mỗi lượt một file, chỉ các câu sai + lời giải thích)
    domain-process/          #   · tag-stats.md (thống kê tag anh tự lập, script không đọc). Metadata (đáp án đúng, tag,
    domain-business/         #   đáp án anh chọn, ngày, phút) nằm ở CSV: xem DATABASE.md mục 2, "Quy tắc lưu một bài test"
    pmp_experiement.md       # bảng keyword đã học + quy trình đọc đề + 5 loại bẫy
  config.json                # ngày thi, trọng số ECO, ngưỡng theo nguồn, số buffer, tham số quy tắc
  data/                      # các file CSV, xem DATABASE.md
    eco_tasks.csv            #   đã có (26 task)
    plan.csv                 #   đã có (57 ngày)
                             #   các file còn lại tạo khi viết lệnh nhập liệu
  out/                       # report.json, dashboard.md — file sinh ra (`report --json`, `dashboard`), không sửa tay
  pmp.py                     # CLI: nhập liệu (log, well, error, retest, mock) và report
  pmp_report.py              # logic tính số của report: hàm thuần, không đọc hay ghi file
  pmp_sr.py                  # quy tắc lập lịch Spaced Repetition (đề và thẻ): hàm thuần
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

PMI không công bố điểm đỗ, nên script dùng ngưỡng kinh nghiệm riêng cho từng nguồn đề (lưu trong `config.json`), **chỉ tính lượt làm lần đầu**.

| Nguồn đề | Ngưỡng tổng (mặc định) | Ngưỡng domain sàn | Căn cứ |
| --- | --- | --- | --- |
| PMI Study Hall | ≥65% | ≥60% | PMI cho biết phần lớn người đạt ≥60% ổn định đã đỗ lần đầu (tài liệu 10/2023, không dự đoán được kết quả) |
| PM PrepCast | ≥75% | ≥70% | PrepCast: ≥75% ổn định ở lần làm đầu là dấu hiệu tốt |
| TIA (Andrew Ramdayal) | ≥75–80% | ≥70% | Truyền miệng, độ tin cậy thấp |
| Nguồn khác | ≥75% | ≥70% | PMTI: 70–75% mỗi domain trên mock có bấm giờ |

Tất cả là ngưỡng kinh nghiệm, không phải điểm đỗ. **Sau 2 mock đầu nên hiệu chỉnh lại theo dữ liệu thực của anh.**

## 5. Tám module của dashboard

Mọi module tính từ các file CSV (xem [DATABASE.md](DATABASE.md), mục 7 có bảng liệt kê bảng nào nuôi module nào). Cột cuối cho biết khóa nào trong `report --json` chứa kết quả để Claude đọc.

| # | Module | Chỉ số chính | Ngưỡng cảnh báo | Nguồn dữ liệu | Khóa JSON |
| --- | --- | --- | --- | --- | --- |
| 1 | Tổng quan & mức sẵn sàng | Ngày còn lại; Readiness Index (RI) = Σ(độ chính xác domain × 0,33/0,41/0,26) trên khoảng 150 câu gần nhất (chia theo tỷ trọng domain); domain sàn; cổng Go/No-go | RI xanh ≥75%, vàng 65–74%, đỏ <65%; domain <70% | attempts, mocks | `overview` |
| 2 | Kế hoạch vs thực tế | Burndown 26 task; ô Câu lượt đầu `{số câu}/1200` (mục tiêu 1.200); SPI = giờ hiệu quả ÷ giờ kế hoạch; buffer còn lại | SPI <0,85; chậm >15%; buffer ≤2 trước D42 | plan, study_log | `progress` |
| 3 | Heatmap điểm mạnh/yếu | Độ chính xác theo 26 task (30 câu gần nhất), theo approach, theo dạng câu; top 5 điểm ưu tiên ôn | Task <65% đỏ; <10 câu = chưa đủ dữ liệu | attempts | `heatmap`, `priorities` |
| 4 | Log mock exam | % tổng, 3 domain, approach; giây/câu theo 3 phần; đổi đáp án đúng→sai / sai→đúng | Phần 3 thấp hơn phần 1 ≥8 điểm % | mocks | `mocks` |
| 5 | Error log | Cơ cấu nguyên nhân ①–⑥ (Pareto); tỷ lệ phân tích lỗi; tỷ lệ lỗi lặp 7 ngày | Lỗi lặp >20%; ②+③+④ >50% = vấn đề mindset | errors | `errors` |
| 6 | Spaced repetition & Active Recall | Đề làm lại đến hạn / quá hạn và điểm qua các lượt; nhóm câu sai dai dẳng (`persistent`); thẻ đến hạn / quá hạn; true retention; hàng đợi "tự tin nhưng sai" (test lại D+2, D+7) | Retention <80%; thẻ quá hạn > khối lượng 1 ngày; đề quá hạn >3 ngày | review_schedule, review_sessions, sets, attempts, errors, cards + card_reviews (hoặc Anki) | `review_queue` |
| 7 | Nhật ký học & sức khỏe | % học chủ động; giờ hiệu quả = phút × tập trung/5; streak; ngủ, mệt, tải công việc | Active <60% từ tuần 3; mệt ≥4 hai ngày; ngủ <6 giờ | study_log, wellbeing | `habits` |
| 8 | Calibration & điều chỉnh | Ma trận tự tin × đúng/sai; Brier score; bias = tự tin TB − tỷ lệ đúng; quy tắc đang kích hoạt | "Tự tin – sai" >10%; bias > +10 điểm % | attempts, adjustments | `calibration`, `triggered_rules` |

**Nguyên nhân lỗi (root_cause):** ① hổng kiến thức · ② đọc sai/bỏ sót từ khóa · ③ sai mindset PMI · ④ bẫy đáp án gần đúng · ⑤ áp lực thời gian/mệt · ⑥ công thức/tính toán.

Nếu ②, ③ hoặc ④ thì ghi thêm `trap_type` (1–5) theo 5 loại bẫy trong `question-bank/pmp_experiement.md`: từ khóa · chi tiết gây nhiễu · nhảy cóc · sai cấp (portfolio vs project) · nhìn lại quá khứ. Chỉ dùng hai hệ này, không tạo hệ phân loại thứ ba.

**Module 9 (tùy chọn, độ phủ kiến thức):** đọc bảng keyword trong `question-bank/pmp_experiement.md` (cột *Learned Daily*, *Learned Date*; 57 chủ đề ↔ file trong `knowledge/`) để cho biết đã học bao nhiêu chủ đề, chủ đề nào còn `0`. Chỉ làm khi anh yêu cầu. Bảng đó do anh tự cập nhật bằng tay và định dạng chưa đồng nhất (có dòng thiếu cột, có giá trị `0*`), nên parser phải chịu được dòng lỗi.

## 6. Bộ quy tắc điều chỉnh lộ trình

Script kiểm tra các điều kiện mỗi lần chạy `report` và trả về danh sách quy tắc đang kích hoạt. **Claude đề xuất hành động và chỉ ghi vào `adjustments.csv` khi anh đồng ý.** Không tự kích hoạt quy tắc nào.

| Mã | Điều kiện | Hành động |
| --- | --- | --- |
| R1 | Một domain <65% (30 câu gần nhất) | 3 ngày tới dành 50% thời gian luyện câu cho domain đó |
| R2 | Task <60% với ≥10 câu | Học lại task + 20 câu chọn lọc; test lại sau 3 ngày |
| R3 | SPI <0,85 ba ngày liên tiếp | Dùng 1 buffer day; cắt đọc thụ động trước, giữ Anki và review lỗi |
| R4 | Thẻ quá hạn > khối lượng 1 ngày | Ngừng thẻ mới đến khi hết nợ |
| R5 | Mệt ≥4 hai ngày liền hoặc ngủ <6 giờ | Ngày phục hồi: chỉ 20–30 phút Anki |
| R6 | Lỡ 1 ngày | Chia phần thiếu vào 2–3 ngày sau (+20–30 phút/ngày) |
| R7 | Lỡ ≥3 ngày trong 1 tuần | Lên lại kế hoạch tuần theo top điểm ưu tiên ôn |
| R8 | Mock: phần 3 thấp hơn phần 1 ≥8 điểm % | Thêm 1 buổi 120 câu liên tục mỗi tuần |
| R9 | Agile + hybrid thấp hơn predictive ≥10 điểm % | Đọc lại Agile Practice Guide, ưu tiên câu agile/hybrid |
| G1 (16–18/12) | Mock 1 <60% và RI không tăng | Cân nhắc dời lịch **trước hết ngày 18/12** (miễn phí) |
| G2 (06/01) | 2 mock gần nhất dưới ngưỡng nguồn hoặc có domain <65% | Cân nhắc dời lịch (US$70); quyết định trước 16/01 |

Mọi ngưỡng ở đây là khuyến nghị kinh nghiệm, chỉnh được trong `config.json`. Không tư vấn đổi lịch thi như một lệnh: nêu số liệu, quy tắc G1/G2 nói gì, hạn chót và chi phí để anh quyết.

## 7. Dữ liệu

Toàn bộ thiết kế lưu trữ (9 bảng CSV + `config.json`, từng trường và lý do lưu, quan hệ, quy tắc toàn vẹn, sao lưu) nằm ở **[DATABASE.md](DATABASE.md)**. Những điều Claude phải nhớ khi chạm vào dữ liệu:

- Chỉ tính **lượt làm lần đầu** (`first_attempt = 1`) vào độ chính xác và RI. Các lượt làm lại đề theo Spaced Repetition (`round` ≥ 2) chỉ dùng cho module 6, vì làm lại cùng đề thì điểm tăng một phần do nhớ đáp án.
- Ôn tập chia ba tầng: cả đề (`sets`, `review_schedule`), một câu sai (`errors.retest_*`), khái niệm (`cards`). Lịch làm lại đề do script tính; Claude chỉ đọc và nhắc, không tự sửa `review_schedule.csv`.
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
| `log`, `mock`, `error`, `well` | Anh | Nhập nhanh, kiểm tra hợp lệ (mã task, thang điểm, ngày); ghi vào `data/` và in tóm tắt. Thiếu tham số mà đang ở terminal thì script hỏi từng trường |
| `retest --ref <mã> --stage d2\|d7 --result 1\|0` / `retest --list` | Anh | Ghi kết quả làm lại câu lỗi vào `errors.csv` (sửa tại chỗ, có sao lưu); `--list` liệt kê câu lỗi đến hạn làm lại |
| `sets scan` / `sets add ...` / `sets list` | Anh | Đăng ký các đề có thể làm lại. `scan` tự nhận 3 bộ trong `question-bank/` (`domain-people`, `lms-process`, `lms-business`, mỗi bộ đếm theo các dòng `## Question N`) |
| `sets check` | Anh, Claude | Chỉ đọc. Kiểm tra `question.md` và mọi `wrong-answer-vN.md` của từng đề: đúng mẫu (báo theo dòng), khớp nhau (đáp án nằm trong lựa chọn, số đáp án đúng bằng `Select`, `Correct Answer` không đổi giữa các lượt), và khớp `attempts.csv` (phát hiện file sửa sau khi nhập). Thoát với mã 1 nếu có vấn đề |
| `review --set <set_id> --correct N [--n N] [--scope full\|missed_only] [--date D]` | Anh | Ghi một lượt làm cả đề (lượt đầu cũng dùng lệnh này), rồi tự xếp lịch lượt sau theo DATABASE.md mục 4.10. `missed_only` chỉ ghi lượt làm lại câu sai, không đổi lịch |
| `card add` / `card review --id c-1 --result 1\|0` / `card list [--all]` | Anh | Thẻ Active Recall dạng hộp Leitner (mặc định, dùng khi không dùng Anki): thêm thẻ, ghi một lần tự nhớ (nhớ lên hộp, quên về hộp 1), liệt kê thẻ đến hạn |
| `import <file.csv> --source <tên> [--date D] [--map "cột=trường,..."] [--eco 2026\|2021] [--set-type ...] [--skip-invalid]` | Anh | Nhập kết quả từng câu xuất từ nền tảng luyện đề vào `attempts.csv`. Tự nhận dạng cột theo tên (hoặc chỉ rõ bằng `--map`), tự đặt `round` và `first_attempt`, **bỏ qua dòng trùng** (cùng mã câu, ngày, kết quả) nên nhập lại cùng file không nhân đôi. **Tất cả hoặc không gì**: một dòng lỗi thì không ghi gì và báo số dòng, trừ khi có `--skip-invalid` |
| `import --lms <set_id> [--round N] [--date D]` | Anh | Nhập **một lượt** của bộ LMS từ `question-bank/.../wrong-answer-vN.md` (mặc định lượt kế tiếp sau lượt cuối đã có trong `attempts.csv`; không nhảy cóc, không nhập hai lần). Script tự tính đúng/sai bằng cách so `My Answer` với `Correct Answer`, ghi `attempts` (có `answer`), ghi `review_sessions` nếu chưa có lượt đó và xếp lịch lượt sau; từ lượt 2 trở đi in so sánh với lượt trước. **Tất cả hoặc không gì**: file sai mẫu hoặc chưa điền hết `My Answer` thì không ghi gì và báo số dòng |
| `import --lms <set_id> --answer-template [--date D]` | Anh | Tạo `wrong-answer-vN.md` mẫu cho lượt kế tiếp: `Correct Answer` chép sẵn từ lượt trước, `My Answer` để trống. Không ghi đè file đã có |
| `import --lms <set_id> --tag-template` / `--update-tasks` | Anh | Câu LMS chỉ có tag kiến thức, không có task ECO. `--tag-template` tạo `data/tag_map.csv` liệt kê các tag; anh điền `task_code` rồi `--update-tasks` gán task cho các câu đã nhập (để vào heatmap theo task) |
| `import-lms <file.html> [--set tên] [--date D] [--set-minutes M] [--domain d] [--classify f.csv]` | Anh | Nhập trang "Attempt review" của Moodle LMS (file `.html` lưu từ trình duyệt) thành một bài test đầy đủ theo DATABASE.md (thư mục `question-bank/`, `sets`, `questions`, `attempts`, `review_sessions`, lịch làm lại, khung `wrong-answer-v1.md`). Bài test đã có thì là lượt làm lại. Mã: `pmp_lms_html.py` (đọc HTML, hàm thuần). Chỉ dạng multichoice |
| `report` / `report --json` | Claude | In bản tóm tắt; `--json` ghi thêm `out/report.json` (chỉ đọc `data/`). Gồm: data_status, overview, progress, heatmap, priorities, mocks, errors, review_queue, habits, calibration, triggered_rules, rule_checks; `modules_pending` liệt kê khóa chưa tính (hiện rỗng) |
| `plan --show N` | Claude | Chỉ đọc: N ngày tới (mặc định 3) cùng đề, thẻ, câu lỗi đến hạn làm lại |
| `plan --apply <rule>` | Claude | **Chưa làm.** Sẽ áp điều chỉnh đã duyệt vào `plan.csv` và `adjustments.csv` |
| `dashboard [--open] [--out đường_dẫn]` | Anh | Sinh `out/dashboard.md` (một file Markdown; `--open` mở bằng ứng dụng mặc định của `.md`). Chỉ đọc `data/`; tính lại toàn bộ từ dữ liệu mỗi lần chạy, nên chạy lại sau khi nhập liệu. Giải thích từng phần ở [DASHBOARD.md](DASHBOARD.md) |

### Quy tắc cài đặt

- `report` là lệnh **chỉ đọc**: không được ghi vào `data/`, chỉ ghi `out/report.json`.
- `plan --apply` là lệnh duy nhất sửa `plan.csv`, và luôn ghi kèm một dòng vào `adjustments.csv`. Chỉ chạy sau khi anh duyệt.
- `dashboard` sinh `out/dashboard.md` một file Markdown, không tải gì từ mạng. Ngưỡng và số đích (như `75` trong `RI/75%`) lấy từ kết quả `report` (tức `config.json`), không hard-code. Cách trình bày ở "Dashboard Markdown" bên dưới.
- Mọi ngưỡng, trọng số, ngày thi nằm trong `config.json`; không hard-code ngày trong code.
- Khi dữ liệu chưa đủ (task <10 câu, chưa có mock, chưa đủ 150 câu) trả `null` kèm lý do `insufficient_data`, không bịa số và không chia cho 0.
- Viết test nhỏ bằng `unittest` cho các hàm tính toán (RI, SPI, Brier, kích hoạt quy tắc) với dữ liệu mẫu, chạy trước khi báo xong.
- Tùy chọn chung của mọi lệnh nhập liệu: `--dry-run` (chỉ kiểm tra và hiển thị, không ghi), `--force` (bỏ qua các cảnh báo có thể bỏ qua, như trùng dòng hoặc mã câu chưa có trong `attempts.csv`), `--root` (thư mục dự án, dùng cho test). Lệnh sửa dòng đã có (`well --replace`, `retest`) luôn sao lưu vào `data/backup/<ngày>/` trước.
- Làm theo từng bước nhỏ (bước 1–6 đã xong): (1) `config.json` + `eco_tasks.csv` + `plan.csv`, (2) nhập liệu `log/error/well/mock/retest`, (3) `report` cho module 1–5, (4) module 6–8 + quy tắc, (5) `dashboard`, (6) `import`. Xong mỗi bước, cho anh thấy kết quả chạy thật rồi mới sang bước sau.

### Dashboard Markdown (`pmp_dashboard.py`)

Bố cục từ trên xuống: tiêu đề; **Readiness Index dạng `{điểm hiện tại}/75%`** (số 75 là ngưỡng đèn xanh lấy từ `config.json`) cùng 3 ô số (ngày còn lại, câu lượt đầu dạng `{số câu}/1200` kèm phần trăm, buffer); **Các bài test trong question-bank** (bảng: tên, số câu đúng/tổng của lần làm gần nhất, ngày làm gần nhất, ngày dự định làm tiếp theo; sắp giảm dần theo ngày dự định làm tiếp theo); **Tiến độ** (burndown 26 task, phút thi thử 7 ngày qua); **Điểm mạnh, điểm yếu** (heatmap 26 task, top 5 ưu tiên, độ chính xác theo domain); **Ôn tập ngắt quãng và Active Recall**; **Thói quen và calibration**. Chân trang ghi giờ tạo và số dòng từng bảng. Đã bỏ: ô SPI, ô Task đã chạm, ô Mock gần nhất, mục "Mock và sổ lỗi" (mock và sổ lỗi vẫn tính trong `report`), mục "Việc cần quyết hôm nay" (quy tắc vẫn nằm trong `report`; xem DASHBOARD.md mục 8).

Quy tắc trình bày (file là Markdown thuần, không có SVG, CSS hay JS):

- Biểu đồ được thay bằng **bảng số liệu**: độ lớn là số và phần trăm, không có thanh khối hay đường xu hướng.
- Trạng thái luôn có **biểu tượng và chữ** (🟢 🟡 🟠 🔴 ℹ️, ⚠️ trước chỉ số vượt ngưỡng), không bao giờ chỉ có một dấu hiệu.
- **Tên và nhãn lấy từ CSV luôn đi qua `esc()`** (trong ô bảng thì `table()` tự làm): không thể tạo bảng, in đậm, liên kết hay thẻ HTML. Chuỗi chính tả viết bao Markdown phải bọc `raw()`.
- Ngưỡng và số đích lấy từ kết quả `report`, không hard-code. Chưa đủ dữ liệu thì hiện `–` hoặc dòng chữ nghiêng nói rõ lý do, không bịa số.
- Phút thi thử liệt kê các bài test đã làm trong từng ngày (7 ngày gần nhất); số phút của mỗi bài lấy từ `sets.minutes`, tổng phút = tổng số phút của các bài test đó. Bài test chưa có `minutes` hiện "chưa có phút" và không tính là 0.
- Muốn đổi bố cục hay thêm bảng: sửa `pmp_dashboard.py`, giữ hàm `render(report)` thuần túy, thêm test trong `tests/test_pmp_dashboard.py` (có test kiểm tra mọi bảng đúng cấu trúc và không có HTML chưa escape), cập nhật [DASHBOARD.md](DASHBOARD.md), rồi chạy `python pmp.py dashboard` và đọc lại file.

### Định nghĩa số liệu trong `report` (module 1–5)

Mỗi khối trong `report.json` có `status`: `ok` hoặc `insufficient_data` kèm `reason`. Khối thiếu dữ liệu thì giá trị là `null`, Claude phải nói "chưa đủ dữ liệu", không suy đoán.

- **RI (module 1):** khoảng 150 câu lượt đầu gần nhất trong `attempts`, **chia theo tỷ trọng domain** (People 50, Process 62, Business Environment 39 câu gần nhất của từng domain), để không bị lệch khi vừa làm liền một loạt câu của một domain. Độ chính xác từng domain nhân trọng số 0,33/0,41/0,26; mỗi domain cần ít nhất `min_n_per_task` (10) câu. Domain lấy từ task, hoặc từ cột `domain` khi nguồn đề không cho nhãn task. Nếu chưa đủ thì **tạm tính từ bài mock gần nhất** (`basis = latest_mock`, kèm ghi chú); chưa có mock thì `null`. `ri_delta_7d` so với RI của 7 ngày trước.
- **Đèn:** xanh ≥75, vàng ≥65, còn lại đỏ (`rules.ri_*`). Mock so với ngưỡng theo nguồn đề (`readiness_by_source`, nguồn lạ dùng `other`). Chưa kết luận G1/G2 ở đây; hai cổng đó là việc của `triggered_rules` (bước 4), `overview.gates` chỉ cho biết cổng đang mở hay còn mấy ngày.
- **SPI (module 2):** giờ hiệu quả tích lũy ÷ giờ kế hoạch tích lũy, **tính đến hết hôm qua** (buổi sáng hôm nay chưa học). Giờ hiệu quả = phút × tập trung ÷ 5, chỉ tính từ `study_start`. Giờ của bài mock chỉ vào SPI khi anh có `log --activity mock`; nếu chưa thì `mock_days_without_log` nhắc.
- **Task đã chạm:** task nằm trong `task_codes` của ít nhất một phiên `study_log`. Kế hoạch lấy mã task từ cột `focus` của `plan.csv` (hiểu cả `PR1-PR5`), ngày xuất hiện đầu tiên là ngày kế hoạch.
- **Buffer còn lại:** `buffer_days` trừ số buffer đã dùng (buffer day có học, hoặc đã được `plan --apply` đổi thành ngày học). Cảnh báo khi còn ≤2 và chưa tới D42.
- **Câu hỏi:** đếm câu lượt đầu so với mức kỳ vọng = mục tiêu thấp (1.200) × tỷ lệ giờ kế hoạch đã trôi qua.
- **Heatmap (module 3):** 30 câu lượt đầu gần nhất của từng task; dưới 10 câu là `insufficient_data`, dưới 65% là `red`. Top 5 ưu tiên xếp theo `expected_loss_pts = trọng số task × (100 − %) ÷ 100`, trọng số task = trọng số domain ÷ số task trong domain.
- **Lỗi (module 5):** "lỗi lặp 7 ngày" là tỷ lệ lỗi ghi trong 7 ngày gần nhất có `repeat = 1`; "tỷ lệ phân tích lỗi" là số câu sai lượt đầu đã có trong sổ lỗi, cần `attempts`.
- **Ôn tập ngắt quãng (module 6, khóa `review_queue`):** ba khối. `sets`: đề đến hạn, quá hạn (cảnh báo khi trễ quá `set_review_overdue_warn_days`), điểm qua các lượt, đề chưa bắt đầu, đề đã mastered. `question_outcomes`: mỗi câu làm từ 2 lượt trở lên được xếp `stable`, `learned`, `regressed` hoặc `persistent` (sai hai lượt gần nhất), kèm câu `persistent` chưa có thẻ. Mỗi câu `persistent` có `answers` (đáp án qua các lượt) và `same_wrong_answer`: `true` là chọn lại đúng đáp án sai cũ (bị một bẫy hấp dẫn kéo lại, cần đọc lại đề và lý do loại đáp án đó), `false` là đổi sang đáp án sai khác (chưa nắm hoặc đoán, cần học lại kiến thức), `null` là chưa biết đáp án ở lượt nào đó. `cards`: thẻ đến hạn (hạn <= hôm nay), quá hạn (hạn < hôm nay), true retention trong `retention_window_days`. Thêm `confident_wrong`: câu sai lượt đầu mà tự tin >= 4 cần làm lại D+2 và D+7, đối chiếu với `errors.csv`.
- **Thói quen (module 7, khóa `habits`):** tỷ lệ học chủ động (questions, anki, error_review, mock; read và video là thụ động) trong 7 ngày và theo tuần, cảnh báo từ tuần 3 khi dưới `active_study_min_pct`; chuỗi ngày học liên tiếp (tính từ hôm nay, hoặc hôm qua nếu hôm nay chưa học); giấc ngủ, mệt, tải công việc 7 ngày qua và số ngày mệt liên tiếp.
- **Calibration (module 8, khóa `calibration`):** trên 150 câu lượt đầu có điểm tự tin. "Tự tin" là điểm >= 4. Bias = tự tin trung bình (theo `confidence_map`) trừ tỷ lệ đúng, tính bằng điểm %. Brier = trung bình của (xác suất − kết quả)². Ngoài ra so % đúng giữa các nhóm `recall_pre` để thấy tự nêu đáp án trước có giúp không.
- **Quy tắc (khóa `triggered_rules` và `rule_checks`):** mỗi lần chạy `report` xét cả 11 quy tắc; `rule_checks` cho trạng thái từng quy tắc (`triggered`, `clear`, `insufficient_data`, `not_yet`, `expired`), `triggered_rules` chỉ gồm các quy tắc đang kích hoạt kèm giá trị và hành động đề xuất. R1 xét 30 câu gần nhất của từng domain; R2 dùng heatmap; R3 cần SPI dưới ngưỡng ba ngày liền; R4 so thẻ quá hạn với `card_daily_volume`; R5 xét dòng `well` của hôm nay hoặc hôm qua; R6 chỉ khi lỡ đúng hôm qua và chưa đủ ngưỡng R7; R8 chưa xét được (xem mục 13); R9 dùng câu lẻ, không đủ thì dùng mock gần nhất; G1 chỉ xét trong 16–18/12 (so Mock 1 và RI), G2 từ 06/01 đến hạn khóa lịch (hai mock gần nhất dưới ngưỡng nguồn hoặc domain dưới 65%). Quy tắc nào vừa được áp dụng trong 7 ngày qua thì có `already_applied_last7d = true`: không đề xuất lại mà chưa có lý do mới.

## 9. Quy trình hằng ngày

Mỗi ngày gồm một lần nhập liệu buổi tối và một lần "check PMP" buổi sáng.

1. **Tối (≤10 phút), anh nhập:** `log`, `error`, `well` (và `mock` nếu hôm đó có mock, `review` nếu hôm đó làm lại một đề).
2. **Sáng, anh nhắn "check PMP".** Claude chạy `python pmp.py report --json` và `python pmp.py plan --show 3`, đọc `out/report.json`, rồi trả lời theo mẫu dưới.
3. Anh đồng ý hoặc sửa đề xuất → Claude ghi điều chỉnh. Cho đến khi có `plan --apply`, Claude sửa `plan.csv` trực tiếp sau khi anh duyệt (sao lưu trước vào `data/backup/<ngày>/`) và thêm một dòng vào `adjustments.csv` đúng cột theo DATABASE.md mục 4.9, với `approved = 1`.
4. **Chủ nhật:** tổng kết tuần: xu hướng RI, Pareto lỗi, các điều chỉnh tuần trước có hiệu quả không (`result_after_7d`).

### Ví dụ nhập liệu buổi tối

Chạy trong thư mục dự án (Python 3.9 trở lên, không cần cài gì):

```powershell
python pmp.py log --minutes 60 --activity questions --focus 4 --tasks "PR1;PR2"
python pmp.py well --sleep 6.5 --fatigue 3 --work M
python pmp.py error --ref domain-people-Q6 --task BE3 --cause 2 --trap 3 --phrase "submit a change request" --why "Phải phân tích tác động trước khi nộp CR" --action "Đọc lại pmp_cr.md"
python pmp.py retest --list
python pmp.py mock --source study_hall --total 72 --people 75 --process 70 --be 72
```

Ôn tập ngắt quãng (đăng ký đề một lần, rồi ghi mỗi lượt làm lại):

```powershell
python pmp.py sets scan
python pmp.py review --set domain-people --correct 62
python pmp.py card add --task BE5 --front "Risk khác Issue ở điểm nào?" --back "Risk chưa xảy ra, Issue đã xảy ra"
python pmp.py card review --id c-1 --result 1
python pmp.py card list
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
| Trạng thái | Còn X ngày · RI · domain sàn · đèn Go/No-go · SPI |
| Điểm yếu | Top 3 task/approach cần xử lý, kèm số câu làm nền |
| Quy tắc kích hoạt | Mã quy tắc + giá trị kích hoạt + hành động đề xuất |
| Kế hoạch hôm nay | Phút cho từng hoạt động: Anki, câu hỏi theo task, review lỗi, đọc |
| Cần anh quyết | Điều chỉnh cần duyệt; gần G1/G2 thì nêu hạn chót cụ thể |

Nguyên tắc khi tư vấn:

- **Chỉ dùng số liệu từ `report.json`.** Dữ liệu chưa đủ (ví dụ task <10 câu) thì nói rõ là chưa đủ, không suy đoán.
- Không gọi bất kỳ ngưỡng nào là "điểm đỗ"; điểm mock giữa các nguồn không quy đổi cho nhau được.
- Gọn: một màn hình là đọc xong, không lặp lại cả bảng dữ liệu.

## 10. Lộ trình 57 ngày

Học theo domain trong 4 tuần đầu, rồi chuyển sang mock và ôn lỗi. Tổng cộng 6 giai đoạn, 4 mock, 2 cổng quyết định; mock cuối là **09/01**, cách ngày thi 9 ngày.

- G1 (hết 18/12) là lần cuối dời lịch miễn phí; G2 (06/01) dời lịch mất US$70.
- Ngân sách thời gian gợi ý: 1,5 giờ ngày thường, 3–4 giờ cuối tuần, dự phòng Giáng sinh, Tết Dương lịch và đợt chốt release cuối năm.
- Lịch chi tiết từng ngày nằm trong `data/plan.csv` (57 dòng, 21/11/2026 đến 16/01/2027). Sáu giai đoạn: P1 Process I (21–27/11) · P2 Process II (28/11–04/12) · P3 People và Business Environment (05–11/12) · P4 Mock 1 và vá lỗ hổng, có G1 (12–18/12) · P5 Luyện bền và ôn lỗi (19/12–02/01) · P6 Mock cuối và tinh chỉnh, có G2 (03–16/01).
- Bốn mock: **T7 12/12, CN 20/12, CN 03/01, T7 09/01**. Hai mốc 03/01 và 09/01 lấy từ lộ trình cũ; hai mốc 12/12 và 20/12 là xếp mới để Mock 1 nằm trước G1 và Mock 2 + 3 nằm trước G2. Chỉnh được trong `plan.csv` hoặc qua `plan --apply`.
- Năm ngày dự phòng (`planned_min = 0`): 04/12, 11/12, 25/12 (Giáng sinh), 31/12 (chốt release), 01/01 (Tết Dương lịch, đúng D42).
- Ngân sách: ngày thường 90 phút, cuối tuần 210 phút, ngày mock 240 phút, giảm dần 3 ngày cuối; tổng 6.375 phút (khoảng 106 giờ). Lịch làm lại đề SR (`review_schedule`) xếp riêng, không nằm trong `plan.csv`.

## 11. Cần chốt

Bốn câu hỏi quyết định cách viết script. Nếu anh chưa trả lời, dùng mặc định dưới đây nhưng nói rõ là đang dùng mặc định:

| Câu hỏi | Mặc định |
| --- | --- |
| Ngôn ngữ | Python 3 thư viện chuẩn |
| Nơi để dữ liệu | Ngay trong `E:\Project\pmp-test` |
| Nguồn đề chính | Chưa rõ: hỏi anh (Study Hall / TIA / PrepCast / khác, và có xuất được kết quả từng câu không). Ngưỡng sẵn sàng phụ thuộc nguồn |
| Flashcard | Hàng đợi Leitner trong `cards.csv`; đổi sang Anki nếu anh đang dùng |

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
- Module 4 chưa tính được quy tắc R8 ("phần 3 thấp hơn phần 1 từ 8 điểm %") vì `mocks.csv` chỉ có giây/câu theo từng phần, không có % đúng theo phần. `report` ghi rõ `section_accuracy = insufficient_data`; muốn tính được cần thêm cột `pct_s1`, `pct_s2`, `pct_s3` vào `mocks.csv` (nếu nền tảng cho số liệu theo phần) hoặc thêm thứ tự câu vào `attempts`. Chưa quyết.
- **Bộ LMS không có nhãn task, độ tự tin, thời gian, approach.** `import --lms` chỉ điền được domain (theo bộ đề), dạng câu (theo `Select` của câu), đáp án đã chọn và đúng/sai. Vì vậy với dữ liệu chỉ từ LMS: RI, R1, domain đều dùng được; heatmap theo task, calibration, R2 và R9 cần thêm dữ liệu (gắn task qua `tag_map.csv`, hoặc nguồn đề khác có nhãn).
- **Chưa có bảng ánh xạ ECO 2021 sang 2026.** PMI không công bố; cột `legacy_code` của `eco_tasks.csv` đang trống. File xuất từ nền tảng dùng nhãn ECO 2021 chỉ nhập được sau khi anh điền cột đó (nhiều nhãn cách nhau bằng `;`) và chạy `import --eco 2021`. Nhãn ECO 2026 (`PE3`, `People Task 3`...) nhập được ngay.
- Định dạng file xuất của nền tảng luyện đề anh dùng (Study Hall, TIA, PrepCast...) chưa được thử với file thật; `import` dựa trên tên cột phổ biến. Nếu cột đặt tên khác, dùng `--map`, và gửi một file mẫu để tôi bổ sung nhận dạng.
- `plan --apply` chưa làm, nên `adjustments.csv` chưa có lệnh ghi riêng. `report` đã đọc bảng này để đánh dấu quy tắc vừa được áp dụng trong 7 ngày qua (`already_applied_last7d`).

## 14. Điều không làm

- **Bỏ qua `draft.md`** (file nháp cá nhân của anh ở thư mục gốc). Khi quét hoặc tìm kiếm dự án (Glob, Grep, Explore, liệt kê file), không đọc, không trích dẫn, không tính nội dung của nó vào phân tích, và không sửa hay xóa nó. Ngoại lệ duy nhất: anh nhắc đích danh `draft.md` trong yêu cầu.
- Không bịa số liệu, không đưa dữ liệu mẫu vào `data/`.
- Không sửa `plan.csv`, `adjustments.csv`, hay file trong `knowledge/` và `question-bank/` khi chưa được yêu cầu hoặc chưa được duyệt.
- Không tự kích hoạt quy tắc R1–R9/G1–G2: script báo, Claude đề xuất, anh quyết.
- Không hứa hẹn kết quả thi ("chắc chắn đỗ"). Chỉ nói về mức sẵn sàng theo ngưỡng kinh nghiệm.
- Không cài thêm thư viện, dịch vụ cloud hay đẩy dữ liệu học ra ngoài máy anh nếu chưa hỏi.
- Ngày tháng dùng `dd/mm/yyyy` khi nói chuyện, `YYYY-MM-DD` trong CSV.

## 15. Nguồn

[ECO PMP 2026](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/new-pmp-examination-content-outline-2026.pdf) · [PMI Certification Handbook](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/generic-certification-handbook.pdf?rev=50817fae4cd644b2b29df06898e27a33) · [PMI: PMP Exam Preparation](https://www.pmi.org/certifications/project-management-pmp/pmp-exam-preparation) · [PM PrepCast: sample test](https://www.project-management-prepcast.com/pmp-practice-exam-questions-sample-test) · [PMTI: exam simulator guide](https://www.4pmti.com/learn/pmp-exam-simulator-guide/) · [Roediger & Karpicke 2006](https://journals.sagepub.com/doi/10.1111/j.1467-9280.2006.01693.x)
