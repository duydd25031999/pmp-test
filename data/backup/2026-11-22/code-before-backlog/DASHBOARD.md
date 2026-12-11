# DASHBOARD.md — Giải thích nội dung dashboard

Tài liệu này giải thích từng phần trên `out/dashboard.md`, file Markdown do `pmp_dashboard.py` sinh ra từ kết quả `report`. Logic và ngưỡng gốc nằm ở [CLAUDE.md](CLAUDE.md); tên bảng và trường dữ liệu nằm ở [DATABASE.md](DATABASE.md). Nếu có chỗ lệch, hai file đó quyết định.

## 1. Cách sinh và đọc dashboard

```powershell
python pmp.py dashboard --open
```

- Dashboard là **một file Markdown** (`out/dashboard.md`): mở bằng trình xem Markdown hoặc trình soạn thảo văn bản, không cần server, không tải gì từ mạng. `--open` mở bằng ứng dụng mặc định của file `.md`.
- Mỗi lần chạy lệnh, toàn bộ số liệu được **tính lại từ `data/`**. Nhập liệu xong thì chạy lại lệnh rồi mở lại file.
- Ngưỡng và số đích lấy từ `config.json` qua `report`, không hard-code trong code sinh file.
- Chân trang ghi giờ tạo và số dòng của từng bảng dữ liệu, để biết file đang dựa trên dữ liệu nào.
- Không có biểu đồ vẽ: mọi biểu đồ cũ được thay bằng **bảng số liệu** (số và phần trăm, không có thanh khối hay đường xu hướng).

### Quy ước hiển thị chung

| Thành phần | Ý nghĩa |
| --- | --- |
| 🟢 🟡 🟠 🔴 ℹ️ | Trạng thái: tốt, cần để ý, cảnh báo, nghiêm trọng, thông tin. Luôn đi kèm chữ, không bao giờ chỉ có biểu tượng |
| ⚠️ trước một con số | Chỉ số đó đang vượt ngưỡng cảnh báo |
| Dấu `–`, dòng chữ nghiêng "chưa đủ dữ liệu" | Chưa đủ dữ liệu để tính. Dashboard không bịa số, không chia cho 0 |

## 2. Phần đầu trang: Readiness Index và 3 ô số

### Readiness Index (RI)

Hiển thị dạng **`{điểm hiện tại}/75%`**, ví dụ `51/75%`: điểm hiện tại trên ngưỡng đèn xanh. Số 75 lấy từ `config.json` (`rules.ri_green_min`), đổi ngưỡng thì số này đổi theo.

- **Cách tính:** lấy 150 câu làm lần đầu gần nhất, tính độ chính xác từng domain, rồi nhân trọng số ECO: People 0,33 · Process 0,41 · Business Environment 0,26. Mỗi domain cần tối thiểu 10 câu.
- **Khi chưa đủ câu lẻ:** RI tạm tính từ bài mock gần nhất và có ghi chú. Chưa có mock thì hiện "chưa đủ dữ liệu".
- **Đèn:** xanh từ 75% trở lên, vàng từ 65% đến dưới 75%, đỏ dưới 65%.
- **Đi kèm:** thay đổi RI so với 7 ngày trước, và domain thấp nhất so với mức sàn 70%.
- Đây là ngưỡng kinh nghiệm, **không phải điểm đỗ**. PMI không công bố điểm đỗ.

### Ba ô số

| Ô | Ý nghĩa |
| --- | --- |
| Còn đến kỳ thi | Số ngày đến ngày thi trong `config.json` (hiện giả định 18/01/2027), kèm ngày thứ mấy trong 57 ngày ôn và giai đoạn |
| Câu lượt đầu | `{số câu}/1200` và phần trăm so với mục tiêu 1.200 câu. Chỉ hiển thị một lần, ở đầu trang |
| Buffer còn lại | Số ngày dự phòng chưa dùng. Cảnh báo ⚠️ khi còn 2 hoặc ít hơn mà chưa tới D42 |

