# **Work Performance Data (Dữ liệu hiệu suất công việc): Số liệu thô thu thập được khi thực thi dự án.**

## **Main Knowledge**

### 1. Work Performance Data (WPD) là gì?

- **WPD** là những **số liệu, quan sát thô** thu thập trực tiếp khi team đang làm việc (trong quy trình *Direct and Manage Project Work*).
- **Ví dụ:** tiền đã chi hôm nay (AC), ngày bắt đầu/kết thúc thực tế của một việc, số lỗi QC phát hiện, % khối lượng đã làm, số story đã Done.

**Ba đặc điểm nhận diện WPD:**

| Đặc điểm | Ý nghĩa | Ví dụ |
|---|---|---|
| **Thô (raw)** | "Có sao ghi vậy", chưa tính toán, phân tích | "Hôm nay chi 12 triệu" |
| **Thu thập ở tầng thực thi** | Ghi ngay lúc làm việc | Kế toán ghi khi chi tiền |
| **Thiếu ngữ cảnh** | Đứng một mình thì **không biết tốt hay xấu** | 12 triệu là nhiều hay ít? Chưa so với kế hoạch thì chưa biết |

### 2. Luồng thông tin: Data → Information → Report

```
[WPD: dữ liệu thô] ➔ [So với Baseline trong các quy trình Control] ➔ [WPI: thông tin hiệu suất] ➔ [Monitor & Control Project Work] ➔ [WPR: báo cáo hiệu suất] ➔ [Quyết định]
```

| | **WPD** (Data) | **WPI** (Information) | **WPR** (Report) |
|---|---|---|---|
| **Là gì** | Số liệu thô | Dữ liệu đã **so với baseline**, có độ lệch và **dự báo** | WPI được **tổng hợp, trình bày** cho người ra quyết định |
| **Tạo ra ở đâu** | *Direct and Manage Project Work* | *Control Scope, Control Schedule, Control Costs, Control Quality...* | *Monitor and Control Project Work* |
| **Ví dụ** | "Chi 12 triệu" | "Vượt kế hoạch 2 triệu, CPI = 0,83" | Dashboard gửi Sponsor: chi phí vàng, tiến độ xanh, kèm đề xuất |

### 3. Mô hình DIKW: từ con số đến quyết định

- **DIKW** = **D**ata (Dữ liệu) → **I**nformation (Thông tin) → **K**nowledge (Tri thức) → **W**isdom (Trí tuệ).

```
       /  W - Wisdom  \        → Quyết định hành động đúng
      / K - Knowledge  \       → Hiểu TẠI SAO (nguyên nhân, bài học)
     / I - Information  \      → Đặt dữ liệu vào ngữ cảnh (so với kế hoạch)
    /    D - Data        \     → Con số thô
   ------------------------
```

| Tầng | Câu hỏi | Trong quản lý dự án |
|---|---|---|
| **Data** | Đã xảy ra gì? | **WPD** |
| **Information** | So với kế hoạch thì sao? | **WPI** (độ lệch, chỉ số, dự báo) |
| **Knowledge** | Vì sao lại như vậy? | Phân tích nguyên nhân gốc, **Lessons Learned** |
| **Wisdom** | Nên làm gì? | **Quyết định** của PM/Sponsor (dựa trên WPR), có thể dẫn đến Change Request |

### 4. Từ dữ liệu đến dự báo: phân tích xu hướng (Trend Analysis)

- WPI không chỉ cho biết **hiện tại lệch bao nhiêu**, mà còn cho biết **tương lai sẽ ra sao** nếu xu hướng tiếp tục.
- **Trend analysis:** nhìn dữ liệu qua **nhiều kỳ** (nhiều tuần, nhiều sprint) để thấy quy luật và **dự báo**.
  - Ví dụ: 5 sprint liên tiếp team chỉ xong 80% kế hoạch → dự báo phần còn lại sẽ mất thêm khoảng 25% thời gian.
