# BACKLOG.md — Việc đã chuyển ra khỏi phạm vi hiện tại (thực hiện sau)

Ngày 22/11/2026 anh thu hẹp dashboard về những gì dữ liệu hiện có nuôi được. Các mục dưới đây **không còn** nằm trong [DATABASE.md](DATABASE.md), [DASHBOARD.md](DASHBOARD.md), [CLAUDE.md](CLAUDE.md) và không còn trong code; chúng được giữ nguyên văn ở đây để làm khi nào cần.

- **Mã nguồn và test cũ** (chạy được, đủ lệnh `log`, `well`, `mock`, `card`, module thói quen, calibration, SPI, burndown, quy tắc R3–R9) nằm ở `data/backup/2026-11-22/code-before-backlog/`. Dựng lại một mục là lấy từ đó, không viết lại từ đầu.
- Khi làm lại một mục: đưa thiết kế về DATABASE.md và DASHBOARD.md, thêm lệnh nhập liệu và test, rồi xóa mục đó khỏi file này.
- Không có dữ liệu nào bị mất: các file CSV tương ứng chưa từng được tạo trong `data/` (chưa có dòng nhập nào).

## Mục lục

| # | Mục | Phụ thuộc |
| --- | --- | --- |
| B1 | Bảng `study_log.csv` | nuôi SPI, burndown task, buffer, thói quen |
| B2 | Bảng `wellbeing.csv` | nuôi sức khỏe (ngủ, mệt, tải công việc), quy tắc R5 |
| B3 | Bảng `cards.csv` và `card_reviews.csv` | nuôi thẻ Active Recall, true retention, quy tắc R4 |
| B4 | Bảng `adjustments.csv` | nuôi lịch sử điều chỉnh, dấu "đã áp dụng 7 ngày qua" |
| B5 | Mục dashboard "Thói quen và calibration" | B1, B2, B6 |
| B6 | Bốn cột đã bỏ khỏi `attempts.csv` | nuôi calibration, nhịp làm bài |
| B7 | Chỉ số tiến độ theo giờ học (SPI, burndown task, buffer) | B1 |
| B8 | Quy tắc điều chỉnh R3–R8 | B1, B2, B3, bảng mock theo phần |
| B9 | Cấu hình đã gỡ khỏi `config.json` | |
| B10 | Lệnh CLI đã gỡ | |
| B11 | Bảng `mocks.csv` đã bỏ hẳn (ghi lại để biết vì sao không có trong backlog) | |
| B12 | Bảng `errors.csv` đã gộp vào `attempts.csv` (22/11/2026): các trường, lệnh và số liệu đã bỏ | B6 |

## B1. Bảng `study_log.csv`

### B1.1 `study_log.csv` — nhật ký học

**Vì sao có:** đo **thời gian học thực tế** và **chất lượng** thời gian đó. Không đo thì không tính được SPI, tỷ lệ học chủ động, streak.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `date` | ngày | Nhóm theo ngày để so với `plan.csv` |
| `minutes` | số phút | Thời gian thô; tử số của SPI |
| `activity` | `read` / `video` / `questions` / `anki` / `error_review` / `mock` | Phân biệt học thụ động (read, video) với học chủ động (còn lại). Nghiên cứu về retrieval practice cho thấy tự kiểm tra hiệu quả hơn đọc lại, nên dashboard cần theo dõi tỷ lệ này (cảnh báo khi active <60% từ tuần 3) |
| `focus_1to5` | 1–5 | Thời gian 60 phút mơ màng không bằng 30 phút tập trung. **Giờ hiệu quả = phút × focus ÷ 5**, dùng thay cho phút thô khi tính SPI |
| `task_codes` | danh sách mã task, ngăn cách `;` | Biết thời gian đã đổ vào task nào, để đối chiếu với kết quả và với `focus` của kế hoạch |

