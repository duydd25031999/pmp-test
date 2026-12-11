# DASHBOARD.md — Giải thích nội dung dashboard

Tài liệu này giải thích từng phần trên `out/dashboard.md`, file Markdown do `pmp_dashboard.py` sinh ra từ kết quả `report`. Logic và ngưỡng gốc nằm ở [CLAUDE.md](CLAUDE.md); tên bảng và trường dữ liệu nằm ở [DATABASE.md](DATABASE.md). Nếu có chỗ lệch, hai file đó quyết định. Những phần dashboard đã hoãn (thói quen, calibration, SPI, burndown, buffer, thẻ Active Recall) nằm ở [BACKLOG.md](BACKLOG.md).

## 1. Cách sinh và đọc dashboard

```powershell
python pmp.py dashboard --open
```

- Dashboard là **một file Markdown** (`out/dashboard.md`): mở bằng trình xem Markdown hoặc trình soạn thảo văn bản, không cần server, không tải gì từ mạng. `--open` mở bằng ứng dụng mặc định của file `.md`.
- Mỗi lần chạy lệnh, toàn bộ số liệu được **tính lại từ `data/`**. Nhập liệu xong thì chạy lại lệnh rồi mở lại file. Ngoài `data/`, lệnh đọc thêm `out/suggestion.md` (gợi ý hôm nay, mục 4) và các ô tích trong `out/dashboard.md` cũ (to-do, mục 5). Đó là lần duy nhất lệnh ghi vào `data/`: các ô `[x]` mới được lưu vào `data/todo.csv`.
- Ngưỡng và số đích lấy từ `config.json` qua `report`, không hard-code trong code sinh file.
- Chân trang ghi giờ tạo và số dòng của từng bảng dữ liệu, để biết file đang dựa trên dữ liệu nào.
- Không có biểu đồ vẽ: mọi biểu đồ cũ được thay bằng **bảng số liệu** (số và phần trăm, không có thanh khối hay đường xu hướng).
- **Tác vụ định kỳ "Daily PMP"** chạy mỗi sáng: sinh lại `report.json` và `dashboard.md`, đối chiếu ROADMAP với dashboard, viết `out/suggestion.md` rồi sinh lại dashboard để section "Gợi ý hôm nay" có nội dung (mục 4).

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
| Câu lượt đầu | `{số câu}/1000` và phần trăm so với mục tiêu 1.000 câu. Chỉ hiển thị một lần, ở đầu trang |

Ô "Buffer còn lại" và các ô SPI, Task đã chạm, Mock gần nhất đã bỏ (cần `study_log` hoặc bảng mock: xem BACKLOG.md). Các bài test trong `question-bank/` xem ở mục 3; các ngày dự phòng xem ở "Mốc sắp tới" (mục 5).

## 3. Các bài test trong question-bank

Bảng liệt kê các bài test (đề) đã đăng ký trong `sets.csv`. Mỗi dòng một bài test:

| Cột | Ý nghĩa |
| --- | --- |
| Bài test | Tên đề (cột `title` của `sets.csv`, ví dụ "LMS Domain People") |
| Số câu đúng/tổng số câu | Kết quả của **lần làm gần nhất** (lượt làm cả đề mới nhất), ví dụ `45/80`. `–` nghĩa là chưa làm lần nào |
| Ngày làm gần nhất | Ngày của lượt làm đó |
| Ngày dự định làm tiếp theo | Ngày hạn của lượt làm lại kế tiếp theo lịch Spaced Repetition. `–` là chưa có lịch, "đã đủ lượt" là đề đã đủ 3 lượt (`mastered`) và không còn lịch |

- **Thứ tự:** giảm dần theo ngày dự định làm tiếp theo, tức bài có hạn xa nhất ở trên cùng. Bài chưa có lịch nằm cuối bảng; các bài cùng ngày xếp theo tên.
- Lượt chỉ làm lại câu sai (`missed_only`) không được tính là "lần làm gần nhất" vì chấm trên ít câu hơn.
- Một bài mock là **một bài test** như các bài khác: nhập bằng `import-lms` (hoặc `sets add` + `review`), nên hiện ở bảng này.
- Bài test nào đến hạn hoặc trễ hạn thì xem ở mục 8 (Làm lại cả đề).

## 4. Gợi ý hôm nay

