# **Product Backlog & Scrum Artifacts (Hậu cần sản phẩm & Hiện vật Scrum):** Product Backlog (cam kết: Product Goal), Sprint Backlog (cam kết: Sprint Goal), Increment (cam kết: Definition of Done).

## **Main Knowledge**

### 1. Artifact là gì?

- **Artifact (hiện vật)** trong Scrum là những thứ giúp **mọi người cùng nhìn thấy** công việc và giá trị: cần làm gì, đang làm gì, đã làm xong gì.
- Scrum có **3 artifact**, mỗi artifact đi kèm **một cam kết (commitment)** để giữ cho nó có ý nghĩa:

| Artifact | Là gì | Cam kết | Ai sở hữu |
|---|---|---|---|
| **Product Backlog** | Danh sách **mọi thứ** sản phẩm có thể cần, **đã xếp thứ tự** | **Product Goal** (mục tiêu dài hạn của sản phẩm) | **Product Owner** |
| **Sprint Backlog** | Những hạng mục được chọn cho Sprint này + kế hoạch làm | **Sprint Goal** (mục tiêu của Sprint) | **Developers** |
| **Increment** | Phần sản phẩm **đã làm xong, dùng được** | **Definition of Done** (tiêu chuẩn "xong") | Cả Scrum Team |

**Cách nhớ bằng ví dụ quán ăn:**
- **Product Backlog** = thực đơn mà chủ quán **muốn có** trong tương lai, món nào bán chạy xếp lên đầu.
- **Sprint Backlog** = món bếp **sẽ nấu trong ca hôm nay**.
- **Increment** = món **đã nấu xong, đạt chuẩn**, mang ra cho khách được.

### 2. Product Backlog

#### 2.1. Product Owner là người sở hữu và xếp thứ tự

- **Chỉ Product Owner** có quyền quyết định **thứ tự** của Product Backlog. Người khác (PM, stakeholder, team) có thể **đề xuất**, nhưng PO quyết định.
- Vì vậy khi có **yêu cầu mới** (từ khách hàng, cơ quan quản lý, rủi ro mới), PM/Scrum Master **mang thông tin đến PO**, PO đưa vào backlog và xếp ưu tiên.
- Trong Agile, thay đổi phạm vi thường **không cần CCB**: PO cập nhật và xếp lại Product Backlog (xem [ICC](./pmp_icc.md), mục Bẫy thường gặp).

#### 2.2. Tiêu chuẩn DEEP cho một Product Backlog khỏe

| Chữ | Ý nghĩa | Ví dụ |
|---|---|---|
| **D**etailed appropriately | **Chi tiết vừa đủ**: hạng mục sắp làm thì chi tiết, việc xa thì còn sơ lược | Story "Đặt món trước" đã có tiêu chí nghiệm thu; Epic "Tích điểm thành viên" còn để chung chung |
| **E**stimated | Đã được **ước lượng** (Story Points) | "Đặt món trước = 5 điểm" |
| **E**mergent | **Liên tục thay đổi** theo phản hồi và thị trường | Sau Sprint Review, thêm story "Thông báo món sắp hết" |
| **P**rioritized | Đã **xếp thứ tự** ưu tiên | Đặt món > Thanh toán online > Tích điểm |

#### 2.3. Hình kim tự tháp chi tiết

```
     ▲ Đỉnh backlog: nhỏ, rõ, đủ chi tiết, sẵn sàng làm ngay (đạt Definition of Ready)
    ███
   █████     Giữa: story vừa, đang làm rõ dần
  ███████
 █████████   Đáy: Epic lớn, mơ hồ (chưa cần chi tiết, tránh lãng phí công phân tích)
```

#### 2.4. Refinement (Làm mịn backlog)

- Là hoạt động **liên tục** giữa PO và Developers (Scrum Master hỗ trợ): chia nhỏ Epic, thêm tiêu chí nghiệm thu, ước lượng.
- Thường dùng **không quá 10%** năng lực của Developers trong Sprint.

### 3. Sprint Backlog

- Gồm **3 phần:** **Sprint Goal** (vì sao làm Sprint này), **các hạng mục đã chọn** từ Product Backlog (làm gì), và **kế hoạch thực hiện** (làm thế nào).
- **Developers sở hữu** Sprint Backlog và cập nhật nó hằng ngày (ví dụ trong Daily Scrum).
- **Sprint Goal được bảo vệ:** yêu cầu mới thường **không chèn vào giữa Sprint** nếu làm lệch Sprint Goal; PO đưa vào Product Backlog cho Sprint sau.

### 4. Increment và Definition of Done