Lệnh nhập (đã gỡ): `python pmp.py log --minutes 60 --activity questions --focus 4 --tasks "PR1;PR2"`; tự hỏi từng trường khi thiếu tham số, cảnh báo ngày ngoài khoảng ôn, in tổng kết ngày (phút, giờ hiệu quả, kế hoạch).

## B2. Bảng `wellbeing.csv`

### B2.1 `wellbeing.csv` — ngủ, mệt, tải công việc

**Vì sao có:** kết quả học bị ảnh hưởng bởi sức khỏe và công việc (cuối năm có đợt chốt release). Nếu không ghi, một tuần điểm thấp sẽ bị hiểu nhầm là do kiến thức rồi tăng giờ học, khiến mệt hơn. Dữ liệu này giúp đổi cách xử lý thành "nghỉ" thay vì "học thêm".

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `date` | ngày | Nối với `study_log` và `plan` cùng ngày |
| `sleep_h` | số giờ | Ngủ <6 giờ kích hoạt R5 (ngày phục hồi) |
| `fatigue_1to5` | 1–5 | Mệt ≥4 hai ngày liền kích hoạt R5 |
| `work_load` | `L` / `M` / `H` | Giải thích vì sao SPI giảm; cơ sở để R6/R7 dồn lại kế hoạch hợp lý |
| `note` | ghi chú tự do | Sự kiện bất thường (ốm, đi công tác) mà các cột khác không nắm được |

Lệnh nhập (đã gỡ): `python pmp.py well --sleep 6.5 --fatigue 3 --work M [--note ...] [--replace]`; mỗi ngày một dòng, `--replace` thay dòng đã có (sao lưu trước). Quyền riêng tư: đây là dữ liệu cá nhân, chỉ nằm trên máy anh.

## B3. Thẻ Active Recall: `cards.csv` và `card_reviews.csv`

### B3.1 `cards.csv` — thẻ Active Recall (chỉ dùng nếu không dùng Anki)

**Vì sao có:** ghi nhớ không đều theo thời gian; thẻ ôn đúng lúc sắp quên hiệu quả hơn ôn dồn, và nhìn mặt trước rồi tự nhớ mặt sau (Active Recall) hiệu quả hơn đọc lại. Bảng này giữ **trạng thái hiện tại** của từng thẻ để biết thẻ nào đến hạn, quá hạn; **lịch sử từng lần ôn** nằm ở `card_reviews.csv` (B3.2). Nếu anh dùng Anki thì bỏ cả hai file này và để script đọc số liệu từ Anki.

CLAUDE.md chỉ nói "hàng đợi Leitner"; các trường dưới đây là phần thiết kế chi tiết cho bảng này.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `card_id` | mã thẻ | Khóa |
| `task_code` | mã task | Nối kết quả ôn thẻ với heatmap |
| `source_ref` | file `knowledge/pmp_*.md` hoặc `question_ref` | Thẻ sinh ra từ đâu, để mở lại nguồn khi không nhớ |
| `origin` | `knowledge` / `error` / `leech` / `manual` | Thẻ từ bài học, từ một câu sai, từ câu **sai dai dẳng** qua các lượt làm lại đề (mục 4.10), hay anh tự tạo. Cho biết loại thẻ nào giữ được tốt, loại nào hay quên |
| `created` | ngày | R4 giới hạn thẻ mới theo ngày nên phải biết thẻ nào mới tạo |
| `front`, `back` | mặt trước, mặt sau | Nội dung thẻ |
| `box` | 1–5 (Leitner) | Mức độ thuộc; quyết định khoảng cách lần ôn tiếp |
| `last_review`, `next_due` | ngày | Tính thẻ đến hạn, thẻ quá hạn (R4: quá hạn nhiều hơn khối lượng 1 ngày thì ngừng thẻ mới). `next_due = last_review + card_box_gaps_days[box-1]` |

Bộ đếm `review_count`, `correct_count` **không còn nằm ở đây**: true retention tính từ `card_reviews.csv` trong cửa sổ `retention_window_days`. Nhờ vậy `box`, `last_review`, `next_due` có thể dựng lại bằng cách chạy lại toàn bộ lịch sử ôn nếu bảng này lỡ hỏng.

