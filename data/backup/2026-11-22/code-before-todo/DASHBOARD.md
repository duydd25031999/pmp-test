# DASHBOARD.md — Giải thích nội dung dashboard

Tài liệu này giải thích từng phần trên `out/dashboard.md`, file Markdown do `pmp_dashboard.py` sinh ra từ kết quả `report`. Logic và ngưỡng gốc nằm ở [CLAUDE.md](CLAUDE.md); tên bảng và trường dữ liệu nằm ở [DATABASE.md](DATABASE.md). Nếu có chỗ lệch, hai file đó quyết định. Những phần dashboard đã hoãn (thói quen, calibration, SPI, burndown, buffer, thẻ Active Recall) nằm ở [BACKLOG.md](BACKLOG.md).

## 1. Cách sinh và đọc dashboard

```powershell
python pmp.py dashboard --open
```

- Dashboard là **một file Markdown** (`out/dashboard.md`): mở bằng trình xem Markdown hoặc trình soạn thảo văn bản, không cần server, không tải gì từ mạng. `--open` mở bằng ứng dụng mặc định của file `.md`.
- Mỗi lần chạy lệnh, toàn bộ số liệu được **tính lại từ `data/`**. Nhập liệu xong thì chạy lại lệnh rồi mở lại file. Ngoài `data/`, lệnh chỉ đọc thêm `out/suggestion.md` (gợi ý hôm nay, xem mục 4).
- Ngưỡng và số đích lấy từ `config.json` qua `report`, không hard-code trong code sinh file.
- Chân trang ghi giờ tạo và số dòng của từng bảng dữ liệu, để biết file đang dựa trên dữ liệu nào.
- Không có biểu đồ vẽ: mọi biểu đồ cũ được thay bằng **bảng số liệu** (số và phần trăm, không có thanh khối hay đường xu hướng).
- **Tác vụ định kỳ "Daily PMP"** chạy mỗi sáng: sinh lại `report.json` và `dashboard.md`, đối chiếu ROADMAP với dashboard, viết `out/suggestion.md` rồi sinh lại dashboard để mục "Gợi ý hôm nay" có nội dung (mục 4).

### Quy ước hiển thị chung

| Thành phần | Ý nghĩa |
| --- | --- |
| 🟢 🟡 🟠 🔴 ℹ️ | Trạng thái: tốt, cần để ý, cảnh báo, nghiêm trọng, thông tin. Luôn đi kèm chữ, không bao giờ chỉ có biểu tượng |
| ⚠️ trước một con số | Chỉ số đó đang vượt ngưỡng cảnh báo |
| Dấu `–`, dòng chữ nghiêng "chưa đủ dữ liệu" | Chưa đủ dữ liệu để tính. Dashboard không bịa số, không chia cho 0 |

## 2. Phần đầu trang: Readiness Index và 2 ô số

### Readiness Index (RI)

Hiển thị dạng **`{điểm hiện tại}/75%`**, ví dụ `51/75%`: điểm hiện tại trên ngưỡng đèn xanh. Số 75 lấy từ `config.json` (`rules.ri_green_min`), đổi ngưỡng thì số này đổi theo.

- **Cách tính:** lấy 150 câu làm lần đầu gần nhất (chia theo tỷ trọng domain), tính độ chính xác từng domain, rồi nhân trọng số ECO: People 0,33 · Process 0,41 · Business Environment 0,26. Mỗi domain cần tối thiểu 10 câu. Câu của bài mock cũng là câu của một bài test nên được tính như mọi câu lượt đầu.
- **Khi chưa đủ câu:** hiện "chưa đủ dữ liệu" kèm domain còn thiếu. RI không còn tạm tính từ bảng mock (bảng đó đã bỏ).
- **Đèn:** xanh từ 75% trở lên, vàng từ 65% đến dưới 75%, đỏ dưới 65%.
- **Đi kèm:** thay đổi RI so với 7 ngày trước, và domain thấp nhất so với mức cảnh báo 70%.
- Đây là ngưỡng kinh nghiệm, **không phải điểm đỗ**. PMI không công bố điểm đỗ.

### Hai ô số

| Ô | Ý nghĩa |
| --- | --- |
| Còn đến kỳ thi | Số ngày đến ngày thi trong `config.json` (hiện giả định 18/01/2027), kèm ngày thứ mấy trong 57 ngày ôn và giai đoạn |
| Câu lượt đầu | `{số câu}/1200` và phần trăm so với mục tiêu 1.200 câu. Chỉ hiển thị một lần, ở đầu trang |

Ô "Buffer còn lại" và các ô SPI, Task đã chạm, Mock gần nhất đã bỏ (cần `study_log` hoặc bảng mock: xem BACKLOG.md). Các bài test trong `question-bank/` xem ở mục 3; các ngày dự phòng xem ở "Mốc sắp tới" (mục 4).

## 3. Các bài test trong question-bank