Section riêng, đứng ngay trước ROADMAP. Nội dung là lời gợi ý cho hôm nay do tác vụ định kỳ "Daily PMP" viết vào `out/suggestion.md`.

- **Khi nào hiện:** chỉ khi dòng đầu của file ghi đúng ngày hôm nay. File của ngày khác hiện "gợi ý gần nhất là của …, đã cũ"; chưa có file hoặc file sai mẫu hiện "chưa có gợi ý cho hôm nay".
- **Ai viết:** tác vụ Daily PMP chạy buổi sáng. Nó chạy `report` và `dashboard`, đọc `report.json` (khóa `roadmap` gồm cả `roadmap.todo`, rồi `heatmap`, `priorities`, `review_queue`, `errors`, `triggered_rules`), **review ROADMAP theo dashboard hiện tại** (giai đoạn đang chạy có kịp tiến độ không, task trọng tâm nào đang yếu, việc nào quá hạn, mốc nào sắp tới, 7 ngày tới có vừa việc không), rồi viết `out/suggestion.md` và chạy lại `dashboard`.
- **Mẫu file:** dòng đầu `date: YYYY-MM-DD`; sau đó các mục `## Tiêu đề` (ví dụ `## Hôm nay`, `## Review ROADMAP`), mỗi ý một dòng bắt đầu bằng `- `. File sai mẫu hoặc thiếu `date` bị bỏ qua.
- **Giới hạn:** tác vụ chỉ được ghi vào `out/` (và để lệnh `dashboard` lưu dấu tích vào `data/todo.csv`), không sửa `plan.csv`; điều chỉnh lộ trình chỉ được **đề xuất** trong mục "Review ROADMAP", chờ anh duyệt. Mọi chuỗi trong file đều được escape khi hiện ra dashboard (không tạo được bảng, liên kết hay HTML).

## 5. ROADMAP

Đối chiếu lộ trình 57 ngày trong `plan.csv` với số liệu hiện tại, và là **danh sách việc cần làm (to-do) có ô tích** của tuần hiện tại (thứ 7 đến thứ 6), kèm mục **Quá hạn**. Khóa `roadmap` trong `report.json` chứa toàn bộ số liệu (to-do ở `roadmap.todo`). Mục này chỉ tính từ dữ liệu và **không tự đổi kế hoạch**: đổi `plan.csv` vẫn phải do anh duyệt.

| Khối | Nội dung |
| --- | --- |
| **To-do** | Việc của **tuần hiện tại** (từ thứ 7 tuần trước đến thứ 6 tuần này, theo các tuần của `plan.csv`): milestone của tuần và các lần làm lại đề đến hạn hết tuần. Mỗi việc là một dòng `- [ ] …` để tích khi xong (xem bên dưới) |
| **Quá hạn** | Ba nhóm, mỗi mục kèm "trễ N ngày", trễ nhiều nhất trước: **mục tiêu các tuần trước chưa đạt** (milestone tuần đã qua mà chưa tích), **lịch làm lại đề quá hạn**, **ôn tag quá hạn** (liệt kê mọi tag quá hạn, không có ô tích vì kết quả ôn ghi vào `tag_reviews.csv`) |
| **Lưu ý từ số liệu** | Những điều không thuộc hai nguồn trên nên không có ô tích: ba task ưu tiên theo heatmap, quy tắc đang kích hoạt (R1, R2, G1, G2) |
| **Các giai đoạn** | 6 giai đoạn của `plan.csv`: ngày bắt đầu–kết thúc (D thứ mấy), số ngày ôn, số câu lượt đầu làm được so với mức kỳ vọng của giai đoạn (theo tỷ lệ số ngày ôn), trạng thái 🟢 đã qua / 🟡 đang chạy / ℹ️ sắp tới. Câu làm trước ngày bắt đầu ôn không thuộc giai đoạn nào và được ghi chú riêng |
| **Tiêu chí hoàn thành từng giai đoạn** | Mỗi giai đoạn P1–P5 một hay vài tiêu chí do anh đặt (`config.json`, `phase_goals`), mỗi dòng: tiêu chí, hiện có / cần, 🟢 đạt hoặc 🟡 chưa đạt (kèm phần còn thiếu như task chưa đủ dữ liệu, tag chưa ôn). P6 ghi "theo lịch". Câu mở đầu nói **giai đoạn theo tiêu chí** (đầu tiên chưa đạt đủ) và, nếu khác, giai đoạn theo lịch hôm nay. Khóa `roadmap.goal_phase` và `roadmap.phases[].goals` |
| **Mốc sắp tới** | Mock 1–4, cổng G1 và G2 (kèm hạn đổi lịch miễn phí và phí), hạn khóa lịch thi, ngày dự phòng còn lại (gộp một dòng) và ngày thi, kèm số ngày còn lại |
| **Timeline toàn bộ kế hoạch** | Một bảng cho **toàn bộ 57 ngày của `plan.csv`** chia theo tuần (8 tuần, mỗi tuần một milestone ở ngày đầu tuần, kèm giai đoạn, các mốc trong tuần như Mock k, G1, G2, dự phòng, hạn khóa lịch thi, và trạng thái đã qua / đang chạy / sắp tới), cuối cùng là dòng ghi ngày nghỉ hẳn và ngày thi. Bảng "Từng ngày" đã bỏ (dữ liệu từng ngày vẫn có trong `report.json`). Tuần là khối 7 ngày tính từ ngày đầu của `plan.csv`; ngày lẻ cuối (57 = 8 × 7 + 1) gộp vào tuần cuối. Khóa `roadmap.timeline` trong `report.json` |