### B3.2 `card_reviews.csv` — mỗi lần ôn một thẻ

**Vì sao có:** để tính true retention theo cửa sổ gần đây và dựng lại trạng thái thẻ khi cần. Mỗi dòng là một lần anh tự nhớ mặt sau rồi chấm đúng hay sai.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `card_id` | mã thẻ | Nối với `cards.csv` |
| `date` | ngày ôn | Chọn các lần ôn trong `retention_window_days`; tính thẻ nào đã quá hạn bao lâu |
| `result` | 1/0 | `1` = nhớ đúng trước khi lật; `0` = không nhớ. True retention = tỷ lệ `result = 1` trong cửa sổ (cảnh báo khi < `retention_min`); nhiều `0` liên tiếp ở cùng một thẻ cho biết thẻ cần viết lại |

**Quy tắc lập lịch hộp Leitner** (đã gỡ khỏi `pmp_sr.py`, còn trong bản sao lưu):

- Ôn đúng thì lên một hộp (tối đa hộp 5); quên thì về hộp 1: `card_next_box(box, result, n_boxes=5) = min(box + 1, n_boxes) if result == 1 else 1`.
- `next_due = last_review + card_box_gaps_days[box - 1]` (xem B9).
- `card add` đặt `card_id` dạng `c-1`, `c-2`; thẻ mới có `box = 1` và `next_due` là ngày tạo. `card review` cập nhật `cards` (có sao lưu) và thêm một dòng `card_reviews`; không ôn hai lần một thẻ trong một ngày trừ khi `--force`.
- Câu `persistent` (sai hai lượt gần nhất) là ứng viên tạo thẻ `origin = leech`; report liệt kê, việc tạo thẻ do anh làm bằng `card add`.
- Báo cáo (module 6 cũ): thẻ đến hạn (`next_due` <= hôm nay), quá hạn (`next_due` < hôm nay), số thẻ theo hộp, true retention trong `retention_window_days`; hàng đợi "tự tin nhưng sai" (câu sai lượt đầu có `confidence` >= 4, làm lại D+2 và D+7, đối chiếu `errors.csv`) cần thêm cột `confidence` (B6).

**Active Recall ghi lại những gì** (trích từ DATABASE.md mục 4.10 cũ; chỉ ghi kết quả, không ghi lại văn bản anh tự nhớ ra):

| Dữ liệu | Nằm ở | Ý nghĩa |
| --- | --- | --- |
| `recall_pre` (`none` / `match` / `miss`) | `attempts` (cột đã bỏ, B6) | Đã che lựa chọn và tự nêu đáp án trước chưa, và có khớp không |
| `confidence` 1–5, chấm trước khi chốt | `attempts` (cột đã bỏ, B6) | Biết mình có đang nhớ thật hay chỉ đoán |
| `result` 1/0 sau khi tự nhớ mặt sau thẻ, trước khi lật | `card_reviews` | Thẻ nào anh thật sự nhớ được |

**Cập nhật 23/11/2026:** phần ôn **theo tag kiến thức** của tầng 3 đã làm riêng bằng `tags.csv` + `tag_reviews.csv` + lệnh `tags` (DATABASE.md mục 4.18–4.19; chấm 3 mức 0/1/2, hộp Leitner 1–5, hộp và hạn tính lại từ lịch sử). Phần còn hoãn ở đây là **thẻ nhỏ** (định nghĩa, công thức, cặp dễ nhầm, thẻ `leech` từ câu sai dai dẳng) và true retention/R4.

Tầng 3 của ba tầng ôn tập (khái niệm: thẻ định nghĩa, công thức, cặp dễ nhầm; hộp Leitner 1–5) là phần này; hai tầng còn lại (cả đề, một câu sai) vẫn ở DATABASE.md mục 4.10.

## B4. Bảng `adjustments.csv`

### B4.1 `adjustments.csv` — lịch sử điều chỉnh lộ trình