- **Dự báo (Forecast)** thường gặp: **EAC** (dự kiến tổng chi phí khi xong), ngày hoàn thành dự kiến, xác suất đúng hạn.
- **Khi nào dùng?** Khi sponsor cần biết **nhanh** "dự án sẽ trễ bao lâu, ảnh hưởng kinh doanh ra sao" để quyết định (ví dụ go/no-go). Dữ liệu **đã có sẵn**, chỉ cần phân tích, không phải tổ chức họp hay xây mô hình mới.

### 5. Nên ghi gì vào WPD?

- Ghi **mọi sự kiện, số liệu** của dự án, **ngắn gọn** nhất có thể.
- **Gắn tag** cho từng bản ghi (Issue, Risk, Change, Quality...) để sau này lọc ra dùng cho đúng quy trình.
- Ghi **ngay khi xảy ra**, không đợi cuối tuần mới nhớ lại.

### 6. Configuration Management Plan (Kế hoạch quản lý cấu hình)

- Là **một phần của Project Management Plan**. Nó quy định **thông tin về các hạng mục dự án được ghi nhận và cập nhật thế nào**, để sản phẩm, tài liệu luôn **nhất quán** và **dùng được**.
- Nói đơn giản, kế hoạch trả lời: *"Trong hàng trăm tài liệu và phiên bản sinh ra mỗi ngày, **cái nào là bản đúng**, **lưu ở đâu**, **ai được xem, ai được sửa**?"*

#### 6.1. Kế hoạch trả lời những câu hỏi gì?

| Câu hỏi | Kế hoạch quy định | Ví dụ |
|---|---|---|
| **Theo dõi cái gì?** | Danh sách **Configuration Items** cần quản lý phiên bản | Bản vẽ, mã nguồn, kịch bản, hợp đồng, WPD |
| **Đặt tên, đánh số thế nào?** | Quy tắc đặt tên và **đánh số phiên bản** | `KichBan_v3_DaDuyet.docx`, git tag `v1.2.0` |
| **Lưu ở đâu?** | **Kho lưu trữ chung** và cách sắp thư mục | Google Drive dự án, Git repository, SharePoint |
| **Ai được truy cập?** | Quyền **xem / sửa / duyệt** cho từng nhóm | Team xem, Trưởng ban sửa, Sponsor duyệt |
| **Thay đổi thế nào?** | Hạng mục nào phải qua **kiểm soát thay đổi**, hạng mục nào team tự cập nhật | Bản vẽ đã duyệt phải qua CR; biên bản họp tự cập nhật |

#### 6.2. Ba hoạt động của quản lý cấu hình

1. **Configuration Identification (Nhận diện):** xác định **hạng mục nào cần quản lý**, đặt tên, đánh số.
2. **Configuration Status Accounting (Ghi nhận trạng thái):** ghi lại hạng mục đang ở **phiên bản nào**, đã duyệt chưa, thay đổi nào đang chờ.
3. **Configuration Verification & Audit (Xác minh):** kiểm tra sản phẩm thực tế có **khớp với tài liệu đã duyệt** không, thay đổi đã duyệt có được làm **đúng và đủ** không.

#### 6.3. Configuration Management KHÁC Change Management

| | **Change Management Plan** | **Configuration Management Plan** |
|---|---|---|
| **Câu hỏi chính** | "Có được phép thay đổi không? Ai duyệt?" | "Bản nào là bản đúng? Đã đổi những gì? Lưu ở đâu?" |
| **Đối tượng** | Quy trình đề xuất, phân tích, phê duyệt (CR → ICC → CCB) | Phiên bản của sản phẩm và tài liệu |
| **Ví dụ** | CCB duyệt thêm 1 ca sĩ khách mời | Kịch bản lên v3, bản v2 được lưu trữ, mọi người chỉ dùng v3 |

#### 6.4. Liên hệ với WPD

- Dự án sinh ra **rất nhiều WPD** mỗi ngày. Không có quy tắc **ghi gì, lưu ở đâu, ai được xem**, dữ liệu sẽ nằm rải rác trong tin nhắn, email, máy cá nhân, và **không bao giờ đến được** các quy trình kiểm soát.
- Configuration Management Plan biến WPD lộn xộn thành **hồ sơ hữu ích** (*useful records*): gắn tag, lưu đúng chỗ, **đúng người lấy được đúng dữ liệu**.
- **Kiểm soát truy cập phải cân bằng.** Mục tiêu là hồ sơ **dùng được**, không chỉ **an toàn**. Khóa quá chặt thì không ai dùng được.