Hai bảng "Hôm nay" và "3 ngày tới" của bản cũ đã bỏ vì to-do đã gồm các việc đó.

### To-do: nguồn việc và cách đọc

- **Từ `plan.csv`:** mỗi **tuần** có một việc là milestone của tuần, ví dụ `Tuần 2 (D8–D14, 28/11–04/12): hoàn thành P2: …`. Không còn việc từng ngày.
- **Từ `review_schedule.csv`:** mỗi lượt làm lại đề đang `pending` (hoặc `done`) là một việc, ví dụ `Làm lại đề domain-process lượt 2 · khoảng 120 phút` (phút lấy từ `sets.minutes`).
- **Khoảng thời gian:** tuần hiện tại của `plan.csv`, từ thứ 7 đến thứ 6 (tuần cuối 09/01–16/01 dài 8 ngày). Ngoài các tuần của kế hoạch thì không có việc của tuần.
- **Quá hạn:** nằm ở mục **Quá hạn** riêng ngay dưới To-do: milestone của tuần đã qua mà chưa tích (tính trễ từ thứ 6 cuối tuần đó), lần làm lại đề quá hạn chưa xong, và mọi tag quá hạn ôn, kèm "trễ N ngày". Việc quá hạn cứ hiện đến khi xong; tuần đầu dùng dashboard thì milestone Tuần 1 ở đây cho đến khi anh tích.
- **Thứ tự:** trong To-do, milestone của tuần trước, rồi các lần làm lại đề theo ngày đến hạn. Dòng đầu cho biết tuần này còn bao nhiêu việc chưa xong và đã xong bao nhiêu; dòng đầu của mục Quá hạn đếm số mục tiêu tuần, số lần làm lại đề và số tag quá hạn.
- **Việc xong rồi thì sao:** việc đã xong của tuần đã qua (hoặc đã quá hạn rồi xong) biến mất khỏi danh sách; việc đã xong của tuần hiện tại vẫn hiện, có dấu `[x]`.

### To-do: cách tích khi xong

1. Mở `out/dashboard.md` bằng trình soạn thảo (hoặc trình xem cho phép bấm vào ô), đổi `[ ]` thành `[x]` ở dòng việc đã làm. Đừng xóa phần `<!--todo:…-->` cuối dòng: đó là khóa để nhớ dấu tích (không hiện khi xem dạng đã dựng).
2. Chạy `python pmp.py dashboard`. Lệnh đọc các dấu tích mới, lưu vào `data/todo.csv`, rồi sinh lại file (dòng đã tích vẫn là `[x]`). Bỏ tích thì đổi `[x]` về `[ ]` và chạy lại.
3. **Làm lại đề thì không cần tích tay:** khi anh ghi lượt bằng `import-lms` hoặc `review`, lịch chuyển sang `done` và dòng đó tự hiện `[x]`.