**Vì sao có:** để biết **mỗi lần đổi kế hoạch có hiệu quả hay không**. Không có bảng này thì Claude có thể đổi kế hoạch liên tục mà không ai kiểm chứng; có bảng này thì tổng kết Chủ nhật so sánh được trước và sau.

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `date` | ngày đề xuất | Mốc thời gian |
| `rule_code` | `R1`–`R9`, `G1`, `G2` | Quy tắc nào kích hoạt; thống kê quy tắc nào hay kích hoạt nhất |
| `trigger_value` | giá trị đo được lúc kích hoạt | Lưu bằng chứng (ví dụ domain People 61%) để sau này kiểm tra quy tắc có đặt ngưỡng hợp lý không |
| `action` | hành động đã đề xuất | Ghi lại đúng việc đã đề xuất |
| `approved` | 1/0 | **Claude chỉ được sửa kế hoạch khi anh duyệt**; ghi rõ cả việc anh từ chối |
| `result_after_7d` | thay đổi chỉ số sau 7 ngày | Đóng vòng phản hồi: điều chỉnh có kéo chỉ số lên không |

Liên quan: `plan --apply` (chưa làm) là lệnh duy nhất sẽ sửa `plan.csv` và luôn ghi kèm một dòng ở đây; `report` đọc bảng này để đánh dấu quy tắc **vừa được áp dụng trong 7 ngày qua** (`already_applied_last7d = true`: không đề xuất lại mà chưa có lý do mới). Khi chưa có bảng này, Claude sửa `plan.csv` sau khi anh duyệt (sao lưu vào `data/backup/<ngày>/` trước) và nói rõ việc đã đổi trong tin nhắn.

## B5. Mục dashboard "Thói quen và calibration"

### B5.1 Mô tả trong DASHBOARD.md cũ

| Khối | Nội dung |
| --- | --- |
| **Thói quen học và sức khỏe** | Tỷ lệ học chủ động trong 7 ngày và theo tuần (chủ động gồm questions, anki, error_review, mock; đọc và xem video là thụ động). Từ tuần 3 mà dưới 60% là cảnh báo. Ngoài ra có streak ngày học liên tiếp, giấc ngủ, mức mệt, tải công việc và số ngày mệt liên tiếp |
| **Calibration: có biết mình sai không** | So mức tự tin với kết quả thật trên 150 câu lượt đầu. Cột "Tự tin (kỳ vọng)" và "Thực tế đúng" nên gần bằng nhau; thực tế thấp hơn kỳ vọng nghĩa là tự tin quá mức |

Các chỉ số calibration:
- **Ma trận tự tin × đúng/sai:** nhóm "tự tin – sai" trên 10% là đáng lo.
- **Bias:** tự tin trung bình trừ tỷ lệ đúng, đơn vị điểm %. Trên +10 điểm % là tự tin quá mức.
- **Brier score:** trung bình (xác suất − kết quả)². Càng thấp càng tốt.
- **Nhóm `recall_pre`:** so % đúng giữa câu có tự nêu đáp án trước và không, để biết thói quen đó có giúp không.

### B5.2 Định nghĩa số liệu (trích CLAUDE.md mục 8 cũ)

- **Thói quen (module 7, khóa `habits`):** tỷ lệ học chủ động (questions, anki, error_review, mock; read và video là thụ động) trong 7 ngày và theo tuần, cảnh báo từ tuần 3 khi dưới `active_study_min_pct`; chuỗi ngày học liên tiếp (tính từ hôm nay, hoặc hôm qua nếu hôm nay chưa học); giấc ngủ, mệt, tải công việc 7 ngày qua và số ngày mệt liên tiếp.
- **Calibration (module 8, khóa `calibration`):** trên 150 câu lượt đầu có điểm tự tin. "Tự tin" là điểm >= 4. Bias = tự tin trung bình (theo `confidence_map`) trừ tỷ lệ đúng, tính bằng điểm %. Brier = trung bình của (xác suất − kết quả)². Ngoài ra so % đúng giữa các nhóm `recall_pre` để thấy tự nêu đáp án trước có giúp không.
- Ngưỡng cảnh báo: "Tự tin – sai" > 10%; bias > +10 điểm %; Active < 60% từ tuần 3; mệt ≥ 4 hai ngày; ngủ < 6 giờ.
- Hàm cũ: `build_habits`, `build_calibration` (`pmp_report.py`), `build_habits_and_calibration` (`pmp_dashboard.py`); test: `HabitsTests`, `CalibrationTests`.

