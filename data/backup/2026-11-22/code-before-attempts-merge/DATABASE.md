# DATABASE.md — Thiết kế lưu trữ dữ liệu cho dashboard ôn thi PMP

Tài liệu này mô tả **dữ liệu nào được lưu, lưu ở đâu, dạng gì, và vì sao phải lưu**. Mỗi trường dữ liệu đều có cột "Lý do lưu"; nếu không giải thích được lý do thì trường đó không nên có.

Liên quan: [CLAUDE.md](CLAUDE.md) là thiết kế chính (các module, quy tắc R1–R2/G1–G2, lệnh CLI, quy trình hằng ngày). **CLAUDE.md quyết định logic và hành vi, DATABASE.md quyết định tên bảng và tên trường.** Các bảng và cột đã hoãn lại nằm ở [BACKLOG.md](BACKLOG.md).

> **Trạng thái:** các quyết định thiết kế được liệt kê ở mục 9. Quy tắc lưu một bài test (mục 2) và bảng `questions.csv` (mục 4.16) là thiết kế mới ngày 21/11/2026, **chưa cài** trong code và chưa chuyển dữ liệu hiện có; xem quyết định #33–#37.
>
> **Thu hẹp ngày 22/11/2026** (quyết định #38–#44): bỏ `mocks.csv` (mock là một bài test trong `sets.csv`); bỏ 4 cột `time_sec`, `confidence`, `changed_answer`, `recall_pre` khỏi `attempts.csv`; chuyển `study_log`, `wellbeing`, `cards`, `card_reviews`, `adjustments` sang [BACKLOG.md](BACKLOG.md) (làm sau). Những chỗ dưới đây ghi "đã chuyển sang BACKLOG.md" là các bảng đó.

---

## 1. Nguyên tắc thiết kế

Dữ liệu phục vụ ba câu hỏi duy nhất của anh: **mình đang ở đâu so với kế hoạch, mình yếu ở đâu, và mình đang yếu vì lý do gì**. Từ đó ra bốn nguyên tắc:

| Nguyên tắc | Ý nghĩa | Vì sao |
| --- | --- | --- |
| Lưu dữ liệu thô, tính số khi cần | CSV chỉ chứa thứ anh hoặc nền tảng luyện đề tạo ra (một câu, một lượt làm đề, một dòng sổ lỗi). Phần trăm, điểm trung bình, đèn xanh/đỏ do script tính lại mỗi lần chạy `report` | Con số tính sẵn sẽ lỗi thời ngay khi có dữ liệu mới, và đổi ngưỡng thì phải sửa lại toàn bộ |
| Mỗi dữ liệu phải nuôi ít nhất một module hoặc một quy tắc | Xem bảng ở mục 7 | Nhập liệu tốn công mỗi tối; trường nào không dùng đến thì chỉ làm anh nản |
| Nhập nhanh, tối đa 10 phút mỗi tối | Dữ liệu nặng nhất (từng câu) ưu tiên `import` từ nền tảng; phần phải gõ tay (sổ lỗi) giữ ngắn | Bỏ nhập liệu là cách dashboard chết nhanh nhất |
| Con người đọc và sửa được | Dùng file văn bản, tên cột tiếng Anh dễ đọc | Anh sửa được dòng nhập sai bằng Excel hoặc Notepad, Claude đọc trực tiếp được |

## 2. Bố cục lưu trữ

```
pmp-test/
  config.json            # cấu hình: ngày thi, trọng số, ngưỡng
  data/
    eco_tasks.csv        # danh mục tham chiếu (nhập 1 lần)
    plan.csv             # kế hoạch theo ngày
    attempts.csv         # từng câu đã làm  ← bảng lớn nhất, trung tâm
    errors.csv           # sổ lỗi
    tag_map.csv          # anh điền: tag kiến thức của câu LMS -> task ECO (tuỳ chọn)
    sets.csv             # danh mục bài test (mỗi thư mục trong question-bank/ một dòng)
    questions.csv        # từng câu của các bài test: đáp án đúng, số đáp án phải chọn, tag
    review_sessions.csv  # mỗi lượt làm một bài test (lượt 1 và các lượt làm lại)
    review_schedule.csv  # lịch làm lại bài test theo Spaced Repetition
    todo.csv             # việc trong to-do ROADMAP anh đã tích (do lệnh `dashboard` ghi, mục 4.17)
    backup/              # bản chép trước khi sửa hàng loạt
  question-bank/         # mỗi thư mục con là MỘT BÀI TEST; tên thư mục = tên bài test = sets.set_id
    <tên-bài-test>/      # ví dụ domain-people; chỉ chứa nội dung đọc được (quy tắc ở "Quy tắc lưu một bài test")
      question.md        # nội dung đề: số câu, đoạn văn, các lựa chọn
      wrong-answer-v1.md # lượt 1: chỉ các câu trả lời sai và lời giải thích
      wrong-answer-v2.md # lượt 2, ...: mỗi lượt làm lại thêm một file, chỉ gồm các câu sai của lượt đó
      tag-stats.md       # (tùy chọn) bảng thống kê tag anh tự lập, không phải dữ liệu nhập
      images/            # (tùy chọn) ảnh dùng trong đề, do `import-lms` chép từ trang LMS; question.md tham chiếu `images/<tên>`
    pmp_experiement.md   # bảng keyword và 5 loại bẫy: ghi chú của anh, không phải một bài test
  out/                   # dữ liệu SINH RA, xóa đi chạy lại được
    report.json
    dashboard.md
    suggestion.md        # gợi ý hôm nay: do tác vụ định kỳ Daily PMP (Claude) viết, dashboard đọc vào section "Gợi ý hôm nay"
```

Có **bốn loại** dữ liệu, xử lý khác nhau:

| Loại | File | Ai ghi | Cách ghi |
| --- | --- | --- | --- |
| Tham chiếu / cấu hình | `config.json`, `eco_tasks.csv` | Nhập một lần | Hiếm khi sửa; sửa `config.json` là cách duy nhất để đổi ngưỡng |
| Sự kiện (thêm dòng, không sửa) | `attempts`, `review_sessions` | `import` / `import-lms` / `review` | **Chỉ thêm dòng cuối.** Sửa chỉ để chữa lỗi nhập |
| Trạng thái (dòng được cập nhật) | `plan.csv`, `errors.csv`, `questions.csv`, `sets.csv`, `review_schedule.csv` | Anh và Claude; `sets`, `review_schedule` do lệnh `review` cập nhật; `todo` do lệnh `dashboard` ghi từ dấu tích anh gõ trong `out/dashboard.md` | Sửa tại chỗ; `plan` chỉ sửa qua `plan --apply` (chưa làm) hoặc sau khi anh duyệt |
| Sinh ra | `out/*` | Script (`suggestion.md`: tác vụ Daily PMP) | Ghi đè mỗi lần chạy, không sửa tay. Ngoại lệ duy nhất: ô tích `[ ]` / `[x]` ở to-do của `dashboard.md`, được lệnh `dashboard` đọc lại (mục 4.17) |

`question-bank/` không nằm trong bốn loại trên: đó là nội dung văn bản (đề và lời giải), còn mọi metadata của bài test nằm ở CSV theo quy tắc dưới đây. Lượt làm là sự kiện nên chỉ thêm, không sửa: mỗi lượt làm lại thêm một dòng `review_sessions`, một nhóm dòng `attempts` và một file `wrong-answer-v{x}.md` (chỉ các câu sai của lượt đó).

### Quy tắc lưu một bài test

**Định nghĩa.** Mỗi thư mục con trực tiếp của `question-bank/` là một bài test. **Tên thư mục chính là tên bài test**, và cũng là khóa của bài test ở mọi nơi: `sets.set_id`, `questions.set_id`, `review_sessions.set_id`, `review_schedule.set_id` và phần đầu của `question_ref` (`domain-people-Q6` → bài test `domain-people`). Không có tên thứ hai hay mã riêng cho bài test.

- Tên thư mục dùng chữ thường không dấu, số và dấu gạch ngang, không có dấu cách (ví dụ `domain-people`).
- Đã có dữ liệu thì không đổi tên thư mục: đổi tên là đổi khóa, phải sửa đồng loạt các cột nêu trên (sao lưu trước).
- Thư mục nào có `question.md` thì `sets scan` coi là một bài test. File lẻ ở `question-bank/` (như `pmp_experiement.md`) không phải bài test.

**Nguyên tắc.** Markdown chỉ chứa **nội dung cần thiết để đọc**; mọi metadata (thứ để máy lọc, đếm, đối chiếu) nằm ở CSV. Mỗi thông tin chỉ có đúng một nơi, nên không phải giữ hai bản cho khớp nhau.

**Lưu trong Markdown** (người đọc và sửa tay; script chỉ dùng tiêu đề `## Question N` làm khóa nối):

| File | Lưu | Không lưu (nằm ở CSV) |
| --- | --- | --- |
| `question.md` | Với mỗi câu: tiêu đề `## Question N`, đoạn văn của đề, các lựa chọn `- A.` đến `- F.` | Tên bài test, tag, số đáp án phải chọn, đáp án đúng |
| `wrong-answer-v{x}.md` (x = số lượt: `wrong-answer-v1.md`, `wrong-answer-v2.md`, ...) | **Chỉ các câu anh trả lời sai ở lượt đó**: tiêu đề `## Question N` rồi lời giải thích tự do (câu hỏi thực chất là gì, loại bẫy, vì sao đáp án đúng đúng ở đúng thời điểm). Câu làm đúng không có mặt trong file | Đáp án đúng, đáp án anh chọn, ngày làm, số phút, điểm |
| `tag-stats.md` (tùy chọn) | Bảng thống kê tag anh tự lập để tham khảo | Script không đọc |

**Lưu trong CSV** (script đọc, tính và kiểm tra):

| Thông tin | File CSV | Trường |
| --- | --- | --- |
| Bài test: tên, tên hiển thị, nguồn, số câu, số phút, trạng thái | `sets.csv` | `set_id` (= tên thư mục), `title`, `source`, `n_questions`, `minutes`, `status` |
| Từng câu: số thứ tự, số đáp án phải chọn, đáp án đúng, tag, domain, task | `questions.csv` | `question_ref`, `q_no`, `select_n`, `correct_answer`, `tags`, `domain`, `task_code` |
| Từng lượt làm: lượt thứ mấy, ngày, phạm vi, số câu đúng | `review_sessions.csv` | `round` (= `x` của `wrong-answer-v{x}.md`), `date`, `scope`, `n_correct` |
| Lịch làm lại bài test | `review_schedule.csv` | `due_date`, `interval_days`, `status` |
| Từng câu ở mỗi lượt: đáp án anh chọn, đúng/sai | `attempts.csv` | `answer`, `correct` |

Hai khóa nối giữa Markdown và CSV: **`## Question N`** trong `question.md` và `wrong-answer-v{x}.md` ↔ `questions.q_no` (và `question_ref = <set_id>-Q<N>`); **`x` trong tên `wrong-answer-v{x}.md`** ↔ `review_sessions.round`. Định dạng chi tiết của hai file Markdown ở mục 4.15; các trường của `questions.csv` ở mục 4.16.

---

## 3. `config.json` — cấu hình

**Vì sao tách riêng:** để mọi con số "có thể tranh cãi" nằm một chỗ, đổi được mà không sửa code. PMI không công bố điểm đỗ, nên toàn bộ ngưỡng là ước lượng của riêng anh và sẽ cần chỉnh sau 2 bài mock đầu.

| Nhóm | Trường | Giá trị mặc định | Lý do lưu |
| --- | --- | --- | --- |
| Lịch | `exam_date` | `2027-01-18` | Mọi mốc (số ngày còn lại, G1/G2, hạn khóa lịch) tính từ đây; đổi ngày thi thì mọi thứ tự lùi theo |
| Lịch | `study_start`, `study_end`, `rest_day` | `2026-11-21`, `2027-01-16`, `2027-01-17` | Xác định 57 ngày ôn: số ngày thứ N, các giai đoạn của ROADMAP, số câu làm trước ngày bắt đầu |
| Lịch | `reschedule_free_until`, `reschedule_fee_usd`, `lock_deadline` | `2026-12-18`, `70`, `2027-01-16` | Các hạn chót mà quy tắc G1/G2 phải nhắc; lưu để Claude nêu đúng hạn và chi phí |
| Lịch | `checkpoints` | G1 `16–18/12`, G2 `06/01` | Cổng quyết định Go/No-go |
| Đề thi | `domain_weights` | `people 0.33, process 0.41, be 0.26` | Trọng số của Readiness Index; lấy từ ECO nên không hard-code trong code |
| Đề thi | `exam_questions`, `exam_minutes`, `target_sec_per_q` | `180`, `240`, `75` | `target_sec_per_q` ước tính số phút một bài test khi `sets.minutes` để trống; số phút thi cần kiểm tra lại trên trang PMI (tài liệu cũ ghi 230) |
| Cửa sổ tính | `ri_window`, `heatmap_window`, `min_n_per_task` | `150`, `30`, `10` | Chỉ nhìn các câu gần nhất để phản ánh trình độ hiện tại; dưới 10 câu thì báo "chưa đủ dữ liệu" thay vì kết luận sai |
| Cảnh báo | `repeat_error_max_pct` | `20` | Lỗi lặp trong 7 ngày vượt mức này thì cảnh báo ở sổ lỗi; để ở config cho anh tự siết hoặc nới |
| Mục tiêu | `question_target` | `1200` (`min` = `max` = 1200) | Đích của ô "Câu lượt đầu" và mức câu hỏi kỳ vọng theo tỷ lệ giờ kế hoạch |
| Ngưỡng quy tắc | `rules` (đối tượng lồng) | RI xanh ≥75, vàng ≥65; domain cảnh báo 70; task đỏ 65; mindset 50%; tham số riêng R1, R2, G1 (`ri_pct` = 60), G2 (`domain_pct` = 65) | Gom mọi ngưỡng trong bảng quy tắc ở CLAUDE.md vào một chỗ, không hard-code trong script. Ngưỡng đã có tên riêng ở trên (`repeat_error_max_pct`) không lặp lại trong `rules` |
| Phiên bản | `schema_version` | `1` | Để script biết cấu trúc file và báo lỗi rõ khi sau này đổi schema |
| Làm lại đề (SR) | `set_review_gaps_days` | `[3, 7, 14]` | Khoảng cách giữa các lượt làm lại một đề. Cộng dồn thành D+3, D+10, D+24 tính từ lượt đầu. Lệch nhịp với `errors.retest_*` (D+2, D+7) nên hai tầng không dồn vào cùng một ngày |
| Làm lại đề (SR) | `set_review_advance_pct`, `set_review_reset_pct` | `85`, `60` | Điểm lượt vừa làm ≥85% thì giãn khoảng cách; <60% thì quay về khoảng cách đầu; ở giữa thì lặp lại khoảng cách cũ |
| Làm lại đề (SR) | `review_cutoff_date` | `2027-01-14` | Không xếp lượt làm lại sau ngày này; 2 ngày cuối trước hạn khóa lịch chỉ ôn nhẹ (thẻ, sổ lỗi) để không kiệt sức |
| Làm lại đề (SR) | `set_review_max_per_day`, `set_review_max_shift_days` | `1`, `2` | Một đề 80 câu ≈ 100 phút (80 × 75 giây) nên không xếp hai đề một ngày; được dời lịch tối đa 2 ngày để rơi vào ngày đủ thời gian |
| Làm lại đề (SR) | `set_review_overdue_warn_days` | `3` | Đề quá hạn quá số ngày này thì mục ôn tập ngắt quãng cảnh báo |
| To-do ROADMAP | `todo_window_days` | `7` | To-do liệt kê việc của hôm nay và các ngày kế tiếp đến đủ số ngày này (mặc định 7: hôm nay đến hết ngày thứ 7), cộng mọi việc quá hạn |

Các trường đã gỡ khỏi `config.json` ngày 22/11/2026 (`readiness_by_source`, `spi_warn`, `confidence_map`, `buffer_days`, nhóm Thẻ, các tham số R3/R5/R7/R8/R9...) và giá trị cũ của chúng nằm ở [BACKLOG.md](BACKLOG.md) mục B9.

## 4. Các bảng dữ liệu

Quy ước chung: ngày `YYYY-MM-DD`; đúng/sai `1`/`0`; nhiều giá trị trong một ô phân cách bằng `;`; **ô trống = chưa biết** (khác với `0`).

### 4.1 `eco_tasks.csv` — danh mục 26 task của ECO

**Vì sao có:** mọi thống kê "yếu ở đâu" đều tính theo task (heatmap, quy tắc R2). Cần một danh mục chuẩn để mã task trong các bảng khác được kiểm tra, không ai gõ sai hoặc tự đặt tên.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `task_code` | `PE1`–`PE8` (People), `PR1`–`PR10` (Process), `BE1`–`BE8` (Business Environment) | Khóa nối với `questions`, `errors` và các giai đoạn của `plan`. ECO tháng 7/2026 chỉ in "Task N" trong từng domain, nên mã là tiền tố domain + số thứ tự task của ECO; số thứ tự bám đúng ECO để đối chiếu tài liệu chính thức không bị lệch |
| `domain` | `people` / `process` / `be` | Cần để tính Readiness Index theo trọng số 33/41/26 và domain sàn |
| `title` | tên task nguyên văn tiếng Anh theo ECO | Để báo cáo hiển thị tên đọc được thay vì chỉ mã |
| `legacy_code` | nhãn ECO 2021 tương ứng, nhiều nhãn cách nhau bằng `;` (ví dụ `1.3;People Task 3`), nếu có | ECO 2026 đã chuyển risk và change control sang Business Environment; đề gắn nhãn 2021 cần ánh xạ qua cột này khi `import`. **Hiện để trống:** ECO 2026 không kèm bảng ánh xạ, nên sẽ điền khi anh có đề từ nền tảng cần nhập |

### 4.2 `plan.csv` — kế hoạch theo ngày

**Vì sao có:** để so "kế hoạch với thực tế" cần biết kế hoạch gốc từng ngày. Có kế hoạch thì mới dựng được mục ROADMAP (giai đoạn, mốc, việc hôm nay) và tính mức câu hỏi kỳ vọng theo tỷ lệ giờ kế hoạch đã trôi qua.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `date` | ngày | Khóa chính, mỗi ngày một dòng (57 dòng) |
| `day_no` | 1–57 | Hiển thị "ngày thứ N/57" và ranh giới giai đoạn |
| `phase` | tên giai đoạn (6 giai đoạn) | Để biết đang học domain, đang mock, hay đang ôn lỗi |
| `planned_min` | phút dự kiến | Tỷ lệ giờ kế hoạch đã trôi qua cho ra mức câu hỏi kỳ vọng; ngân sách của ngày khi xếp lịch làm lại đề (ngày ít phút hơn thời lượng đề thì dời) |
| `focus` | trọng tâm của ngày (domain hoặc task) | Để Claude nói được "hôm nay học gì" và để R1/R2 biết cần đổi trọng tâm nào |
| `is_buffer` | 0/1 | Ngày dự phòng; ROADMAP liệt kê các ngày này trong mục "Mốc sắp tới" |
| `checkpoint` | `G1`, `G2`, `mock`, hoặc trống | Đánh dấu cổng quyết định và ngày mock |

**Đặc điểm:** là bảng duy nhất mà Claude được phép sửa, và chỉ sau khi anh duyệt (qua `plan --apply` khi có lệnh này). Mỗi lần sửa phải sao lưu `plan.csv` vào `data/backup/<ngày>/` và nói rõ đã đổi gì trong tin nhắn; bảng `adjustments.csv` (ghi lý do và kết quả sau 7 ngày) đã chuyển sang [BACKLOG.md](BACKLOG.md) mục B4.

**Phạm vi `focus`:** ROADMAP đọc mã task trong `focus` (hiểu cả khoảng `PR1-PR5`) để biết giai đoạn nào học task nào; giai đoạn P4–P6 không ghi mã task nên hiện `–`.

### 4.3 `study_log.csv` — đã chuyển sang BACKLOG.md

Nhật ký học (phút, hoạt động, mức tập trung, task) nuôi SPI, burndown task, buffer và thói quen. Hoãn lại: xem [BACKLOG.md](BACKLOG.md) mục B1 và B7. Số mục 4.3 được giữ để các tham chiếu cũ không lệch.

### 4.4 `attempts.csv` — từng câu đã làm (bảng trung tâm)

**Vì sao có:** đây là nguồn của gần như mọi chỉ số: Readiness Index, heatmap, độ chính xác theo domain, cơ cấu lỗi. Lưu **từng câu** thay vì tổng theo domain, vì chỉ có dữ liệu từng câu mới trả lời được "yếu ở task nào, dạng câu nào". Nếu nền tảng luyện đề không cho xuất từng câu, ghi tổng của cả lượt (n_questions, n_correct) ở `review_sessions.csv` và chấp nhận heatmap kém chính xác. Bốn cột `time_sec`, `confidence`, `changed_answer`, `recall_pre` đã bỏ ngày 22/11/2026 (xem [BACKLOG.md](BACKLOG.md) mục B6). Thứ tự cột trong file đúng như thứ tự các dòng của bảng dưới (do lệnh `import` ghi; `report` và `dashboard` chỉ đọc). **Domain, task, tag của câu không nằm ở đây** mà ở `questions.csv`, nối bằng `question_ref` (`pmp.py` kiểm tra tiêu đề cột theo thứ tự này, lệch là từ chối đọc).

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `date` | ngày | Chọn "150 câu gần nhất" và "30 câu gần nhất theo task"; xem xu hướng theo tuần |
| `session_id` | mã lượt làm đề, nếu câu thuộc một đề trong `sets.csv` | Nối câu với `review_sessions.csv`, để biết câu này nằm trong lượt nào của đề nào |
| `round` | 1 = lần đầu, 2, 3, ... = các lượt làm lại | Cho phép so cùng một câu qua các lượt (đúng→sai là quên, sai→đúng là đã học). Mỗi lượt của một câu là một dòng riêng với `answer` riêng, nên giữ được **lịch sử đáp án của câu** qua các lượt (ví dụ ở mục 4.15). Với câu không thuộc bài test nào trong `sets.csv`, `round` luôn là 1 |
| `question_ref` | mã câu, dạng `<set_id>-Q<N>`, ví dụ `domain-people-Q6` | Khóa để nối với `questions.csv`, `errors.csv` và với file đề, file lời giải trong `question-bank/`. Chỉ lưu **mã**, không lưu nội dung đề (nội dung đã có trong `question-bank/`) |
| `first_attempt` | 1/0 (bằng 1 khi và chỉ khi `round` = 1) | **Chỉ lượt đầu mới phản ánh trình độ thật.** Làm lại câu đã xem đáp án chỉ đo trí nhớ, không đưa vào Readiness Index. Giữ cột này dù suy ra được từ `round`, vì mọi công thức RI và heatmap lọc theo nó |
| `item_type` | `mcq` / `multi` / `matching` / `hotspot` / `pulldown` / ... | Một số người yếu riêng ở dạng chọn nhiều đáp án hay ghép cặp, không liên quan kiến thức. Với câu thuộc một bài test: `multi` khi `questions.select_n` lớn hơn 1 |
| `answer` | các chữ cái A–F anh đã chọn, sắp tăng dần, cách nhau `;` (ví dụ `B` hoặc `B;D`); trống = chưa biết | **Lưu anh chọn gì ở từng lượt**, không chỉ đúng hay sai; đây là nơi **duy nhất** giữ đáp án anh chọn (file Markdown không giữ). Dùng để (1) kiểm tra lại `correct` khi nghi nhập sai, (2) phân biệt câu sai dai dẳng do bị một đáp án sai hấp dẫn kéo lại (chọn đúng đáp án sai cũ) với câu sai do chưa nắm hoặc đoán (đổi đáp án sai): mục ôn tập ngắt quãng xuất cả hai (`same_wrong_answer`). Dòng từ file CSV của nền tảng không xuất đáp án thì để trống |
| `correct` | 1/0 | Dữ liệu cốt lõi. Với câu nhiều đáp án tính đúng khi đúng trọn vẹn (bản đơn giản; PMI có thể chấm từng phần) |

### 4.5 `mocks.csv` — đã bỏ (22/11/2026)

Một bài mock là **một bài test**: `sets.csv` đã có nguồn (`source`), số câu (`n_questions`) và số phút (`minutes`); điểm mỗi lượt ở `review_sessions.csv`; từng câu ở `attempts.csv`, nên câu của bài mock vào RI và heatmap như mọi câu lượt đầu. Cổng G1/G2 tính từ RI thay vì điểm riêng từng bài mock (CLAUDE.md mục 6). Những gì bảng cũ có mà không còn: % theo approach, giây/câu theo 3 phần, câu đánh dấu, năng lượng trước khi làm, ngưỡng theo nguồn đề (xem [BACKLOG.md](BACKLOG.md) mục B11). Số mục 4.5 được giữ để các tham chiếu cũ không lệch.

### 4.6 `errors.csv` — sổ lỗi

**Vì sao có:** phần quan trọng nhất của dashboard này. Hồ sơ cho thấy anh sai chủ yếu do **đọc sai ý câu hỏi**, không do thiếu kiến thức; vì vậy sổ lỗi ghi **nguyên nhân**, không chỉ chủ đề. Nếu phần lớn lỗi là nguyên nhân ②③④ thì đọc thêm sách sẽ không giúp, cần luyện đọc đề.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `attempt_ref` | `question_ref` của câu sai | Nối về `attempts.csv` và `question-bank/` |
| `date` | ngày ghi lỗi | Tính "lỗi lặp trong 7 ngày" và xu hướng theo tuần mà không phải truy ngược `attempts` |
| `task_code` | mã task | Chép lại để sổ lỗi đọc được độc lập, và vì lỗi từ mock không phải lúc nào cũng có dòng trong `attempts` |
| `root_cause` | 1–6 | ① hổng kiến thức · ② đọc sai/bỏ sót từ khóa · ③ sai mindset PMI · ④ bẫy đáp án gần đúng · ⑤ áp lực thời gian/mệt · ⑥ công thức/tính toán. Cột này cho biểu đồ Pareto và quy tắc "②+③+④ >50% = vấn đề mindset" |
| `trap_type` | 1–5 hoặc trống | Chỉ điền khi `root_cause` là ②③④. 5 loại bẫy: từ khóa · chi tiết gây nhiễu · nhảy cóc · sai cấp · nhìn lại quá khứ (xem `question-bank/pmp_experiement.md`). Cho biết anh hay dính loại bẫy nào để luyện đúng chỗ |
| `key_phrase` | cụm từ then chốt trong đề | Bắt buộc ghi lại từ khóa anh đã bỏ sót; ghi ra là luyện đọc |
| `why_best` | vì sao đáp án đúng nhất ở đúng thời điểm | Buộc phải giải thích bằng lời, tránh chỉ chép đáp án; chính là dòng "Câu hỏi thực chất là gì?" |
| `action` | việc cụ thể sẽ làm | Từ lỗi chuyển thành hành động (đọc lại file nào, làm thêm bao nhiêu câu) |
| `repeat` | 1/0 | Lỗi này đã gặp trong 7 ngày qua chưa; cảnh báo khi >20%. Lệnh `error` tự xác định: bằng 1 nếu trong 7 ngày trước (kể cả hôm nay) đã có cùng `attempt_ref`, hoặc cùng `task_code` + `root_cause` + `trap_type`. Anh có thể đặt tay bằng `--repeat` |
| `retest_d2`, `retest_d7` | trống = chưa làm lại; `1` đúng; `0` sai; ghi bằng lệnh `retest` | Làm lại câu sau 2 và 7 ngày để biết đã sửa thật hay chỉ tưởng đã hiểu; `report` và ROADMAP đếm số câu đến hạn làm lại |

### 4.7 `cards.csv` — đã chuyển sang BACKLOG.md

Thẻ Active Recall (hộp Leitner) hoãn lại cùng `card_reviews.csv` (mục 4.14): xem [BACKLOG.md](BACKLOG.md) mục B3. Số mục 4.7 được giữ để các tham chiếu cũ không lệch.

### 4.8 `wellbeing.csv` — đã chuyển sang BACKLOG.md

Ngủ, mệt, tải công việc hoãn lại: xem [BACKLOG.md](BACKLOG.md) mục B2. Số mục 4.8 được giữ để các tham chiếu cũ không lệch.

### 4.9 `adjustments.csv` — đã chuyển sang BACKLOG.md

Lịch sử điều chỉnh lộ trình hoãn lại: xem [BACKLOG.md](BACKLOG.md) mục B4. Số mục 4.9 được giữ để các tham chiếu cũ không lệch.

### 4.10 Spaced Repetition và Active Recall: tổng quan

Anh ôn theo hai nguyên tắc: **Active Recall** (tự lấy thông tin ra khỏi trí nhớ trước khi xem đáp án) và **Spaced Repetition** (lặp lại theo khoảng cách tăng dần, đúng lúc sắp quên). Trọng tâm là **làm lại nguyên một đề ôn tập theo lịch**. Dữ liệu chia làm ba tầng, mỗi tầng một đơn vị ôn; **tầng 3 (thẻ) đã hoãn sang [BACKLOG.md](BACKLOG.md) mục B3**, hiện chạy hai tầng đầu:

| Tầng | Đơn vị ôn | Bảng | Nhịp | Vì sao cần tầng này |
| --- | --- | --- | --- | --- |
| 1. Cả đề | Một đề (ví dụ 80 câu LMS) | `sets`, `review_sessions`, `review_schedule`, `attempts` | `set_review_gaps_days` = 3, 7, 14 ngày | Đo mức nhớ và hiểu ở quy mô gần bài thi thật (nhiều câu liên tiếp, có bấm giờ) |
| 2. Một câu sai | Một câu trong sổ lỗi | `errors.retest_d2`, `retest_d7` | D+2, D+7 | Vòng sửa lỗi đọc đề ngắn, không phải chờ đến lượt làm lại cả đề |
| 3. Khái niệm (hoãn) | Một thẻ định nghĩa, công thức, cặp dễ nhầm | `cards`, `card_reviews` (BACKLOG.md) | Hộp Leitner 1–5 | Ghi nhớ kiến thức nền mà đề không hỏi đủ thường xuyên |

**Active Recall:** các dữ liệu đo nó (`recall_pre`, `confidence` ở `attempts`, `result` ở `card_reviews`) đã hoãn; xem [BACKLOG.md](BACKLOG.md) mục B3 và B6. Hiện Active Recall chỉ là thói quen làm bài (che lựa chọn, tự nêu đáp án trước), chưa được ghi lại.

**Cách lập lịch làm lại một đề** (script thực hiện sau mỗi lượt, anh không phải tính tay):

1. **Lượt 1** (làm lần đầu cả đề): ghi `review_sessions` với `round` = 1, rồi tạo lịch lượt 2 vào ngày `date + gaps[0]`. Điểm lượt 1 không đổi khoảng cách (chưa có gì để so); điểm thấp hơn `set_review_reset_pct` chỉ được gắn cờ trong `note`.
2. **Lượt r ≥ 2**: gọi `g` là `interval_days` của dòng lịch vừa hoàn thành, `p` là n_correct ÷ n_questions của lượt đó.
   - `p ≥ set_review_advance_pct`: khoảng cách tiếp theo là phần tử kế sau `g` trong `set_review_gaps_days`. Nếu `g` đã là phần tử cuối thì đề chuyển `sets.status = mastered` và không tạo lịch nữa.
   - `set_review_reset_pct ≤ p < set_review_advance_pct`: lặp lại khoảng cách `g`.
   - `p < set_review_reset_pct`: quay về `gaps[0]` (coi như chưa thuộc).
3. Ngày hạn = **ngày làm thực tế** + khoảng cách tiếp theo (tính từ ngày làm thật, không phải ngày hạn cũ; làm trễ thì lần sau cũng lùi theo). Sau đó áp ba giới hạn theo thứ tự: không quá `review_cutoff_date`; không quá `set_review_max_per_day` đề một ngày; nếu ngày đó trong `plan.csv` có `planned_min` nhỏ hơn thời lượng ước tính của đề (n_questions × `target_sec_per_q` ÷ 60) thì dời tối đa `set_review_max_shift_days` ngày tới ngày đủ thời gian, không có thì giữ nguyên ngày và để anh quyết. Mỗi lần dời ghi lý do vào `note`.
4. **Bỏ qua hoặc hoãn**: dòng lịch cũ đổi `status` thành `skipped` hoặc `moved` kèm `note`; nếu hoãn thì thêm một dòng `pending` mới cùng `round`. Nhờ giữ dòng cũ mà dashboard biết anh hoãn bao nhiêu lần.

**Kết quả từng câu qua các lượt** (suy ra từ `attempts` theo `question_ref` và `round`, không lưu riêng):

| Nhóm | Điều kiện | Việc làm tiếp |
| --- | --- | --- |
| `stable` | Đúng ở mọi lượt | Không cần làm gì |
| `learned` | Sai lượt trước, đúng lượt này | Theo dõi, kiểm tra lại ở lượt sau |
| `regressed` | Đúng lượt trước, sai lượt này (quên) | Ghi vào `errors.csv` nếu chưa có |
| `persistent` | Sai từ hai lượt liên tiếp trở lên | Phân tích lại nguyên nhân vì có thể không phải thiếu kiến thức mà là đọc sai đề (khi có thẻ ôn thì đây là ứng viên thẻ `origin = leech`, BACKLOG.md) |

**Cách các lệnh ghi các bảng này:**

- `sets scan` đăng ký mỗi thư mục trong `question-bank/` có `question.md` thành một bài test: `set_id` là **tên thư mục** (mục 2, "Quy tắc lưu một bài test"), số câu đếm theo các dòng `## Question N`, và tạo dòng `questions.csv` cho từng câu mới (đáp án đúng, tag để trống cho anh điền). `sets add` dùng cho bài test từ nền tảng khác, không có thư mục.
- `import --set <set_id>` nhập một lượt làm bài test (mục 4.15): đối chiếu đáp án anh chọn với `questions.correct_answer`, ghi `attempts` và, nếu `review_sessions` chưa có lượt đó, ghi luôn session rồi xếp lịch như lệnh `review` (số câu đúng do script đếm từ đáp án, không phải gõ `--correct`).
- `review` ghi một dòng `review_sessions` với `session_id` là `<set_id>-r<round>` (lượt làm đủ đề) hoặc `<set_id>-r<round>m<k>` (lượt `missed_only` thứ k của lượt đó), rồi cập nhật `review_schedule` theo bốn bước trên. Lượt `missed_only` không đổi lịch và không làm tăng `round`.

**Lưu ý khi đọc điểm:** làm lại cùng một đề thì điểm tăng một phần vì nhớ đáp án của chính đề đó. Vì vậy lượt `round` ≥ 2 **không vào Readiness Index và heatmap** (chỉ `first_attempt = 1` được tính). Điểm các lượt làm lại chỉ dùng để đo mức giữ được kiến thức.

### 4.11 `sets.csv` — danh mục bài test

**Vì sao có:** lịch làm lại nằm theo bài test, nên cần một danh mục với số câu và trạng thái. Không có bảng này thì không biết bài nào đã thuộc, bài nào đang ôn, và số câu mỗi bài để tính thời lượng. Mỗi dòng ứng với một thư mục trong `question-bank/`.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `set_id` | **tên thư mục** của bài test, ví dụ `domain-people` | Khóa. Phần đầu của `question_ref` (`domain-people-Q6` → `domain-people`) trùng `set_id`, để mỗi câu truy ra bài test của nó mà không cần cột nối riêng. Đường dẫn bài test suy ra từ đây (`question-bank/<set_id>/`), nên không có cột `path` |
| `title` | tên hiển thị | Để báo cáo đọc được; mặc định bằng `set_id` |
| `source` | nguồn đề | Ngưỡng đạt phụ thuộc nguồn |
| `n_questions` | số câu | Ước tính thời lượng làm bài (n × `target_sec_per_q`); phải bằng số dòng của bài này trong `questions.csv` |
| `minutes` | số phút làm bài của cả bài test | Thời lượng dùng để xếp lịch làm lại (ngày có `planned_min` nhỏ hơn thì dời). Anh đặt tay (3 bài hiện có: 80 phút); bỏ trống thì script ước tính n × `target_sec_per_q` ÷ 60 |
| `status` | `active` / `mastered` / `retired` | `mastered` do script đặt khi hoàn thành khoảng cách cuối với điểm đạt; `retired` khi anh bỏ bài test (ví dụ trùng nội dung). Chỉ bài `active` mới có lịch |

### 4.12 `review_sessions.csv` — mỗi lượt làm một đề

**Vì sao có:** `attempts` ghi từng câu nhưng không có khái niệm "một lượt làm đề". Cần bảng này để biết lượt nào, ngày nào, điểm bao nhiêu, từ đó mới vẽ được đường điểm qua các lượt và tính được có làm đúng lịch không. Lượt đầu tiên cũng ghi ở đây, vì lịch SR bắt đầu từ lượt đó.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `session_id` | mã duy nhất | Khóa; nối với `attempts.session_id` và `review_schedule.session_id` |
| `set_id` | mã đề | Nối với `sets.csv` |
| `round` | 1, 2, 3, ... | Lượt thứ mấy của đề này; trục ngang của đường điểm qua các lượt |
| `date` | ngày làm thực tế | Mốc tính ngày hạn lượt sau; so với `review_schedule.due_date` để biết trễ bao nhiêu ngày |
| `scope` | `full` / `missed_only` | `full` = cả đề (mặc định); `missed_only` = chỉ các câu sai lượt trước. Phân biệt để điểm hai loại không bị trộn khi so với `advance_pct` |
| `n_questions`, `n_correct` | số câu đã làm, số câu đúng | Lưu số thô thay vì phần trăm; vẫn dùng được khi nền tảng không cho xuất từng câu. Khi có `attempts` thì phải khớp (mục 6) |

### 4.13 `review_schedule.csv` — lịch làm lại đề

**Vì sao có:** để biết đề nào **đến hạn, quá hạn** mà không phải suy ra mỗi lần. Lịch là dữ liệu có trạng thái (hoãn, bỏ qua, dời vì thiếu thời gian), nên không thể chỉ tính từ ngày làm lượt đầu. Giữ cả dòng đã hoãn để biết anh trễ nhịp ở đâu.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `set_id` | mã đề | Nối với `sets.csv` |
| `round` | lượt dự kiến (2, 3, ...) | Cùng `set_id` xác định một lượt; nếu hoãn thì dòng mới giữ nguyên `round` |
| `due_date` | ngày hạn | Cơ sở tính "đến hạn hôm nay" và "quá hạn N ngày" của mục ôn tập ngắt quãng |
| `interval_days` | khoảng cách danh nghĩa đã dùng để tính hạn | Lượt sau cần biết `g` để chọn khoảng cách kế tiếp (mục 4.10) |
| `status` | `pending` / `done` / `skipped` / `moved` | Trạng thái lượt; `pending` quá `due_date` là quá hạn |
| `session_id` | mã lượt đã làm, khi `status = done` | Nối lịch với kết quả thực tế |
| `note` | lý do dời, hoãn, cờ điểm thấp | Truy lại vì sao lịch lệch so với công thức |

### 4.14 `card_reviews.csv` — đã chuyển sang BACKLOG.md

Mỗi lần ôn một thẻ hoãn lại cùng `cards.csv`: xem [BACKLOG.md](BACKLOG.md) mục B3. Số mục 4.14 được giữ để các tham chiếu cũ không lệch.

### 4.15 `question-bank/` — nội dung đề và lời giải (Markdown)

**Vì sao có:** nội dung đề và lời giải là văn bản dài để anh đọc, CSV không hợp. Nhưng mọi **metadata** của bài test (đáp án đúng, số đáp án phải chọn, tag, đáp án anh chọn, ngày làm, số phút) nằm ở CSV để script lọc, đếm, đối chiếu mà không phải đoán từ văn bản. Quy tắc chung (cái gì ở Markdown, cái gì ở CSV) nằm ở mục 2, "Quy tắc lưu một bài test"; mục này chỉ nêu mẫu của hai file Markdown.

**Bố cục.** Mỗi bài test một thư mục, tên thư mục là tên bài test. Làm lại bài test thì **thêm** một file `wrong-answer-v{x+1}.md`, không sửa file của lượt trước:

```
question-bank/domain-people/
  question.md            # đề, một lần, không có đáp án
  wrong-answer-v1.md     # các câu sai của lượt 1 kèm lời giải thích
  wrong-answer-v2.md     # các câu sai của lượt 2 kèm lời giải thích (nếu có)
  tag-stats.md      # (tùy chọn) thống kê tag của anh, script không đọc
```

**`question.md`** (đề; mọi bài test dùng chung một mẫu):

```
## Question 6

Đoạn văn câu hỏi (một hoặc nhiều dòng), giữ nguyên chữ in đậm của anh.

- A. Lựa chọn thứ nhất
- B. Lựa chọn thứ hai
- C. ...
```

| Phần | Quy tắc | Lý do |
| --- | --- | --- |
| `## Question N` | N liền từ 1, không thêm chữ sau số (`## Question 3 (multi)` bị từ chối) | `sets scan` đếm số câu, và `question_ref` (`domain-people-Q6`) suy ra từ đây; N là `questions.q_no` |
| Đoạn văn | Trước dòng lựa chọn đầu tiên | Nội dung đề, để anh đọc và để Claude giải thích |
| `- A. ...` | Mỗi lựa chọn một dòng, liên tiếp từ A (tối đa F), ít nhất 2; sau lựa chọn không có gì khác | Chữ cái là khóa của `questions.correct_answer` và `attempts.answer`; luôn theo thứ tự trong `question.md`: nếu nền tảng đảo thứ tự lựa chọn khi làm lại, đổi về thứ tự của `question.md` trước khi ghi `answer` |
| Không có dòng metadata | Không ghi tên bài test, tag, số đáp án phải chọn, đáp án đúng trong file này | Các thông tin đó nằm ở `sets.csv` và `questions.csv`; tên bài test là tên thư mục |

**`wrong-answer-v{x}.md`** (các câu sai của lượt x và lời giải thích; `x` là số lượt, khớp `review_sessions.round`):

```
## Question 6

### Câu hỏi thực chất là gì?
(một câu)

### Loại bẫy
(nếu anh chọn sai)

### Vì sao đáp án đúng đúng ở đúng thời điểm
(...)
```

| Phần | Quy tắc | Lý do |
| --- | --- | --- |
| Tên file | `wrong-answer-v1.md`, `wrong-answer-v2.md`, ...; mỗi file ứng với đúng một dòng `review_sessions` có `round = x` | `x` là khóa nối với CSV, nên file không cần ghi lượt, ngày hay số phút |
| `## Question N` | N phải có trong `question.md` **và là câu anh trả lời sai ở lượt x** (`attempts.correct = 0` với `round = x`); câu làm đúng không có tiêu đề; không cần có đủ mọi câu sai, nhưng nên viết hết | Khóa nối với `questions.q_no`; lời giải chỉ phục vụ câu sai, vì câu đúng không cần giải thích |
| Lời giải | Mọi thứ dưới `## Question N`, tự do theo CLAUDE.md mục 12; tiêu đề trong lời giải dùng cấp `###` trở xuống (cấp `##` chỉ dành cho `## Question N`) | Script chỉ đọc các tiêu đề `## Question N`, không đọc nội dung lời giải |
| Không có dòng metadata | Không ghi đáp án đúng, đáp án anh chọn, ngày, số phút, điểm | `questions.correct_answer`, `attempts.answer`, `review_sessions.date/n_correct` giữ các thông tin này |

`correct` trong `attempts` do script tính: bằng 1 khi và chỉ khi `answer` **trùng khít** `questions.correct_answer` (cùng tập chữ cái). `domain` lấy từ `questions.domain`, nếu trống thì từ domain của `task_code`; `task_code` lấy từ `questions.task_code`, nếu trống thì từ tag đầu tiên có trong `tag_map.csv`.

**Nhập thẳng từ trang LMS.** Với bài test làm trên Moodle LMS (CMC Global), lưu trang "Attempt review" thành file `.html` rồi chạy `python pmp.py import-lms <file.html> [--date D] [--set-minutes M] [--domain people|process|be] [--classify file.csv]`. Một lệnh làm đủ mục này: tạo thư mục `question-bank/<tên>/` (tên mặc định là tiêu đề trang, ví dụ `Mini-Cute 01` thành `mini-cute-01`; đổi bằng `--set`), ghi `question.md`, chép ảnh vào `images/`, thêm dòng `sets`, các dòng `questions` (đáp án đúng, `select_n`), `attempts` (đáp án anh chọn, đúng/sai, lượt 1), `review_sessions`, xếp lịch làm lại, và tạo khung `wrong-answer-v1.md` cho các câu sai (anh hoặc Claude viết lời giải sau). Trang LMS không có ngày làm và số phút nên nhập bằng `--date`, `--minutes`; không có nhãn task nên `--domain` hoặc `--classify` (CSV `q_no,task_code,tags`) gán cho các câu, không gán thì các câu chưa vào RI và heatmap. Chạy lại với bài test đã có (cùng `--set`) là một **lượt làm lại**: script đối chiếu đề và đáp án đúng với `question.md` và `questions.csv`, tự đổi chữ cái nếu LMS xáo thứ tự lựa chọn, rồi ghi lượt kế tiếp. Chỉ hỗ trợ dạng chọn một hoặc nhiều đáp án (multichoice); dạng khác bị từ chối kèm số câu. Thêm `--dry-run` để xem trước.

**Vòng đời một lượt** (khi bài test đến hạn trong `plan --show` hoặc `sets list`):

1. Anh làm bài trên nền tảng, rồi ghi đáp án đã chọn của **mọi** câu (kể cả câu làm đúng) vào một file CSV tạm hai cột `q_no,answer` (mẫu do `import --set <set_id> --answer-template` tạo). File tạm này không phải dữ liệu lưu trữ: sau khi nhập, đáp án nằm ở `attempts.csv`.
2. `python pmp.py import --set <set_id> --answers <file> --date D` kiểm tra đủ câu và chữ cái hợp lệ so với `questions.csv` (không nhiều chữ hơn `select_n`), rồi ghi `n` dòng vào `attempts` (`round` = lượt kế tiếp, `first_attempt` = 0 nếu `round` ≥ 2, `set_type` = `review`, có `answer`), ghi `review_sessions` (ngày, số câu đúng do script đếm) và xếp lịch lượt sau như lệnh `review`. Lệnh in luôn so sánh với lượt trước: sai→đúng, đúng→sai, vẫn sai (và bao nhiêu câu chọn lại đúng đáp án sai cũ).
3. Anh (hoặc Claude) viết lời giải thích cho **các câu sai** của lượt đó vào `wrong-answer-v{x}.md` theo CLAUDE.md mục 12 (danh sách câu sai lấy từ `attempts.correct = 0`).
4. `python pmp.py sets check` kiểm tra lại toàn bộ (mục 6).

Lượt phải nhập theo thứ tự (không nhảy cóc lượt 3 khi chưa có lượt 2) và mỗi lượt chỉ nhập một lần. Muốn chữa một đáp án đã nhập: sửa dòng trong `attempts.csv` (sao lưu trước) và, nếu cần, `n_correct` trong `review_sessions.csv`; không còn bản thứ hai ở Markdown để sửa theo.

**Lịch sử của một câu** là các dòng `attempts` cùng `question_ref`, xếp theo `round`; không cần bảng riêng. Ví dụ minh họa với câu 6 của bài test `domain-people` (đáp án đúng là `B;D` theo `questions.csv`; lượt 1 là dữ liệu thật của anh, lượt 2 là giả định):

| `question_ref` | `round` | `date` | `answer` | `correct` | Ý nghĩa |
| --- | --- | --- | --- | --- | --- |
| domain-people-Q6 | 1 | 2026-11-20 | `E` | 0 | Chọn thiếu và sai |
| domain-people-Q6 | 2 | 2026-11-23 | `B;D` | 1 | Đã học (sai→đúng) |

**Lưu ý về dữ liệu lượt 1.** Bản ghi cũ chỉ có đáp án anh chọn cho câu **sai**; với 121 câu làm đúng ở lượt 1 (45 + 39 + 37), `answer` được điền bằng đáp án đúng, theo giả định "câu không ghi đáp án là làm đúng" mà anh đã xác nhận khi nhập lượt 1. Đó là hệ quả của giả định, không phải dữ liệu anh ghi lúc làm.

### 4.16 `questions.csv` — từng câu của các bài test

**Vì sao có:** đáp án đúng, số đáp án phải chọn và tag là metadata của **câu hỏi**, không đổi giữa các lượt và cần để máy tính `correct`, `item_type` và kiểm tra `answer`. Trước đây các thông tin này nằm lẫn trong file Markdown (dòng `Select`, `Tags`, `Correct Answer`), khiến script phải phân tích văn bản và chép lại `Correct Answer` ở mỗi lượt. Một dòng mỗi câu, sinh khi `sets scan` thấy câu mới trong `question.md`; anh điền `correct_answer` (và tag nếu có).

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `question_ref` | `<set_id>-Q<N>`, ví dụ `domain-people-Q6` | Khóa; nối với `attempts.question_ref` và `errors.attempt_ref` |
| `set_id` | tên bài test = tên thư mục | Nối với `sets.csv`; phải trùng phần đầu của `question_ref` |
| `q_no` | N của `## Question N` trong `question.md` | Khóa nối với file Markdown; liền từ 1, đủ `n_questions` dòng mỗi bài |
| `select_n` | số đáp án phải chọn (1 hoặc nhiều) | Quyết định `attempts.item_type` (`multi` khi >1) và số chữ của `correct_answer`; không phải đoán từ chữ "Select one or more" trong đề |
| `correct_answer` | các chữ cái A–F, sắp tăng dần, cách nhau `;` (ví dụ `B;D`) | Điểm đối chiếu để script tự tính `correct`. Chỉ có một bản, không chép lại theo lượt, nên không thể lệch giữa các lượt |
| `tags` | **một tag kiến thức chính** (240 câu hiện có đã được gán đủ; nếu sau này có nhiều tag thì cách nhau `;`), hoặc trống | Nối tag với task qua `tag_map.csv`. Phân cách là `;` vì tên tag có thể chứa dấu phẩy (ví dụ `Agile Coaching, Mentoring & Facilitation`) |
| `domain` | `people` / `process` / `be` | Điền cho mọi câu, lấy từ domain của `task_code` (hai cột luôn khớp nhau). Dùng khi nguồn đề chỉ cho domain mà chưa cho task thì để `task_code` trống và điền `domain` |
| `task_code` | mã task ECO (`PE1`–`PE8`, `PR1`–`PR10`, `BE1`–`BE8`) | Gán cho mọi câu (250 câu hiện có do Claude gán theo nội dung câu hỏi, 21–22/11/2026, anh nên rà lại). Bài `domain-people`, `domain-process`, `domain-business` chỉ dùng task cùng domain với bài để khớp RI; bài hỗn hợp như `mini-cute-01` dùng task theo từng câu. `attempts.csv` không còn hai cột này (bỏ 22/11/2026): `report` đọc domain và task của câu từ đây, qua `question_ref` |

`correct_answer` là điều anh có thể chữa nếu phát hiện đáp án đúng bị chép sai; nếu chữa thì phải tính lại `attempts.correct` và `review_sessions.n_correct` của bài test đó (sao lưu trước), nên `sets check` kiểm tra khớp.

### 4.17 `todo.csv` — việc trong to-do ROADMAP đã tích

**Vì sao có:** ROADMAP ở dashboard là danh sách việc có ô tích (`- [ ]` / `- [x]`) cho 7 ngày tới và mọi việc quá hạn, lấy từ `plan.csv` (mỗi ngày có phút kế hoạch > 0 là một việc) và `review_schedule.csv` (mỗi lượt làm lại đề đang `pending` hoặc `done` là một việc). `dashboard.md` được sinh lại mỗi lần chạy nên không thể là nơi nhớ dấu tích, và `plan.csv` không có cột trạng thái; bảng nhỏ này nhớ việc nào anh đã xong. Lượt làm lại đề thì **không cần tích tay**: lệnh `review` hay `import --set` đổi `review_schedule.status` thành `done` và việc tự hiện đã tích.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `key` | `plan:YYYY-MM-DD` (ngày trong `plan.csv`) hoặc `review:<set_id>:<round>`; ký tự ngoài `A-Za-z0-9_.:-` được mã hóa `%XX` | Khóa. Cũng là chuỗi nằm trong chú thích ẩn `<!--todo:KHOA-->` ở cuối mỗi dòng to-do của `dashboard.md`, để lệnh `dashboard` đọc lại dấu tích anh gõ |
| `done_date` | ngày lệnh `dashboard` thấy dấu tích | Biết việc được ghi nhận xong khi nào (không phải giờ làm); dùng cho tổng kết tuần |

**Cách ghi (khác các bảng khác):** anh không sửa file này. Anh đổi `[ ]` thành `[x]` ở dòng việc trong `out/dashboard.md` (hoặc bấm vào ô nếu trình soạn thảo cho phép), rồi chạy `python pmp.py dashboard`. Lệnh này đọc `dashboard.md` cũ **trước khi** sinh lại: dòng `[x]` mới thì thêm vào bảng (`done_date` là hôm nay); dòng đang có trong bảng mà anh đổi về `[ ]` thì xóa khỏi bảng. `report` cũng thấy các dấu tích đó nhưng chỉ trong bộ nhớ, vẫn không ghi `data/`.

**Việc nào hiện:** từ hôm nay đến hết `todo_window_days` ngày (mặc định 7) cộng việc quá hạn chưa xong. Việc đã xong từ trước hôm nay thì không hiện nữa (dòng trong bảng vẫn giữ để biết đã tích). Ngày dự phòng có 0 phút không phải việc. Bảng không sao lưu mỗi lần ghi: đây là trạng thái của giao diện, mất đi thì tích lại là xong.

## 5. Quan hệ giữa các bảng

```
eco_tasks.task_code ─┬─ questions.task_code ── questions.question_ref ─┬─ attempts.question_ref ── errors.attempt_ref
                     └─ errors.task_code                               └─ attempts.session_id ──── review_sessions.session_id

sets.set_id (= tên thư mục) ─┬─ questions.set_id ─── questions.question_ref ── attempts.question_ref
                             ├─ review_sessions.set_id ─── review_schedule.session_id (khi status = done)
                             ├─ review_schedule.set_id
                             └─ tiền tố của attempts.question_ref (domain-people-Q6 → domain-people)

question-bank/<set_id>/question.md ───── "## Question N" ↔ questions.q_no (question_ref <set_id>-QN); số câu → sets.n_questions
question-bank/<set_id>/wrong-answer-v{x}.md ── "## Question N" ↔ questions.q_no; x ↔ review_sessions.round
import --set <set_id> ──► attempts (round, answer; correct tính từ questions.correct_answer) + review_sessions (round)

plan.phase ─── ROADMAP (giai đoạn, mốc, việc hôm nay); plan.focus ─── mã task (questions.task_code) của giai đoạn
plan.date ─────────────────── todo.key = plan:<date> ──┐
review_schedule.(set_id, round) ── todo.key = review:<set_id>:<round> ──┴─ to-do của ROADMAP (xong = có trong todo, hoặc review_schedule.status = done)
out/suggestion.md ─── section "Gợi ý hôm nay" (không thuộc data/, do tác vụ Daily PMP ghi)
```

Các nối này là **khóa ngoại do script kiểm tra**, không phải do CSV ép buộc (mục 6).

## 6. Quy tắc toàn vẹn dữ liệu

Script từ chối dòng vi phạm và nói rõ dòng nào, vì sao.

| Quy tắc | Lý do |
| --- | --- |
| `task_code` (khi không trống) phải có trong `eco_tasks.csv`; mỗi dòng `questions` phải có `domain` hoặc `task_code` | Gõ sai một ký tự là task đó lệch khỏi heatmap; không có cả hai thì câu không thuộc domain nào |
| `import`: nhập tất cả hoặc không gì (một dòng lỗi là không ghi gì), bỏ qua dòng trùng (cùng `question_ref`, ngày, kết quả), sao lưu `attempts.csv` trước khi ghi thêm | Nhập lại cùng một file không nhân đôi dữ liệu; lỗi giữa chừng không để lại dữ liệu nửa vời |
| Ngày hợp lệ, không ở tương lai; thang 1–6 (`root_cause`), 1–5 (`trap_type`) và 0/1 đúng miền | Chặn lỗi gõ nhầm làm méo chỉ số |
| `errors.attempt_ref` phải tồn tại trong `attempts.csv`. Khi bảng đó còn trống thì chỉ cảnh báo (vì chưa nhập kết quả bài test); `--force` để bỏ qua | Tránh sổ lỗi mồ côi mà vẫn dùng được sổ lỗi từ ngày đầu |
| `attempts`: cùng `question_ref` chỉ có đúng một dòng `first_attempt=1` | Nếu không, Readiness Index đếm một câu hai lần |
| `trap_type` chỉ có khi `root_cause` ∈ {2,3,4} | Giữ phân loại lỗi nhất quán |
| `attempts`: `first_attempt = 1` khi và chỉ khi `round = 1`; cặp (`question_ref`, `round`) là duy nhất | Một lượt làm một câu chỉ ghi một lần, và RI không lẫn lượt làm lại |
| `question_ref` bắt đầu bằng một `set_id` có trong `sets.csv` và theo mẫu `<set_id>-Q<số>`; khi đó phải có dòng tương ứng trong `questions.csv` và `attempts.session_id` bắt buộc có | Mỗi câu của một bài test truy ra đúng bài test, đúng đáp án đúng và đúng lượt |
| Mỗi thư mục có `question.md` trong `question-bank/` có đúng một dòng `sets.csv` với `set_id` bằng tên thư mục, và ngược lại (trừ bài test không có thư mục, thêm bằng `sets add`); `set_id` chỉ gồm chữ thường, số và dấu gạch ngang | Tên thư mục là tên bài test, không có tên thứ hai; thư mục không có dòng hoặc dòng không có thư mục là dấu hiệu đổi tên dở dang |
| `questions.csv`: `q_no` của mỗi bài liền từ 1 và khớp các tiêu đề `## Question N` trong `question.md`; số dòng bằng `sets.n_questions`; `question_ref` = `<set_id>-Q<q_no>`; `correct_answer` gồm đúng `select_n` chữ cái khác nhau, đều là lựa chọn có trong câu | `correct_answer` và `select_n` là nguồn duy nhất để chấm; sai một ký tự là chấm sai cả lượt |
| `review_sessions.n_correct` bằng tổng `attempts.correct` của lượt đó, khi có dữ liệu từng câu | Hai nguồn không được lệch nhau |
| `attempts.answer` (khi không trống): chữ A–F sắp tăng dần, cách nhau `;`, không lặp, không nhiều chữ hơn `questions.select_n` của câu. Với câu thuộc một bài test: luôn có `answer`, và `correct` = 1 khi và chỉ khi `answer` trùng khít `questions.correct_answer` | Đáp án đã chọn và kết quả đúng/sai không được mâu thuẫn |
| Bài test: `question.md` và mọi `wrong-answer-v{x}.md` đúng mẫu mục 4.15; không có dòng metadata (tag, đáp án, ngày) trong file Markdown; mỗi `wrong-answer-v{x}.md` có `review_sessions` với `round = x` và mọi `## Question N` trong đó có trong `question.md` và là câu sai của lượt đó (`attempts.correct = 0`); một lượt có đủ `n_questions` dòng `attempts`, mỗi câu một dòng; lượt N chỉ nhập sau khi lượt N−1 đã có; mỗi lượt chỉ nhập một lần | Lượt làm không thiếu câu, không bị chia đôi, và file Markdown không giữ bản thứ hai của thứ đã có ở CSV. `import --set` và `sets check` kiểm tra |
| `sets check`: `attempts.correct` của mọi lượt khớp `questions.correct_answer` và `review_sessions.n_correct` | Phát hiện sửa `correct_answer` mà quên tính lại các lượt đã nhập |
| `review_schedule`: mỗi (`set_id`, `round`) có tối đa một dòng `pending` hoặc `done`; dòng `done` phải có `session_id` tồn tại với `round` khớp; không có dòng `pending` quá `review_cutoff_date` | Giữ lịch không trùng, không mồ côi, không vượt hạn chót |
| `errors`: không ghi hai lần cùng `attempt_ref` trong một ngày | Chặn nhập trùng. Sửa dòng đã có bằng `retest`; lệnh này sao lưu trước vào `data/backup/<ngày>/` |
| Chỉ thêm dòng cuối với bảng sự kiện; sửa hàng loạt phải sao lưu vào `data/backup/` trước | Bảo vệ dữ liệu, vì anh không có cách nhập lại lịch sử |
| `todo.csv`: tiêu đề `key,done_date`; `key` theo mẫu `plan:<ngày>` hoặc `review:<set_id>:<round>`, không trùng nhau; chỉ lệnh `dashboard` ghi, và chỉ khi có dấu tích mới hoặc bỏ tích | Giữ một nguồn duy nhất cho dấu tích; `report` và `--dry-run` không ghi |
| `out/suggestion.md` (nếu có): dòng đầu `date: YYYY-MM-DD`, sau đó các mục `## Tiêu đề` và dòng `- ý`; chỉ hiện ở dashboard khi `date` bằng hôm nay, thiếu hoặc sai mẫu thì bỏ qua | File này do máy sinh, không phải dữ liệu của anh; ngày quá cũ không được giả làm gợi ý hôm nay |
| Mã hóa UTF-8 **có BOM** (`utf-8-sig`), có tiêu đề cột, tên cột `snake_case` | Excel trên Windows chỉ nhận ra UTF-8 khi có BOM, không có thì tiếng Việt bị vỡ; script đọc bằng `utf-8-sig` nên đọc được cả file có và không có BOM |

## 7. Ma trận: dữ liệu nào nuôi module nào

Nếu một bảng cần cho module chưa có dòng nào thì module đó báo `insufficient_data` thay vì bịa số.

| Module | Bảng dữ liệu nuôi module | Ghi chú |
| --- | --- | --- |
| 1 Tổng quan, Readiness | `attempts`, `questions`, `eco_tasks`, `config` | Chỉ lượt `first_attempt = 1`; RI không còn tạm tính từ bài mock |
| 2 Tiến độ | `attempts`, `plan`, `sets`, `review_sessions`, `config` | Ô "Câu lượt đầu" so với 1.200 và với mức kỳ vọng theo giờ kế hoạch; phút thi thử 7 ngày lấy từ `sets.minutes` |
| 3 Heatmap | `attempts`, `questions`, `eco_tasks`, `config` | Chỉ lượt `first_attempt = 1` |
| 4 Error log | `errors`, `attempts`, `config` | |
| 5 Ôn tập ngắt quãng | `review_schedule`, `review_sessions`, `sets`, `questions`, `attempts` (các lượt `round` ≥ 2, cột `answer`), `errors` (`retest_*`), `config` | Hai tầng ở mục 4.10: đề đến hạn và quá hạn, đường điểm qua các lượt, nhóm câu `persistent` (kèm `answers` và `same_wrong_answer`) |
| 6 ROADMAP | `plan`, `review_schedule`, `sets` (số phút), `todo`, `config`, `eco_tasks` và kết quả các module 1–5 | To-do 7 ngày tới kèm việc quá hạn (có ô tích), lưu ý từ số liệu, giai đoạn, mốc sắp tới |
| Gợi ý hôm nay | `out/suggestion.md` | Section riêng ở dashboard; chỉ hiện khi `date` bằng hôm nay; không có bảng |
| Quy tắc R1, R2, G1, G2 | `attempts`, `questions`, `config` | G1/G2 dựa vào RI |

Các module cũ "Log mock", "Nhật ký học & sức khỏe" và "Calibration" nằm ở [BACKLOG.md](BACKLOG.md).

## 8. Khối lượng, sao lưu và khi nào chuyển sang SQLite

**Ước lượng khối lượng** (đến ngày thi):

| Bảng | Dòng dự kiến | Căn cứ |
| --- | --- | --- |
| `attempts` | khoảng 2.300–3.300 | 1.200 lượt đầu (`question_target`) + khoảng 720 dòng lượt làm lại (3 bài test × 80 câu × 3 lượt) + các đề khác |
| `sets` | khoảng 3–10 | 3 bài test trong `question-bank/` và các bài test từ nền tảng luyện đề |
| `questions` | khoảng 240–500 | Mỗi câu của mỗi bài test một dòng (3 bài × 80 câu hiện có) |
| `review_sessions` | khoảng 15–40 | Mỗi đề tối đa 4 lượt (1 lượt đầu + 3 lượt làm lại) |
| `review_schedule` | khoảng 30–60 | Mỗi lượt một dòng, cộng thêm các dòng hoãn |
| `plan` | 57 | Một dòng mỗi ngày |
| `todo` | khoảng 60–120 | Mỗi việc đã tích một dòng (57 ngày kế hoạch cộng các lượt làm lại đề tự được tích) |
| `errors` | khoảng 300–500 | Giả định sai 25–35% |

Tổng nhỏ hơn 2 MB, nên CSV đọc toàn bộ vào bộ nhớ mỗi lần chạy `report` là ổn, không cần chỉ mục.

**Sao lưu:** chép nguyên thư mục `data/` vào `data/backup/<ngày>/` trước mọi thao tác sửa hàng loạt hoặc `import`. Nên chép thêm một bản ra nơi khác (OneDrive hoặc ổ khác) mỗi tuần, vì thư mục dự án chưa dùng Git.

**Quyền riêng tư:** dữ liệu nằm hoàn toàn trên máy anh, không đẩy lên dịch vụ nào; Claude chỉ đọc `out/report.json` để tư vấn. Tác vụ định kỳ Daily PMP chỉ ghi vào `out/`; điều duy nhất nó làm ngoài `out/` là để lệnh `dashboard` cập nhật `data/todo.csv` khi anh vừa tích việc (mục 4.17).

**Khi nào nên chuyển sang SQLite:** khi (a) cần ràng buộc khóa ngoại thật vì dữ liệu nhập sai lặp lại, (b) có thêm nguồn đề làm số dòng vượt vài chục nghìn, hoặc (c) muốn truy vấn tùy ý ngoài các module hiện có. Khi chuyển, mỗi CSV thành một bảng cùng tên cột nên không phải thiết kế lại.

## 9. Quyết định thiết kế bổ sung (đã duyệt)

| # | Thay đổi | Lý do |
| --- | --- | --- |
| 1 | `errors.date` | Tính lỗi lặp 7 ngày và xu hướng mà không phải truy ngược |
| 2 | `errors.trap_type` | Nối 6 nguyên nhân của dashboard với 5 loại bẫy anh đã tự phân tích |
| 3 | (đã bỏ 22/11/2026) `attempts.mock_id`: attempts không còn nối với mock | Mock chỉ lưu tổng theo domain ở `mocks.csv` |
| 4 | `eco_tasks.legacy_code` | Ánh xạ nhãn ECO 2021 → 2026 khi `import` |
| 5 | `config.confidence_map` | Chuyển thang tự tin 1–5 thành xác suất cho Brier và bias |
| 6 | Toàn bộ schema `cards.csv` | Overview chỉ nói "hàng đợi Leitner", chưa có trường |
| 7 | Quy tắc toàn vẹn ở mục 6 | Overview chỉ nêu "kiểm tra hợp lệ" ở mức chung |

Thay đổi nào về schema sau này đều sửa ở file này, và sửa CLAUDE.md nếu logic hoặc tên trường được nhắc ở đó bị ảnh hưởng.

**Lưu ý (22/11/2026):** các quyết định bên dưới nhắc tới `mocks`, `cards`, `card_reviews`, `study_log`, `wellbeing`, `adjustments`, `confidence_map`, `recall_pre`, `confidence`, quy tắc R3–R9 hoặc module 7–8 được giữ nguyên làm lịch sử thiết kế; những thứ đó nay đã bỏ hoặc chuyển sang BACKLOG.md theo #38–#44.

### Quyết định về Spaced Repetition và Active Recall (đã duyệt)

Các mục dưới đây được thêm theo yêu cầu làm lại một đề theo Spaced Repetition. Các mục này đã được anh duyệt: khoảng cách 3/7/14 do anh chọn, ngưỡng 85/60 và hạn cuối 14/01/2027 anh chấp nhận mặc định. Tất cả chỉnh được trong `config.json`; sau 2–3 lượt làm lại đầu tiên nên xem lại ngưỡng theo dữ liệu thực. Chưa chạy thử vì chưa có code.

| # | Thay đổi | Lý do |
| --- | --- | --- |
| 8 | Ba bảng mới `sets`, `review_sessions`, `review_schedule` | Làm lại cả đề theo lịch cần biết đề nào, lượt nào, khi nào đến hạn |
| 9 | `attempts` thêm `session_id`, `round`, `recall_pre`; `set_type` thêm giá trị `review` | Theo dõi từng câu qua các lượt và đo tác dụng của Active Recall |
| 10 | Thêm `card_reviews`; bỏ `review_count`, `correct_count` khỏi `cards`; thêm `origin`, `created` | Tính true retention theo cửa sổ và dựng lại được trạng thái thẻ |
| 11 | `config` thêm 9 trường (nhóm "Làm lại đề" và "Thẻ") | Mọi ngưỡng lịch nằm một chỗ |
| 12 | Quy tắc lập lịch ở mục 4.10 (lượt đầu không đổi khoảng cách; ≥85% giãn, <60% quay về đầu) | Khoảng cách tự thích nghi theo mức nhớ thật |
| 13 | Lượt `round` ≥ 2 không vào RI và heatmap | Làm lại cùng đề thì điểm tăng một phần vì nhớ đáp án, không phản ánh trình độ |

### Quyết định bổ sung khi cài đặt bước 6: import (chờ anh xem)

| # | Thay đổi | Lý do |
| --- | --- | --- |
| 20 | `attempts` thêm cột `domain`; `task_code` có thể trống | Bộ LMS và nhiều nền tảng không cho nhãn task, nhưng RI và R1 chỉ cần domain |
| 21 | RI lấy khoảng 150 câu gần nhất **chia theo tỷ trọng domain** (50/62/39) thay vì 150 câu gần nhất chung | Cửa sổ chung bị lệch khi vừa làm liền một loạt câu của một domain: chạy thử với 240 câu LMS, People biến mất khỏi cửa sổ và RI thành `null` |
| 22 | `import --lms` coi câu không có dòng `My Answer` là làm đúng, và bắt buộc có cờ `--assume-unmarked-correct` | File đáp án chỉ ghi `My Answer` cho câu sai; đây là giả định về dữ liệu, không được ngầm định. **Đã thay bằng #27**: file mới có `My Answer` ở mọi câu nên không còn giả định |
| 23 | `data/tag_map.csv` (tag kiến thức → task) do anh điền; chọn task của tag đầu tiên có ánh xạ | Câu LMS có tag kiến thức (Stakeholder, Risk Register...) nhưng không có task ECO; không tự đoán ánh xạ |
| 24 | `legacy_code` để trống; `--eco 2021` chỉ nhập khi nhãn có trong `legacy_code` | PMI không công bố bảng ánh xạ 2021 → 2026; không tự đặt |

### Quyết định bổ sung khi cài đặt bước 4 (chờ anh xem)

Phát sinh lúc viết lệnh `sets`, `review`, `card`, `plan --show` và module 6–8; chưa phải thiết kế đã duyệt.

| # | Thay đổi | Lý do |
| --- | --- | --- |
| 14 | `config.card_daily_volume = 20` | Quy tắc R4 cần một con số cho "khối lượng 1 ngày"; chưa có số liệu thật nên chọn 20 thẻ/ngày, anh chỉnh được |
| 15 | `session_id` dạng `<set_id>-r<round>` và `-r<round>m<k>` | Khóa dễ đọc, truy ra đề và lượt từ mã |
| 16 | Lượt `missed_only` không đổi lịch, không tăng `round` | Điểm chỉ trên các câu sai không so được với ngưỡng 85/60 của cả đề |
| 17 | `sets scan` tự nhận đề từ `question-bank/` | Tránh gõ tay 3 bài test. Cách nhận tên thư mục `domain-*` / `lms-domain-*` đã bỏ, thay bằng #33 |
| 18 | Thẻ Leitner trong `cards.csv` (không dùng Anki) | Mặc định đã nêu ở CLAUDE.md mục 11; anh chưa trả lời Anki hay Leitner |
| 19 | Câu `persistent` (sai hai lượt gần nhất) là ứng viên tạo thẻ `origin = leech` | Report liệt kê, nhưng việc tạo thẻ vẫn do anh làm bằng `card add`; chưa tự động |

### Quyết định bổ sung khi chuẩn hóa `question-bank/` và lưu đáp án từng lượt (chờ anh xem)

Phát sinh từ yêu cầu 21/11/2026: đưa dữ liệu trong `question-bank/` về dạng script đọc được, và lưu đáp án anh chọn ở mỗi lần làm lại một câu. Đã chạy thử trên bản sao của dự án (lượt 2 giả lập của `lms-people`: đủ luồng mẫu, điền, nhập, `report`, `dashboard`, `sets check`) và có test; **chưa dùng với lượt 2 thật**.

| # | Thay đổi | Lý do |
| --- | --- | --- |
| 25 | `attempts` thêm cột `answer` (đặt trước `correct`) | Giữ anh chọn gì ở từng lượt. Không thêm bảng mới: mỗi (câu, lượt) đã là một dòng của `attempts` nên cột mới nằm đúng hạt dữ liệu |
| 26 | `question.md` và `wrong-answer-vN.md` theo một mẫu nghiêm ngặt (mục 4.15); định dạng cũ không còn được đọc. **Mẫu đã đổi bởi #34**: nay Markdown chỉ còn nội dung, không còn dòng `Tags`, `Select`, `Correct Answer` | Ba bộ trước đây có ba kiểu: tag là `**Tags:** [...]` hay `**Tag**: X` (có tag chứa dấu phẩy bị tách sai), lựa chọn `a.` hay `A.`, dòng `Select one:` nằm trong đề. Mẫu mới có tên trường cố định, parser báo lỗi theo dòng thay vì đoán |
| 27 | Đáp án anh chọn có ở mọi câu của mọi lượt (kể cả câu đúng); bỏ cờ `--assume-unmarked-correct` | Muốn có đáp án từng lượt thì phải ghi cả câu đúng; không còn giả định ngầm nào cần xác nhận. Nơi lưu nay là `attempts.answer` (#35), không còn `My Answer` trong Markdown |
| 28 | Số đáp án phải chọn là trường của câu; `item_type` lấy từ đó | Trước đây đoán từ dấu `&` hoặc `,` trong đáp án. Nay là `questions.select_n` (#35) |
| 29 | `import` nhập lượt bất kỳ (`--round`, mặc định lượt kế tiếp) và có `--answer-template`; lượt 2 trở đi ghi `set_type = review`, `first_attempt = 0` | Lượt làm lại là việc lặp lại nhiều lần nên cần mẫu sẵn và lệnh nhập chung với lượt 1. Việc ghi `Set`, `Round`, `Date`, `Minutes` ở đầu file `wrong-answer-vN.md` đã bỏ bởi #34; lệnh đổi tên theo #36 |
| 30 | Lệnh `sets check` | Một chỗ để kiểm tra mọi file đề/đáp án trước khi nhập, và phát hiện file sửa sau khi đã nhập |
| 31 | Module 6: mỗi câu `persistent` có thêm `answers` (đáp án qua các lượt) và `same_wrong_answer`; khối có thêm `persistent_same_wrong_answer` | Để `answer` nuôi một module (nguyên tắc 2, mục 1); chưa hiển thị trên dashboard |
| 32 | Chuyển dữ liệu hiện có: `attempts.csv` 240 dòng điền `answer` từ `answer-v1.md` (tên cũ, nguồn của lần chuyển này) (đối chiếu `correct` khớp 100%); `sets.csv` sửa `path` của `lms-people` và `lms-process` (còn trỏ tới tên file cũ); bảng thống kê tag chuyển từ cuối `question.md` sang `tag-stats.md`; bỏ 6 đoạn chép nhầm từ lời nhắc cho Claude (câu 38, 42, 48, 77 của People: cặp Correct/My Answer + dòng "Giải thích 2 đáp án..."; câu 50, 68 của Process: dòng "Bổ sung giải thích... @knowledge/..."); tiêu đề `##` trong lời giải hạ thành `###` (15 chỗ) | Bản gốc nằm ở `data/backup/2026-11-21/question-bank-before-refactor/`, `attempts-before-answer-column.csv`, `sets-before-path-fix.csv` |

### Quyết định khi định nghĩa lại "bài test" (21/11/2026, chờ anh xem)

Theo yêu cầu: mỗi thư mục trong `question-bank/` là một bài test, tên thư mục là tên bài test; Markdown chỉ giữ nội dung, metadata ở CSV. **Đây là thay đổi thiết kế, chưa cài**: code `pmp*.py`, `tests/`, dữ liệu trong `data/` (`sets`, `attempts`, `review_sessions`, `review_schedule` còn tên `lms-*`, `sets.path`, chưa có `questions.csv`) và các file trong `question-bank/` (còn các dòng `Set`, `Tags`, `Select`, `Correct Answer`, `My Answer`) vẫn theo mẫu cũ cho đến khi chuyển.

| # | Thay đổi | Lý do |
| --- | --- | --- |
| 33 | Mỗi thư mục trong `question-bank/` là một bài test; tên thư mục = tên bài test = `sets.set_id` = phần đầu `question_ref`. Bỏ các tên bài test cũ (`lms-*`), bỏ cách nhận tên `lms-domain-*`, bỏ cột `sets.path` | Một tên duy nhất cho một bài test; đường dẫn suy ra từ tên nên không cần lưu |
| 34 | `question.md` chỉ còn tiêu đề câu, đoạn văn, lựa chọn; `wrong-answer-v{x}.md` chỉ còn lời giải thích của **các câu sai** dưới `## Question N` (câu đúng không có mặt). Bỏ các dòng `Set`, `Round`, `Date`, `Minutes`, `Tags`, `Select`, `Correct Answer`, `My Answer` | Markdown chỉ lưu nội dung cần thiết để đọc; tránh giữ hai bản của cùng một thông tin |
| 35 | Thêm `questions.csv` (`correct_answer`, `select_n`, `tags`, `domain`, `task_code`); `attempts.answer` là nơi duy nhất giữ đáp án anh chọn; ngày, số phút, số câu đúng của lượt ở `review_sessions` | Mọi metadata nằm ở CSV để script lọc và kiểm tra, không phải phân tích văn bản |
| 36 | `import --lms <set_id>` đổi thành `import --set <set_id>`, đọc đáp án từ file CSV tạm `q_no,answer`; ngày và số phút qua tham số | Không còn file Markdown chứa đáp án để đọc; tên lệnh không gắn với một nguồn đề |
| 37 | Bỏ mục "Vì sao chọn CSV mà không phải SQLite hay Google Sheets" | Anh yêu cầu bỏ; lựa chọn CSV vẫn là thiết kế hiện tại, điều kiện chuyển sang SQLite giữ ở mục 8 |

### Quyết định thu hẹp ngày 22/11/2026

Theo yêu cầu: chỉ giữ những gì dữ liệu hiện có (bài test từ LMS) nuôi được; phần còn lại làm sau.

| # | Thay đổi | Lý do |
| --- | --- | --- |
| 38 | Bỏ 4 cột `time_sec`, `confidence`, `changed_answer`, `recall_pre` khỏi `attempts.csv`; còn 8 cột `date, session_id, round, question_ref, first_attempt, item_type, answer, correct` | LMS không cung cấp, cả 250 dòng hiện có đều để trống; các mục dùng chúng (calibration, nhịp làm bài) đã hoãn |
| 39 | Bỏ bảng `mocks.csv`; mock là một bài test trong `sets.csv` (+ `review_sessions`, `attempts`) | `sets.csv` đã có nguồn, số câu, số phút; câu của bài mock vào RI và heatmap như mọi câu lượt đầu |
| 40 | Chuyển `study_log`, `wellbeing`, `cards`, `card_reviews`, `adjustments` sang BACKLOG.md; gỡ lệnh `log`, `well`, `card`, `mock` | Làm sau; mã và test cũ giữ ở `data/backup/2026-11-22/code-before-backlog/` |
| 41 | Bỏ quy tắc R9; R3–R8 sang BACKLOG.md; G1 so RI < `rules.G1.ri_pct` (60) và RI không tăng; G2 so RI < `rules.ri_yellow_min` (65) hoặc có domain < `rules.G2.domain_pct` (65) | R9 theo yêu cầu; R3–R8 cần bảng đã hoãn; G1/G2 cần một nguồn thay cho điểm Mock 1 và 2 mock gần nhất |
| 42 | Thêm mục ROADMAP ở dashboard (khóa `roadmap` trong `report.json`) và file `out/suggestion.md` do tác vụ Daily PMP viết | Đối chiếu lộ trình 57 ngày với số liệu hiện tại và có gợi ý cho hôm nay |
| 43 | Bỏ `config.readiness_by_source`: RI và mọi bài test dùng chung ngưỡng 75/65 | Ngưỡng theo nguồn chỉ có nghĩa khi có bảng mock theo nguồn |
| 44 | Bỏ khỏi dashboard SPI, burndown 26 task và ô "Buffer còn lại"; "Tiến độ" còn ô "Câu lượt đầu" và phút thi thử | Cần `study_log`; xem BACKLOG.md mục B7 |
| 45 | "Gợi ý hôm nay" thành section riêng của dashboard (không còn là mục con của ROADMAP) | Theo yêu cầu ngày 22/11/2026; nội dung vẫn là `out/suggestion.md` |
| 46 | ROADMAP thành to-do list có ô tích: việc 7 ngày tới từ `plan.csv` và `review_schedule.csv`, kèm việc quá hạn; bỏ bảng "Hôm nay" và "3 ngày tới" (to-do đã gồm), giữ "Lưu ý từ số liệu", "Các giai đoạn", "Mốc sắp tới" | Theo yêu cầu; việc ôn lỗi (`retest`) và quy tắc R1/R2/G1/G2 không thuộc hai nguồn trên nên nằm ở "Lưu ý", không có ô tích |
| 47 | Thêm `todo.csv` (`key`, `done_date`) và `config.todo_window_days` = 7; dấu tích gõ trong `dashboard.md`, lệnh `dashboard` đọc lại và ghi vào `todo.csv` | Cần chỗ nhớ dấu tích vì `dashboard.md` bị sinh lại; chọn CSV (không giữ trạng thái chỉ trong file sinh ra) để mất `out/` không mất dấu tích. Đánh đổi: `dashboard` không còn chỉ đọc `data/` |

## 10. Dữ liệu cố ý **không** lưu

| Không lưu | Lý do |
| --- | --- |
| Nội dung câu hỏi, các lựa chọn và lời giải trong CSV | Đã có trong `question-bank/` (`question.md`, `wrong-answer-v{x}.md`); lưu `question_ref` là đủ để nối, tránh hai nơi lệch nhau. **Đáp án đúng, số đáp án phải chọn và đáp án anh chọn thì có lưu ở CSV** (`questions.correct_answer`, `questions.select_n`, `attempts.answer`) vì là metadata và dữ liệu anh tạo ra, không được để trong Markdown |
| Đáp án đúng, đáp án anh chọn, ngày làm, số phút trong file Markdown | Mỗi thông tin chỉ có một nơi (mục 2, "Quy tắc lưu một bài test"); để ở cả hai nơi thì có lúc lệch nhau |
| Các chỉ số đã tính (RI, % domain) | Tính lại từ dữ liệu thô mỗi lần; lưu sẵn sẽ lỗi thời khi đổi ngưỡng. Chỉ `out/report.json` giữ bản chụp để Claude đọc |
| Bảng lịch ôn riêng cho từng câu | Đơn vị lịch là cả đề (`review_schedule`). Kết quả từng câu qua các lượt suy ra từ `attempts` theo `round`; câu sai dai dẳng thì chuyển thành thẻ ôn (hoãn, BACKLOG.md mục B3) để có lịch riêng ở tầng khái niệm |
| Văn bản anh tự nhớ ra khi Active Recall | Tốn công nhập mỗi câu; nếu sau này ghi lại Active Recall thì chỉ lưu kết quả (BACKLOG.md mục B3). Phần cần giữ lại bằng lời đã có ở `errors.why_best` và `errors.key_phrase` |
| "Điểm đỗ" | PMI không công bố; chỉ lưu ngưỡng kinh nghiệm trong `config.json` và luôn gọi đúng tên |
| Tình trạng đã học từng chủ đề trong `knowledge/` | Hiện anh tự ghi trong bảng keyword ở `question-bank/pmp_experiement.md` (cột *Learned Daily/Date*). Giữ làm nguồn đọc cho module 9 tùy chọn, không sao chép sang CSV |
| Thông tin định danh, tài khoản nền tảng luyện đề, mật khẩu | Dashboard không cần; giảm rủi ro nếu thư mục bị chia sẻ |