Chưa chạy lại `dashboard` thì dấu tích chỉ nằm trong file đang mở; `report` vẫn thấy chúng (chỉ trong bộ nhớ) nhưng không lưu.

## 6. Tiến độ so với kế hoạch

| Khối | Đọc như thế nào |
| --- | --- |
| **Phút thi thử trong 7 ngày qua** | Mỗi dòng một ngày (7 ngày gần nhất, tính cả hôm nay): các bài test đã làm trong ngày và tổng phút. Tổng phút = tổng số phút của các bài test đó, lấy từ cột `minutes` của `sets.csv` (mỗi lượt làm đủ đề tính một lần). Bài test chưa có `minutes` hiện "chưa có phút" và **không** được tính là 0 phút |

Burndown 26 task và SPI đã hoãn (cần `study_log`): xem BACKLOG.md mục B7. Tiến độ số câu nằm ở ô "Câu lượt đầu" (mục 2) và cột "Câu lượt đầu" của các giai đoạn (mục 5).

## 7. Điểm mạnh, điểm yếu

| Khối | Nội dung |
| --- | --- |
| **Heatmap 26 task** | Độ chính xác trên 30 câu lượt đầu gần nhất của từng task. Mỗi task một dòng. `–` và "chưa đủ 10 câu" là chưa đủ dữ liệu. 🔴 là task dưới 65% |
| **Top điểm cần ôn** | 5 task nên xử lý trước, xếp theo điểm mất kỳ vọng = trọng số task × (100 − % đúng) ÷ 100. Trọng số task = trọng số domain ÷ số task trong domain |
| **Độ chính xác theo domain** | Ba dòng People, Process, Business Environment, mỗi dòng có số câu, số đúng và % đúng, tính trên mọi câu làm lần đầu (tổng số câu bằng số câu đã làm trong `questions.csv`). 🟠 "dưới ngưỡng" khi thấp hơn mức cảnh báo 70% |

Mã task theo quy ước dự án: `PE1`–`PE8` (People), `PR1`–`PR10` (Process), `BE1`–`BE8` (Business Environment). Domain và task của mỗi câu lấy từ `questions.csv` qua `question_ref`.

## 7b. Thống kê lỗi sai

Đứng ngay sau "Điểm mạnh, điểm yếu". Đọc từ các lượt sai (`correct = 0`) có `trap_type` trong `attempts.csv`, qua khóa `errors` của `report`. Chưa lượt sai nào có nguyên nhân thì cả mục chỉ hiện một dòng nói rõ lý do.

| Khối | Nội dung |
| --- | --- |
| **Theo nguyên nhân (trap_type)** | Đủ năm mã R1–R5 (mã bằng 0 vẫn hiện). Một lượt sai có thể mang nhiều mã nên tổng các dòng có thể lớn hơn số lượt; % là tỷ lệ trên số lượt đã phân loại |
| **Ba nhóm nguyên nhân** | Hiểu đề (R1+R2) cần luyện đọc đề, Kiến thức (R3) cần học lại theo Tag, Từ khóa (R4+R5) cần luyện nhận diện từ khóa gây nhiễu |
| **Theo bài test** | Mỗi bài test một dòng: số lượt sai đã phân loại và số lượt theo từng mã R1–R5 (khóa `errors.by_set`) |
| **Theo domain** | Số lượt sai đã phân loại của People, Process, Business Environment |
| **Task sai nhiều nhất** | Top 5 task theo số lượt sai đã phân loại |

Dòng chú thích đầu mục cho biết tỷ lệ lượt sai lần đầu đã ghi nguyên nhân. Dòng ⚠️ cuối mục (nếu có) báo lượt chưa có `why_best` hoặc lượt R4/R5 chưa có `key_phrase`. Mục này chưa có ngưỡng cảnh báo.

## 8. Ôn tập ngắt quãng

| Khối | Nội dung |
| --- | --- |
| **Làm lại cả đề (Spaced Repetition)** | Đề đến hạn, quá hạn, chưa bắt đầu hoặc đã đủ lượt; điểm qua các lượt làm. Chỉ 3 lượt: lượt 2 cách lượt 1 ít nhất 7 ngày, lượt 3 cách lượt 2 ít nhất 14 ngày. Đề quá hạn trên 3 ngày sẽ có cảnh báo |
| **Câu hỏi qua các lượt làm lại** | Mỗi câu làm từ 2 lượt trở lên được xếp: `stable` (đúng ổn định), `learned` (từ sai sang đúng), `regressed` (từ đúng sang sai), `persistent` (sai hai lượt gần nhất) |