## B6. Bốn cột đã bỏ khỏi `attempts.csv`

Bỏ ngày 22/11/2026 vì bộ LMS (nguồn đề hiện tại) không cung cấp, và các mục dùng chúng (calibration, nhịp làm bài, đổi đáp án theo mock) đã hoãn. Thêm lại cả bốn cột (theo đúng thứ tự cũ: `..., answer, correct, time_sec, confidence, changed_answer, recall_pre`) khi làm B5 hoặc khi một nguồn đề có số liệu này. Cột cũ trong DATABASE.md:

| Trường | Giá trị | Lý do lưu |
| --- | --- | --- |
| `time_sec` | giây | Phát hiện nhịp làm quá chậm (>75 giây/câu) hoặc quá nhanh |
| `confidence` | 1–5, chấm **trước** khi xem đáp án | Cơ sở của module 8: ma trận tự tin × đúng/sai, Brier, bias. Chủ yếu để bắt nhóm "tự tin nhưng sai", nhóm nguy hiểm nhất vì anh không biết mình sai |
| `changed_answer` | `none` / `r2w` / `w2r` | Đổi đúng→sai hay sai→đúng; cho biết có nên tin trực giác đầu hay không (module 4) |
| `recall_pre` | `none` / `match` / `miss` | **Active Recall:** `none` = xem luôn các lựa chọn; `match` = đã che lựa chọn, tự nêu "PM nên làm..." trước và khớp đáp án đúng; `miss` = tự nêu trước nhưng không khớp. Để kiểm tra việc tự nêu đáp án trước có giúp đúng nhiều hơn không, và để phân biệt "hiểu tình huống" với "bị lựa chọn dắt đi" (hai nguyên nhân hay lẫn trong hồ sơ lỗi của anh). Trống nếu không áp dụng |

## B7. Chỉ số tiến độ theo giờ học (SPI, burndown task, buffer)

Cần `study_log` (B1). Định nghĩa trong CLAUDE.md mục 8 cũ:

- **SPI (module 2):** giờ hiệu quả tích lũy ÷ giờ kế hoạch tích lũy, **tính đến hết hôm qua** (buổi sáng hôm nay chưa học). Giờ hiệu quả = phút × tập trung ÷ 5, chỉ tính từ `study_start`. Giờ của bài mock chỉ vào SPI khi anh có `log --activity mock`; nếu chưa thì `mock_days_without_log` nhắc. Ngưỡng cảnh báo `spi_warn` = 0,85; chậm > 15% (`progress_delay_pct`).
- **Task đã chạm / burndown 26 task:** task nằm trong `task_codes` của ít nhất một phiên `study_log`. Kế hoạch từng lấy mã task từ cột `focus` của `plan.csv` (hiểu cả `PR1-PR5`; cột này đã đổi thành `milestone`, không còn mã task nên khi làm lại phải có nguồn kế hoạch task khác), ngày xuất hiện đầu tiên là ngày kế hoạch. Dashboard hiện số task chưa chạm: đầu kỳ so với hiện tại, cho kế hoạch và thực tế.
- **Buffer còn lại:** `buffer_days` (5) trừ số buffer đã dùng (buffer day có học, hoặc đã được `plan --apply` đổi thành ngày học). Cảnh báo khi còn ≤ 2 và chưa tới D42 (`rules.buffer_low`, `rules.buffer_check_day_no`).
- **Ngày bỏ lỡ:** ngày kế hoạch (trước đây có `planned_min` > 0; cột này đã bỏ), đã qua, không có phiên học và không phải ngày mock.
- **Ô số ở đầu trang cũ:** "Buffer còn lại `{còn}/{tổng}`" kèm cảnh báo; các ô SPI, Task đã chạm, Mock gần nhất đã bỏ từ trước.
- Hàm cũ: `build_progress` (`pmp_report.py`, nhánh SPI/tasks/buffer); test: `ProgressTests`.