Bảng liệt kê các bài test (đề) đã đăng ký trong `sets.csv`. Mỗi dòng một bài test:

| Cột | Ý nghĩa |
| --- | --- |
| Bài test | Tên đề (cột `title` của `sets.csv`, ví dụ "LMS Domain People") |
| Số câu đúng/tổng số câu | Kết quả của **lần làm gần nhất** (lượt làm cả đề mới nhất), ví dụ `45/80`. `–` nghĩa là chưa làm lần nào |
| Ngày làm gần nhất | Ngày của lượt làm đó |
| Ngày dự định làm tiếp theo | Ngày hạn của lượt làm lại kế tiếp theo lịch Spaced Repetition. `–` là chưa có lịch, "đã thuộc" là đề đã `mastered` và không còn lịch |

- **Thứ tự:** giảm dần theo ngày dự định làm tiếp theo, tức bài có hạn xa nhất ở trên cùng. Bài chưa có lịch nằm cuối bảng; các bài cùng ngày xếp theo tên.
- Lượt chỉ làm lại câu sai (`missed_only`) không được tính là "lần làm gần nhất" vì chấm trên ít câu hơn.
- Một bài mock là **một bài test** như các bài khác: nhập bằng `import-lms` (hoặc `sets add` + `review`), nên hiện ở bảng này.
- Bài test nào đến hạn hoặc trễ hạn thì xem ở mục 7 (Làm lại cả đề).

## 4. ROADMAP

Đối chiếu lộ trình 57 ngày trong `plan.csv` với số liệu hiện tại: đang ở giai đoạn nào, việc gì đến hạn hôm nay, mốc nào sắp tới. Khóa `roadmap` trong `report.json` chứa toàn bộ số liệu này. Mục này chỉ tính từ dữ liệu và **không tự đổi kế hoạch**: đổi `plan.csv` vẫn phải do anh duyệt.

| Khối | Nội dung |
| --- | --- |
| **Hôm nay** | Một dòng kế hoạch của hôm nay (ngày thứ N/57, giai đoạn, phút kế hoạch, trọng tâm, mốc nếu có). Bên dưới là các việc đến hạn: đề quá hạn hoặc đến hạn làm lại, câu lỗi cần làm lại D+2 và D+7, ba task ưu tiên theo heatmap, và quy tắc đang kích hoạt (R1, R2, G1, G2). Hôm nay ngoài lịch ôn thì có dòng báo "không nằm trong lịch ôn" |
| **Gợi ý hôm nay** | Lời gợi ý do tác vụ Daily PMP viết vào `out/suggestion.md` (xem bên dưới). Chỉ hiện khi file ghi đúng ngày hôm nay; file của ngày khác hiện "đã cũ", chưa có file hiện "chưa có gợi ý" |
| **Các giai đoạn** | 6 giai đoạn của `plan.csv`: ngày bắt đầu–kết thúc (D thứ mấy), phút kế hoạch, task trọng tâm (mã task đọc từ cột `focus`; giai đoạn ghi nhiều hơn 6 task chỉ hiện số task; ⚠️ yếu là task dưới 65% theo heatmap; "đo được n/m" là số task đã đủ 10 câu), số câu lượt đầu làm được so với mức kỳ vọng của giai đoạn (theo tỷ lệ giờ kế hoạch), trạng thái 🟢 đã qua / 🟡 đang chạy / ℹ️ sắp tới. Câu làm trước ngày bắt đầu ôn không thuộc giai đoạn nào và được ghi chú riêng |
| **3 ngày tới** | Ba dòng kế hoạch tiếp theo |
| **Mốc sắp tới** | Mock 1–4, cổng G1 và G2 (kèm hạn đổi lịch miễn phí và phí), hạn khóa lịch thi, ngày dự phòng còn lại (gộp một dòng) và ngày thi, kèm số ngày còn lại |

### Gợi ý hôm nay và tác vụ Daily PMP

- **Ai viết:** tác vụ định kỳ "Daily PMP" (chạy buổi sáng). Nó chạy `report` và `dashboard`, đọc `report.json` (khóa `roadmap`, `heatmap`, `priorities`, `review_queue`, `errors`, `triggered_rules`), **review ROADMAP theo dashboard hiện tại** (giai đoạn đang chạy có kịp tiến độ không, task trọng tâm nào đang yếu, đề nào đến hạn, mốc nào sắp tới, 3 ngày tới có vừa việc không), rồi viết `out/suggestion.md` và chạy lại `dashboard`.
- **Mẫu file:** dòng đầu `date: YYYY-MM-DD`; sau đó các mục `## Tiêu đề` (ví dụ `## Hôm nay`, `## Review ROADMAP`), mỗi ý một dòng bắt đầu bằng `- `. File sai mẫu hoặc thiếu `date` bị bỏ qua.
- **Giới hạn:** tác vụ chỉ được ghi vào `out/`, không sửa `data/` hay `plan.csv`; điều chỉnh lộ trình chỉ được **đề xuất** trong mục "Review ROADMAP", chờ anh duyệt. Mọi chuỗi trong file đều được escape khi hiện ra dashboard (không tạo được bảng, liên kết hay HTML).