Các ô SPI, Task đã chạm và Mock gần nhất đã bỏ khỏi dashboard (SPI và task đã chạm vẫn tính trong `report` và vẫn là điều kiện của quy tắc R3). Các bài test trong `question-bank/` xem ở mục 3.

## 3. Các bài test trong question-bank

Bảng liệt kê các bài test (đề) đã đăng ký trong `sets.csv`, thay cho ô "Mock gần nhất". Mỗi dòng một bài test:

| Cột | Ý nghĩa |
| --- | --- |
| Bài test | Tên đề (cột `title` của `sets.csv`, ví dụ "LMS Domain People") |
| Số câu đúng/tổng số câu | Kết quả của **lần làm gần nhất** (lượt làm cả đề mới nhất), ví dụ `45/80`. `–` nghĩa là chưa làm lần nào |
| Ngày làm gần nhất | Ngày của lượt làm đó |
| Ngày dự định làm tiếp theo | Ngày hạn của lượt làm lại kế tiếp theo lịch Spaced Repetition. `–` là chưa có lịch, "đã thuộc" là đề đã `mastered` và không còn lịch |

- **Thứ tự:** giảm dần theo ngày dự định làm tiếp theo, tức bài có hạn xa nhất ở trên cùng. Bài chưa có lịch nằm cuối bảng; các bài cùng ngày xếp theo tên.
- Lượt chỉ làm lại câu sai (`missed_only`) không được tính là "lần làm gần nhất" vì chấm trên ít câu hơn.
- Bài test nào đến hạn hoặc trễ hạn thì xem ở mục 6 (Làm lại cả đề).

## 4. Tiến độ so với kế hoạch

| Khối | Đọc như thế nào |
| --- | --- |
| **Burndown 26 task** | Số task chưa được chạm: số đầu kỳ so với số hiện tại, cho cả kế hoạch và thực tế. Thực tế cao hơn kế hoạch nghĩa là đang chậm |
| **Phút thi thử trong 7 ngày qua** | Mỗi dòng một ngày (7 ngày gần nhất, tính cả hôm nay): các bài test đã làm trong ngày và tổng phút. Tổng phút = tổng số phút của các bài test đó, lấy từ cột `minutes` của `sets.csv` (mỗi lượt làm đủ đề tính một lần). Bài test chưa có `minutes` hiện "chưa có phút" và **không** được tính là 0 phút |

Trước ngày bắt đầu ôn (21/11/2026), burndown hiện thông báo "chưa đến ngày bắt đầu" thay vì số liệu.

## 5. Điểm mạnh, điểm yếu

| Khối | Nội dung |
| --- | --- |
| **Heatmap 26 task** | Độ chính xác trên 30 câu lượt đầu gần nhất của từng task. Mỗi task một dòng. `–` và "chưa đủ 10 câu" là chưa đủ dữ liệu. 🔴 là task dưới 65% |
| **Top điểm cần ôn** | 5 task nên xử lý trước, xếp theo điểm mất kỳ vọng = trọng số task × (100 − % đúng) ÷ 100. Trọng số task = trọng số domain ÷ số task trong domain |
| **Độ chính xác theo domain** | Ba dòng People, Process, Business Environment, mỗi dòng có số câu, số đúng và % đúng, tính trên mọi câu làm lần đầu (tổng số câu bằng số câu đã làm trong `questions.csv`). 🟠 "dưới ngưỡng" khi thấp hơn mức cảnh báo 70% |

Mã task theo quy ước dự án: `PE1`–`PE8` (People), `PR1`–`PR10` (Process), `BE1`–`BE8` (Business Environment).

## 6. Ôn tập ngắt quãng và Active Recall