#### 6.5. Tailoring: chặt đến đâu là vừa?

- **Dự án lớn, nhiều quy định** (xây dựng, y tế, hàng không): rất chặt, mọi phiên bản đều phải duyệt và lưu vết.
- **Dự án nhỏ hoặc Agile:** gọn nhẹ: **Git**, công cụ quản lý backlog, thư mục chia sẻ có quy tắc đặt tên.
- Đừng **tự giả định** vòng đời dự án (predictive hay agile) khi đề không nói. Chọn mức kiểm soát dựa trên **những gì đề cho biết**.

## **Bài học từ đề thi**

> **LMS Business Q3:** *Rủi ro chính trị bất ngờ buộc dự án phải đẩy nhanh. Sponsor cần ngay bức tranh về mức trễ dự kiến và ảnh hưởng kinh doanh để quyết định go/no-go.*

- **Đáp án đúng:** *Phân tích xu hướng từ dữ liệu hiệu suất để dự báo tác động lên tiến độ và nhận ra quy luật.* Nhanh, dựa trên dữ liệu có sẵn, trả lời đúng câu "sẽ trễ bao lâu".
- **Sai:** *"Workshop đánh giá rủi ro chính trị"* (trả lời câu "xử lý rủi ro thế nào", không phải "trễ bao lâu", và tốn thời gian); *"Phân tích nén tiến độ"* (là phương án khắc phục, chưa phải bức tranh dự báo); *"Mô hình kịch bản theo các khả năng pháp lý"* (xây mô hình mới, chậm hơn dùng dữ liệu có sẵn).

> **Configuration Management Plan:** *Dự án sinh ra lượng thông tin lớn, cần sắp xếp thành hồ sơ hữu ích: theo dõi loại thông tin nào, lưu ở đâu, ai được truy cập.*

- **Đáp án đúng:** kế hoạch quy định cách xử lý **Work Performance Data phát sinh trong quá trình thực thi**: đây là nguồn thông tin lớn nhất, và kế hoạch xử lý nó trả lời **cả 3 câu hỏi** của đề.

| Đáp án sai | Vì sao sai |
|---|---|
| Viết quy trình cho **mọi loại thông tin có thể có** | Quá tải, không thực tế |
| Kiểm soát truy cập **thật nghiêm ngặt** theo vòng đời predictive | Chỉ giải quyết 1/3 câu hỏi, tự giả định vòng đời, khóa chặt làm dữ liệu mất giá trị |
| Tập trung vào **email, điện thoại**, trao đổi không chính thức | Đi vào chi tiết lẻ, bỏ qua nguồn thông tin chính |

## **Additional**

### **Điều kiện phụ thuộc**

> [Baseline](./pmp_baseline.md) (WPD được so với baseline để tìm độ lệch)

Xem thêm: [Integrated Change Control](./pmp_icc.md) (thay đổi đã duyệt được ghi thành phiên bản mới qua quản lý cấu hình), [Agile Metrics](./pmp_agile-metrics.md) (velocity, burndown cũng là WPI trong Agile), [Change Request](./pmp_cr.md) (khi độ lệch vượt ngưỡng).

### **Ví dụ: "Đại nhạc hội Chào tân sinh viên", ngày thứ 5**

Cuối ngày, các ban báo về:
- **Kế toán:** *"Hôm nay chi **12 triệu**."*
- **Ban Kỹ thuật:** *"Xong **3/5** hạng mục khung sân khấu."*
- **QC:** *"**2 bóng LED** cháy khi cắm thử."*
- **Truyền thông:** *"Bài đăng đạt **1.500** lượt tương tác."*