- **Increment** là phần sản phẩm **đã hoàn thành, cộng dồn với các Increment trước**, và **dùng được**.
- Một hạng mục chỉ được tính là Increment khi đạt **Definition of Done (DoD)**: checklist chung của cả team (ví dụ: code review xong, có test, đã mã hóa dữ liệu cá nhân, đã qua quét bảo mật).
- **Yêu cầu tuân thủ** nên được đưa vào DoD để không tính năng nào "xong" mà vẫn vi phạm (xem [Compliance](./pmp_compliance.md), mục 3).
- Hạng mục chưa đạt DoD → **không được demo, không được tính velocity**, quay về Product Backlog.

### 5. MVP và backlog

- **MVP (Minimum Viable Product)** là phiên bản **nhỏ nhất** đủ để đem ra thị trường và học hỏi từ phản hồi.
- MVP được định nghĩa từ các hạng mục ưu tiên cao nhất trong Product Backlog. Khi phát sinh **yêu cầu bắt buộc** (ví dụ cơ quan quản lý yêu cầu nộp prototype), PO đưa hạng mục đó vào backlog với ưu tiên phù hợp, **không phải PM tự định nghĩa lại MVP**.

## **Bài học từ đề thi**

> **LMS Business Q46:** *Ngành có quản lý nhà nước, yêu cầu được ưu tiên trong backlog, MVP đã được xác định. Cơ quan quản lý yêu cầu nộp prototype trước khi ra mắt, prototype không có trong MVP.*

- **Đáp án đúng:** *Trao đổi với Product Owner để ưu tiên các hoạt động tuân thủ trong backlog, nhằm nộp prototype.*
- **Sai:**
  - *"PM tự xác định yêu cầu, tự ưu tiên trong backlog và giao việc cho từng người"*: lấn quyền PO (sắp xếp backlog) và đi ngược nguyên tắc tự tổ chức (team tự chọn việc).
  - *"Tạo MVP mới chứa prototype"*: định nghĩa lại MVP cũng là việc của PO.
  - *"Lùi ngày ra mắt"*: chưa cần, vì có thể ưu tiên lại backlog.
- **Mẹo:** trong câu hỏi Agile, đáp án có PM **tự xếp backlog** hoặc **tự giao task** gần như luôn sai.

## **Additional**

### **Điều kiện phụ thuộc**

> [User Stories & INVEST](./pmp_scope-creep.md) (story là đơn vị của backlog), [Agile Estimation & Prioritization](./pmp_agile-estimation.md) (ước lượng, xếp ưu tiên), [Agile Quality](./pmp_agile-quality.md) (DoR, DoD)

Xem thêm: [Agile Metrics](./pmp_agile-metrics.md) (velocity chỉ tính hạng mục đạt DoD), [Uncertainty & Agile Risk](./pmp_uncertainty.md) (Risk-Adjusted Backlog).

### **Ví dụ: app đặt món căng-tin**

**Product Goal:** *"Sinh viên lấy được đồ ăn trưa mà không phải xếp hàng quá 5 phút."*

| Thứ tự | Hạng mục Product Backlog | Mức chi tiết |
|---|---|---|
| 1 | Xem thực đơn hôm nay | Rõ, có tiêu chí nghiệm thu, 3 điểm |
| 2 | Đặt món trước, chọn giờ lấy | Rõ, 5 điểm |
| 3 | Thanh toán online | Đang làm rõ, 8 điểm |
| 4 | Thông báo khi món sẵn sàng | Sơ lược |
| 5 | Tích điểm thành viên (Epic) | Rất sơ lược |

**Sprint 1:**
- **Sprint Goal:** *"Sinh viên xem được thực đơn và đặt món trước."*
- **Sprint Backlog:** hạng mục 1 + 2, cùng các task: thiết kế màn hình, API thực đơn, test.
- **DoD:** code review xong, có test tự động, chạy được trên Android và iOS, không lưu mật khẩu dạng thô.
- **Increment cuối Sprint:** sinh viên xem thực đơn và đặt món được. Thanh toán vẫn bằng tiền mặt.

Giữa Sprint 1, Ban Giám hiệu yêu cầu thêm "hiển thị calo món ăn". Scrum Master chuyển cho PO; PO **đưa vào Product Backlog ở vị trí 3**, không chèn vào Sprint đang chạy để bảo vệ Sprint Goal.

### **Câu hỏi để bạn tự ôn**

1. Kể tên 3 artifact của Scrum và cam kết đi kèm từng artifact.
2. Ai có quyền sắp xếp thứ tự Product Backlog? PM có quyền đó không?
3. DEEP là gì? Vì sao hạng mục ở đáy backlog không cần chi tiết?
4. Một story làm xong 90% nhưng chưa có test. Nó có được tính vào Increment không?
5. Khách hàng muốn thêm tính năng giữa Sprint. Ai xử lý và xử lý thế nào?