## B8. Quy tắc điều chỉnh R3–R8

R9 **bỏ hẳn** theo yêu cầu 22/11/2026. G1 và G2 vẫn còn nhưng đổi cách tính (xem CLAUDE.md mục 6: dựa vào RI thay vì bảng mock). Sáu quy tắc dưới đây hoãn vì dữ liệu của chúng nằm ở B1–B3 hoặc ở dữ liệu mock theo phần:

| Mã | Điều kiện | Hành động |
| --- | --- | --- |
| R3 | SPI <0,85 ba ngày liên tiếp | Dùng 1 buffer day; cắt đọc thụ động trước, giữ Anki và review lỗi |
| R4 | Thẻ quá hạn > khối lượng 1 ngày | Ngừng thẻ mới đến khi hết nợ |
| R5 | Mệt ≥4 hai ngày liền hoặc ngủ <6 giờ | Ngày phục hồi: chỉ 20–30 phút Anki |
| R6 | Lỡ 1 ngày | Chia phần thiếu vào 2–3 ngày sau (+20–30 phút/ngày) |
| R7 | Lỡ ≥3 ngày trong 1 tuần | Lên lại kế hoạch tuần theo top điểm ưu tiên ôn |
| R8 | Mock: phần 3 thấp hơn phần 1 ≥8 điểm % | Thêm 1 buổi 120 câu liên tục mỗi tuần |

Chi tiết cài đặt cũ (`build_rules`):

- R3 cần SPI dưới `spi_warn` ba ngày liền (`rules.R3.consecutive_days`).
- R4 so số thẻ quá hạn với `card_daily_volume`.
- R5 xét dòng `well` của hôm nay hoặc hôm qua: ngủ < `sleep_warn_h` hoặc mệt ≥ `fatigue_warn` trong `rules.R5.consecutive_days` ngày liền.
- R6 chỉ khi lỡ đúng hôm qua và chưa đủ ngưỡng R7 (`rules.R7.missed_days_in_week` = 3 ngày lỡ trong 7 ngày).
- R8 chưa từng xét được: cần % đúng theo từng phần của bài mock (`pct_s1`, `pct_s2`, `pct_s3`) mà `mocks.csv` chưa có. Nếu làm lại, đặt dữ liệu theo phần ở `review_sessions` hoặc `attempts` (thứ tự câu) thay vì khôi phục `mocks.csv`.
- R9 (đã bỏ): agile + hybrid thấp hơn predictive ≥ 10 điểm % → đọc lại Agile Practice Guide. Cần cột `approach`, mà `questions.csv` đã bỏ cột này (21/11/2026).
- Dấu "đã áp dụng trong 7 ngày qua" (`already_applied_last7d`) cần B4.

## B9. Cấu hình đã gỡ khỏi `config.json`

Giá trị trước ngày 22/11/2026, để khôi phục khi làm lại mục tương ứng:

```json
{
  "readiness_by_source": {
    "study_hall": { "total": 65, "domain_floor": 60 },
    "prepcast": { "total": 75, "domain_floor": 70 },
    "tia": { "total": 75, "total_high": 80, "domain_floor": 70 },
    "other": { "total": 75, "domain_floor": 70 }
  },
  "spi_warn": 0.85,
  "active_study_min_pct": 60,
  "retention_min": 80,
  "fatigue_warn": 4,
  "sleep_warn_h": 6,
  "overconfident_max_pct": 10,
  "bias_max_pts": 10,
  "buffer_days": 5,
  "confidence_map": { "1": 0.20, "2": 0.40, "3": 0.60, "4": 0.80, "5": 0.95 },
  "card_box_gaps_days": [1, 2, 4, 8, 16],
  "card_daily_volume": 20,
  "retention_window_days": 14,
  "rules": {
    "progress_delay_pct": 15,
    "buffer_low": 2,
    "buffer_check_day_no": 42,
    "R3": { "consecutive_days": 3 },
    "R5": { "consecutive_days": 2 },
    "R7": { "missed_days_in_week": 3 },
    "R8": { "section3_drop_pts": 8, "block_questions": 120 },
    "R9": { "agile_gap_pts": 10 },
    "G1": { "mock1_pct": 60 }
  }
}
```

Lý do lưu từng trường (trích DATABASE.md mục 3 cũ):

- `readiness_by_source`: mỗi nguồn đề có độ khó khác nhau nên không có một ngưỡng chung; chỉ có ý nghĩa khi có bảng mock theo nguồn. Hiện RI dùng ngưỡng 75/65 (`rules.ri_green_min`, `rules.ri_yellow_min`) cho mọi bài test.
- `spi_warn`, `active_study_min_pct`, `retention_min`, `fatigue_warn`, `sleep_warn_h`, `overconfident_max_pct`, `bias_max_pts`: ngưỡng kích hoạt các quy tắc và cảnh báo của B5, B7, B8.
- `confidence_map`: anh chấm tự tin theo thang 1–5 cho nhanh; script đổi sang xác suất để tính Brier và bias.
- `buffer_days`: để tính "buffer còn lại"; phải khớp số dòng `is_buffer = 1` trong `plan.csv`.
- `card_box_gaps_days`, `retention_window_days`, `card_daily_volume`: hộp Leitner 1–5, cửa sổ tính true retention, khối lượng ôn thẻ một ngày mà R4 so với số thẻ quá hạn.
- `G1.mock1_pct` (60) đổi thành `G1.ri_pct` (60): G1 nay so RI thay vì điểm Mock 1.

## B10. Lệnh CLI đã gỡ

| Lệnh | Tác dụng cũ | Bảng |
| --- | --- | --- |
| `log` | ghi một phiên học | `study_log` |
| `well` | ghi ngủ, mệt, tải công việc (`--replace` thay dòng đã có) | `wellbeing` |
| `card add` / `card review --id c-1 --result 1\|0` / `card list [--all]` | thẻ Active Recall hộp Leitner | `cards`, `card_reviews` |
| `mock` | ghi một bài mock (`--source`, `--total`, `--people/--process/--be`, ...); nay mock là một bài test, nhập bằng `import-lms` hoặc `sets add` + `review` | `mocks` (đã bỏ, B11) |
| `import ... --set-type`, `--mock-id` | loại lượt làm và mã mock cho `attempts` | cột `set_type`, `mock_id` (đã bỏ 22/11/2026) |

`plan --show` cũng không còn dòng "Thẻ đến hạn hôm nay".

## B11. `mocks.csv` đã bỏ hẳn

Không đưa vào backlog vì `sets.csv` đã bao gồm: một bài mock là **một bài test** (`sets`: `source`, `n_questions`, `minutes`), điểm mỗi lượt ở `review_sessions`, từng câu ở `attempts` (nên vào RI và heatmap như mọi câu lượt đầu). Những gì `mocks.csv` có mà thiết kế mới không có: % đúng theo approach, giây/câu theo 3 phần, số câu đánh dấu, năng lượng trước khi làm, ngưỡng theo nguồn đề. Nếu cần lại, thêm vào `sets` hoặc `review_sessions` chứ không khôi phục bảng riêng. Thiết kế cũ nằm ở `data/backup/2026-11-22/code-before-backlog/DATABASE.md` (mục 4.5).

## B12. `errors.csv` đã gộp vào `attempts.csv` (22/11/2026)