| Tầng | Nội dung |
|---|---|
| **Data (WPD)** | "Chi 12 triệu hôm nay." Chưa biết tốt hay xấu. |
| **Information (WPI)** | Kế hoạch hôm nay chỉ chi 10 triệu → **CV = −2 triệu, CPI ≈ 0,83**. Xu hướng: 3 ngày liền đều vượt khoảng 15% → **dự báo** nếu không thay đổi, tổng chi sẽ khoảng 23 triệu thay vì 20 triệu. |
| **Knowledge** | Vì sao vượt? Trời mưa làm hỏng cuộn dây cáp cũ, phải mua gấp dây chống nước giá cao. |
| **Wisdom (quyết định)** | (1) Lập Change Request xin dùng **Contingency Reserve** bù 2 triệu. (2) Từ nay thuê thiết bị điện ngoài trời chuẩn chống nước IP65. (3) Ghi bài học vào **Lessons Learned Register**. |
| **Report (WPR)** | Dashboard gửi Thầy Bí thư: chi phí **vàng** (vượt 2 triệu, đã có phương án), tiến độ **xanh**. |

**Configuration Management Plan ở Nhạc hội:**

- **Sự cố:** Kịch bản được sửa 5 lần. Đêm tổng duyệt, MC cầm **v2**, Ban Âm thanh dùng **v4**, còn bản Thầy Bí thư đã duyệt là **v5**. MC giới thiệu tiết mục đã bị cắt, nhạc nền phát sai bài.
- **Nguyên nhân:** mỗi ban lưu một bản trên máy riêng hoặc trong tin nhắn, không ai biết bản nào đúng.
- **Cách sửa:**
  1. **Theo dõi gì:** kịch bản, bản vẽ sân khấu, danh sách khách mời, hợp đồng ca sĩ, nhật ký chi tiêu (WPD).
  2. **Đặt tên:** `KichBan_v5_DaDuyet_2010.docx`; bản cũ chuyển vào thư mục `LuuTru`, không xóa.
  3. **Lưu ở đâu:** một thư mục Google Drive chung duy nhất, không gửi file qua tin nhắn.
  4. **Ai truy cập:** các ban **xem**; chỉ Trưởng ban Nội dung **sửa**; Thầy Bí thư **duyệt** bản cuối.
  5. **Ghi nhận trạng thái:** đầu file có bảng phiên bản, ngày sửa, người sửa, nội dung, đã duyệt chưa.
  6. **Kiểm tra:** trước đêm diễn, PM đối chiếu kịch bản trong tay MC, Ban Âm thanh, Ban Ánh sáng với bản đã duyệt.

### **Liên hệ: tài liệu thực thi trong dự án phần mềm**

Trong dự án phần mềm, WPD và quản lý cấu hình xuất hiện dưới các dạng quen thuộc:

| Tài liệu | Vai trò | Thuộc về |
|---|---|---|
| `tasks.md`, backlog tool | Danh sách việc theo thứ tự phụ thuộc, đánh dấu khi xong | WPD (việc đã xong) |
| `CLAUDE.md` / `AGENTS.md` | Quy chuẩn code, lệnh build/test, quy định kiến trúc cho Dev và AI | Configuration Items (tài liệu cần quản lý phiên bản) |
| Test suite, tiêu chí Given/When/Then, DoD | Tiêu chuẩn nghiệm thu trước khi merge | Tiêu chí chất lượng |
| Database migrations, API contracts | Ghi lại thay đổi thực tế của schema, endpoint | Configuration Items |
| Issue Log, Change Log, Risk Register | Sự cố, thay đổi, rủi ro phát sinh trong lúc code | WPD đã gắn tag |
| Requirements Traceability Matrix | Trạng thái của từng yêu cầu ban đầu | WPI (so với phạm vi đã duyệt) |

### **Câu hỏi để bạn tự ôn**

1. Vì sao WPD đứng một mình thì "vô nghĩa"?
2. WPD, WPI và WPR khác nhau thế nào? Mỗi loại được tạo ra ở quy trình nào?
3. Trend analysis giúp gì cho Sponsor khi cần quyết định nhanh?
4. Configuration Management và Change Management khác nhau ở điểm nào?
5. Vì sao khóa dữ liệu quá chặt lại làm hồ sơ mất giá trị?