| Khối | Nội dung |
| --- | --- |
| **Làm lại cả đề (Spaced Repetition)** | Đề đến hạn, quá hạn, chưa bắt đầu hoặc đã mastered; điểm qua các lượt làm. Khoảng cách làm lại 3/7/14 ngày. Đề quá hạn trên 3 ngày sẽ có cảnh báo |
| **Thẻ Active Recall** | Thẻ đến hạn và quá hạn, true retention. Nhớ đúng thì lên hộp Leitner, quên thì về hộp 1. Retention dưới 80% là cảnh báo |
| **Câu hỏi qua các lượt làm lại** | Mỗi câu làm từ 2 lượt trở lên được xếp: `stable` (đúng ổn định), `learned` (từ sai sang đúng), `regressed` (từ đúng sang sai), `persistent` (sai hai lượt gần nhất). Câu `persistent` chưa có thẻ được liệt kê riêng |
| **Tự tin nhưng sai: cần làm lại** | Câu sai lượt đầu mà mức tự tin từ 4 trở lên. Cần làm lại ở D+2 và D+7 |

Lượt làm lại (`round` từ 2) **chỉ dùng cho phần này**, không tính vào RI hay độ chính xác, vì làm lại cùng đề thì điểm tăng một phần do nhớ đáp án.

## 7. Thói quen và calibration

| Khối | Nội dung |
| --- | --- |
| **Thói quen học và sức khỏe** | Tỷ lệ học chủ động trong 7 ngày và theo tuần (chủ động gồm questions, anki, error_review, mock; đọc và xem video là thụ động). Từ tuần 3 mà dưới 60% là cảnh báo. Ngoài ra có streak ngày học liên tiếp, giấc ngủ, mức mệt, tải công việc và số ngày mệt liên tiếp |
| **Calibration: có biết mình sai không** | So mức tự tin với kết quả thật trên 150 câu lượt đầu. Cột "Tự tin (kỳ vọng)" và "Thực tế đúng" nên gần bằng nhau; thực tế thấp hơn kỳ vọng nghĩa là tự tin quá mức |

Các chỉ số calibration:
- **Ma trận tự tin × đúng/sai:** nhóm "tự tin – sai" trên 10% là đáng lo.
- **Bias:** tự tin trung bình trừ tỷ lệ đúng, đơn vị điểm %. Trên +10 điểm % là tự tin quá mức.
- **Brier score:** trung bình (xác suất − kết quả)². Càng thấp càng tốt.
- **Nhóm `recall_pre`:** so % đúng giữa câu có tự nêu đáp án trước và không, để biết thói quen đó có giúp không.

## 8. Lưu ý khi đọc

- **Dữ liệu còn ít là bình thường lúc đầu.** Heatmap, calibration, tỷ lệ phân tích lỗi và các quy tắc R1, R2, R9 dựa trên câu lẻ cần `attempts.csv`, mà lệnh `import` chưa làm. Trong lúc đó RI tạm dựa vào bài mock.
- **R8 chưa xét được:** `mocks.csv` chỉ có giây/câu theo phần, chưa có % đúng theo phần.
- **Không quy đổi điểm giữa các nguồn đề.** Điểm Study Hall, PrepCast, TIA không so trực tiếp với nhau.
- **Không có con số nào là "điểm đỗ".** Mọi ngưỡng là kinh nghiệm, chỉnh được trong `config.json`, và nên hiệu chỉnh lại sau 2 mock đầu.
- **Mục "Việc cần quyết hôm nay" đã bỏ khỏi dashboard** (danh sách quy tắc R1–R9, G1, G2 đang kích hoạt và đếm ngược cổng G1/G2). Quy tắc vẫn được tính mỗi lần chạy `report`: xem bằng `python pmp.py report`, hoặc nhắn Claude "check PMP" để nhận đề xuất kèm hạn chót.
- Muốn đổi bố cục hoặc thêm bảng: sửa `pmp_dashboard.py`, giữ hàm `render(report)` thuần túy, thêm test trong `tests/test_pmp_dashboard.py`. Chuỗi lấy từ CSV phải đi qua `esc()` (hoặc nằm trong ô của `table()`, nơi `esc()` chạy tự động).