Anh bỏ bảng `errors.csv`, chỉ giữ dữ liệu ở `attempts.csv`. Ba trường **được chuyển**: `trap_type` (nay là mã R1–R5, nhiều mã cách nhau `;`), `key_phrase`, `why_best`; chúng chỉ có giá trị ở dòng `attempts` có `correct = 0` (DATABASE.md mục 4.4). Bảng `errors.csv` chưa từng được tạo trong `data/` nên không có dòng nào cần chuyển. Những gì **không chuyển** nằm ở đây:

| Trường cũ của `errors` | Ý nghĩa | Vì sao bỏ / thay bằng gì |
| --- | --- | --- |
| `attempt_ref`, `date`, `task_code` | nối câu sai, ngày ghi lỗi, task | `question_ref`, `date` và task (qua `questions.csv`) đã có ở `attempts` |
| `root_cause` (1–6) | ① hổng kiến thức · ② đọc sai/bỏ sót từ khóa · ③ sai mindset PMI · ④ bẫy đáp án gần đúng · ⑤ áp lực thời gian/mệt · ⑥ công thức/tính toán | thay bằng 5 mã R1–R5 (`attempts.trap_type`); không đối chiếu tự động được giữa hai hệ |
| `trap_type` cũ (1–5) | 5 loại bẫy: từ khóa · chi tiết gây nhiễu · nhảy cóc · sai cấp · nhìn lại quá khứ | tên cột được dùng lại cho mã R1–R5; bảng "Năm loại bẫy" trong `pmp_experiement.md` vẫn là tài liệu đọc đề, không còn lưu |
| `action` | việc cụ thể sẽ làm để sửa lỗi | không lưu |
| `repeat` (0/1) | lỗi đã gặp trong 7 ngày trước (cùng câu, hoặc cùng task + nguyên nhân + loại bẫy) | không lưu; câu sai nhiều lượt đã nằm ở `review_queue.question_outcomes` (`persistent`) |
| `retest_d2`, `retest_d7` | kết quả làm lại câu sau 2 và 7 ngày | không lưu; làm lại các câu sai bằng `review --scope missed_only`, mỗi lượt là một dòng `attempts` có `round` ≥ 2 |

**Lệnh đã gỡ:** `retest --ref <mã> --stage d2|d7 --result 1|0` và `retest --list`. Lệnh `error` đổi nghĩa: không còn thêm dòng vào bảng riêng mà sửa tại chỗ dòng `attempts` của lượt sai (tham số mới: `--ref`, `--trap R1,R4`, `--phrase`, `--why`, `--round`; bỏ `--task`, `--cause`, `--action`, `--date`, `--repeat`). `plan --show` không còn dòng "Câu lỗi đến hạn làm lại".

**Số liệu và quy tắc đã bỏ khỏi `report` (module 4, khóa `errors`):** quy tắc "②+③+④ >50% = vấn đề mindset" (`rules.mindset_share_pct` = 50); tỷ lệ lỗi lặp 7 ngày, cảnh báo khi >20% (`repeat_error_max_pct` = 20); số câu đến hạn làm lại D+2 và D+7 (`retest`, `reviews_due.errors_retest_d2/d7`) cùng dòng "Câu lỗi cần làm lại" ở khối "Lưu ý từ số liệu" của dashboard; `trap_breakdown`, `last7_total`, `by_cause.cum_pct`; `errors_logged` ở heatmap và top 5 ưu tiên. Hai khóa `repeat_error_max_pct` và `rules.mindset_share_pct` đã gỡ khỏi `config.json`.

**Làm lại khi cần:** mã nguồn, test và tài liệu trước thay đổi nằm ở `data/backup/2026-11-22/code-before-attempts-merge/`; `attempts.csv` 8 cột ở `data/backup/2026-11-22/code-before-attempts-merge/data/attempts.csv`. Nếu muốn lại vòng làm lại theo từng câu (D+2, D+7), nên làm trên `attempts` (lượt `missed_only` có lịch riêng) thay vì dựng lại bảng `errors`.