## 5. Tiến độ so với kế hoạch

| Khối | Đọc như thế nào |
| --- | --- |
| **Phút thi thử trong 7 ngày qua** | Mỗi dòng một ngày (7 ngày gần nhất, tính cả hôm nay): các bài test đã làm trong ngày và tổng phút. Tổng phút = tổng số phút của các bài test đó, lấy từ cột `minutes` của `sets.csv` (mỗi lượt làm đủ đề tính một lần). Bài test chưa có `minutes` hiện "chưa có phút" và **không** được tính là 0 phút |

Burndown 26 task và SPI đã hoãn (cần `study_log`): xem BACKLOG.md mục B7. Tiến độ số câu nằm ở ô "Câu lượt đầu" (mục 2) và cột "Câu lượt đầu" của các giai đoạn (mục 4).

## 6. Điểm mạnh, điểm yếu

| Khối | Nội dung |
| --- | --- |
| **Heatmap 26 task** | Độ chính xác trên 30 câu lượt đầu gần nhất của từng task. Mỗi task một dòng. `–` và "chưa đủ 10 câu" là chưa đủ dữ liệu. 🔴 là task dưới 65% |
| **Top điểm cần ôn** | 5 task nên xử lý trước, xếp theo điểm mất kỳ vọng = trọng số task × (100 − % đúng) ÷ 100. Trọng số task = trọng số domain ÷ số task trong domain |
| **Độ chính xác theo domain** | Ba dòng People, Process, Business Environment, mỗi dòng có số câu, số đúng và % đúng, tính trên mọi câu làm lần đầu (tổng số câu bằng số câu đã làm trong `questions.csv`). 🟠 "dưới ngưỡng" khi thấp hơn mức cảnh báo 70% |

Mã task theo quy ước dự án: `PE1`–`PE8` (People), `PR1`–`PR10` (Process), `BE1`–`BE8` (Business Environment). Domain và task của mỗi câu lấy từ `questions.csv` qua `question_ref`.

## 7. Ôn tập ngắt quãng

| Khối | Nội dung |
| --- | --- |
| **Làm lại cả đề (Spaced Repetition)** | Đề đến hạn, quá hạn, chưa bắt đầu hoặc đã mastered; điểm qua các lượt làm. Khoảng cách làm lại 3/7/14 ngày. Đề quá hạn trên 3 ngày sẽ có cảnh báo |
| **Câu hỏi qua các lượt làm lại** | Mỗi câu làm từ 2 lượt trở lên được xếp: `stable` (đúng ổn định), `learned` (từ sai sang đúng), `regressed` (từ đúng sang sai), `persistent` (sai hai lượt gần nhất) |

Lượt làm lại (`round` từ 2) **chỉ dùng cho phần này**, không tính vào RI hay độ chính xác, vì làm lại cùng đề thì điểm tăng một phần do nhớ đáp án. Thẻ Active Recall và hàng đợi "tự tin nhưng sai" đã hoãn (BACKLOG.md mục B3, B6).

## 8. Lưu ý khi đọc

- **Dữ liệu còn ít là bình thường lúc đầu.** Heatmap, tỷ lệ phân tích lỗi và các quy tắc R1, R2 dựa trên câu lẻ trong `attempts.csv`; task chưa đủ 10 câu hiện "chưa đủ dữ liệu".
- **Không quy đổi điểm giữa các nguồn đề.** Điểm LMS, Study Hall, PrepCast, TIA không so trực tiếp với nhau.
- **Không có con số nào là "điểm đỗ".** Mọi ngưỡng là kinh nghiệm, chỉnh được trong `config.json`, và nên hiệu chỉnh lại sau 2 bài mock đầu.
- **Quy tắc R1, R2, G1, G2** vẫn được tính mỗi lần chạy `report`; dashboard chỉ nêu các quy tắc đang kích hoạt ở khối "Hôm nay" của ROADMAP. Xem đầy đủ bằng `python pmp.py report`, hoặc nhắn Claude "check PMP" để nhận đề xuất kèm hạn chót. R3–R8 đã hoãn, R9 đã bỏ.
- **Đã chuyển sang BACKLOG.md:** mục "Thói quen và calibration", SPI, burndown 26 task, ô "Buffer còn lại", thẻ Active Recall, mục "Mock và sổ lỗi" (sổ lỗi vẫn tính trong `report`).
- Muốn đổi bố cục hoặc thêm bảng: sửa `pmp_dashboard.py`, giữ hàm `render(report)` thuần túy, thêm test trong `tests/test_pmp_dashboard.py`. Chuỗi lấy từ CSV phải đi qua `esc()` (hoặc nằm trong ô của `table()`, nơi `esc()` chạy tự động).