Lượt làm lại (`round` từ 2) **chỉ dùng cho phần này**, không tính vào RI hay độ chính xác, vì làm lại cùng đề thì điểm tăng một phần do nhớ đáp án. Thẻ Active Recall và hàng đợi "tự tin nhưng sai" đã hoãn (BACKLOG.md mục B3, B6).

## 8b. Ôn kiến thức (tag)

Nằm ngay sau "Ôn tập ngắt quãng". Nguồn: `data/tags.csv` (danh mục) và `data/tag_reviews.csv` (nhật ký học/ôn, DATABASE.md mục 4.18–4.19); mỗi tag học 3 lần (lần 2 cách lần 1 ít nhất 7 ngày, lần 3 cách lần 2 ít nhất 14 ngày, `tag_review_gaps_days`); cột "Ôn lần" là lần sắp ôn.

| Khối | Nội dung |
| --- | --- |
| **Ba ô số** | Đã học `x/45`; số tag đến hạn ôn hôm nay (⚠️ khi có tag quá hạn); số lần ôn trong 7 ngày qua |
| **Ôn hôm nay** | Tối đa `tag_daily_max` (10) tag đến hạn, quá hạn lâu nhất trước, hòa thì tag hay sai hơn trước. Cột *Sai/câu* là số câu lượt đầu anh sai trên số câu làm của tag đó (nối qua cột `qtags`). 🟡 quá hạn ≤7 ngày, 🟠 quá hạn hơn 7 ngày |
| **Chưa học: nên học trước** | 5 tag chưa học có nhiều câu sai lượt đầu nhất |
| **Hay quên** | Tag đã chấm "quên" từ 2 lần (chỉ hiện khi có): nên đọc lại bài học, không chỉ ôn nhanh |

Dashboard **chỉ hiển thị**; ôn và chấm bằng `python pmp.py tags quiz` (hoặc `tags review`). Sau một đợt nghỉ dài, mọi tag đã học cùng ngày sẽ cùng quá hạn; đó là bình thường, mỗi ngày làm 10 tag là hết dần.

## 9. Lưu ý khi đọc

- **Dữ liệu còn ít là bình thường lúc đầu.** Heatmap, tỷ lệ phân tích lỗi và các quy tắc R1, R2 dựa trên câu lẻ trong `attempts.csv`; task chưa đủ 10 câu hiện "chưa đủ dữ liệu".
- **Không quy đổi điểm giữa các nguồn đề.** Điểm LMS, Study Hall, PrepCast, TIA không so trực tiếp với nhau.
- **Không có con số nào là "điểm đỗ".** Mọi ngưỡng là kinh nghiệm, chỉnh được trong `config.json`, và nên hiệu chỉnh lại sau 2 bài mock đầu.
- **Quy tắc R1, R2, G1, G2** vẫn được tính mỗi lần chạy `report`; dashboard chỉ nêu các quy tắc đang kích hoạt ở khối "Lưu ý từ số liệu" của ROADMAP. Xem đầy đủ bằng `python pmp.py report`, hoặc nhắn Claude "check PMP" để nhận đề xuất kèm hạn chót. R3–R8 đã hoãn, R9 đã bỏ.
- **Đã chuyển sang BACKLOG.md:** mục "Thói quen và calibration", SPI, burndown 26 task, ô "Buffer còn lại", thẻ Active Recall, mục "Mock và sổ lỗi" (nguyên nhân sai R1–R5 nay hiện ở mục "Thống kê lỗi sai", xem 7b; dữ liệu đọc từ các cột `trap_type`, `key_phrase`, `why_best` của `attempts.csv`; dòng "Câu lỗi cần làm lại D+2, D+7" đã bỏ cùng lệnh `retest`).
- Muốn đổi bố cục hoặc thêm bảng: sửa `pmp_dashboard.py`, giữ hàm `render(report)` thuần túy, thêm test trong `tests/test_pmp_dashboard.py`. Chuỗi lấy từ CSV phải đi qua `esc()` (hoặc nằm trong ô của `table()`, nơi `esc()` chạy tự động).
