# **Agile Metrics (Chỉ số đo lường Agile)**

## **Main Knowledge**

### 1. Velocity (Vận tốc của đội)

* **Định nghĩa:** Số **Story Points** trung bình mà đội **hoàn thành (đạt Definition of Done)** trong **một Sprint**.
* **Cách tính:** Cộng điểm của các story đã **Done** trong Sprint; lấy trung bình vài Sprint gần nhất.
  * Story **làm dở chưa xong → tính 0 điểm** (không tính nửa vời).
* **Ví dụ:** Ba Sprint gần nhất hoàn thành 20, 25, 21 điểm → Velocity trung bình = (20 + 25 + 21) / 3 = **22 điểm/Sprint**.
* **Dự báo:** Product Backlog còn 110 điểm → 110 / 22 = **5 Sprint** nữa.

> ⚠️ **Velocity là thước đo năng lực, KHÔNG phải vũ khí.**
>
> * Dùng để **Developers tự hiệu chỉnh** và **dự báo dung lượng cho Sprint sau**.
> * **Cấm** dùng để xếp hạng giữa các đội hoặc ép chỉ tiêu. Story Point là thước đo **tương đối, riêng của mỗi đội**: "5 điểm" của đội A khác "5 điểm" của đội B.
> * Nếu bị ép tăng Velocity, đội sẽ **tự "nâng giá" Story Point** (con số đẹp hơn nhưng chẳng làm được nhiều hơn) hoặc **hy sinh chất lượng**.

### 2. Lead Time vs. Cycle Time

Hai thời gian này cùng đo "mất bao lâu", nhưng **đo từ hai góc nhìn khác nhau**:

```
Khách hàng                 Đội bắt đầu               Đạt DoD /
yêu cầu                    làm việc                  giao cho khách
   │                          │                          │
   ├──── chờ trong backlog ───┤──── làm việc thực sự ────┤
   │                                                     │
   └───────────────── LEAD TIME ─────────────────────────┘
                              └──────── CYCLE TIME ──────┘
```

| | **Lead Time** | **Cycle Time** |
|---|---|---|
| Góc nhìn | **Khách hàng** | **Đội kỹ thuật** |
| Tính từ | Lúc yêu cầu được **tạo ra** | Lúc Dev bấm **"In Progress"** |
| Đến | Lúc **giao** cho khách | Lúc đạt **Definition of Done** |
| Bao gồm thời gian chờ? | **Có** (cả chờ trong backlog) | Không (chỉ tính khi bắt đầu làm) |
| Đo cái gì | Hiệu suất **toàn chuỗi giá trị** | Hiệu suất **nội bộ đội** |

**Chẩn đoán:** Cycle Time **ngắn** nhưng Lead Time **rất dài** → đội làm nhanh, nhưng yêu cầu phải **chờ rất lâu** trong backlog hoặc quy trình phê duyệt. Lỗi nằm ở **tổ chức**, không phải ở đội.

### 3. Throughput (Năng suất thực tế)

* Là **số lượng hạng mục** (story/ticket) hoàn thành đạt DoD trong **một khoảng thời gian cố định** (ví dụ 7 việc/tuần).
* Khác Velocity: Throughput **đếm số việc**, không quy đổi ra Story Points. Rất hữu ích cho Kanban vì không cần ước lượng điểm.

### 4. Burndown Chart & Burnup Chart

| | **Burndown (Giảm dần)** | **Burnup (Tăng dần)** |
|---|---|---|
| Vẽ gì | Lượng việc **còn lại** giảm dần về 0 | Lượng việc **đã xong** tăng dần |
| Trục | Thời gian ↔ Công việc còn lại | Thời gian ↔ Công việc đã làm **và** tổng phạm vi |
| Dùng nhiều ở | **Sprint** (Sprint Burndown) | **Release** (Release Burnup) |
| Ưu điểm | Dễ nhìn xem Sprint có kịp không | Cho thấy **phạm vi thay đổi** |
| Nhược điểm | Khi phạm vi tăng, đường vẫn "đi ngang", dễ gây hiểu nhầm | Phức tạp hơn một chút |

### 5. Cumulative Flow Diagram (CFD – Biểu đồ dòng chảy tích lũy)

* Vẽ **số lượng ticket ở từng trạng thái** (To Do, In Progress, In Test, Done) **chồng lên nhau theo thời gian**.
* **Khoảng cách dọc** của mỗi dải = lượng WIP ở trạng thái đó.
* **Cách đọc:**
  * Các dải **song song, đều đặn** → dòng chảy khỏe.
  * Một dải (ví dụ "In Test") **phình to dần** → **điểm nghẽn (bottleneck)** đang hình thành: việc vào nhiều hơn ra.
  * Dải "Done" đi ngang → không có gì được hoàn thành.
* Giúp PM xác định chính xác nút thắt và quản lý **WIP limit**.

### 6. Information Radiators (Bảng thông tin "tỏa" ra)

* Là các **bảng trực quan đặt ở nơi ai cũng nhìn thấy**: bảng Kanban, Burndown, danh sách blocker, kết quả test tự động...
* Đặc điểm của một radiator tốt:
  * **Dễ thấy:** treo ở nơi mọi người qua lại, hoặc dashboard luôn mở.
  * **Dễ hiểu:** nhìn 5 giây là hiểu.
  * **Luôn cập nhật:** số liệu cũ còn tệ hơn không có số liệu.
* Mục đích: thông tin **tự chảy** tới mọi người, giảm họp báo cáo.

### 7. Dự báo bằng dữ liệu thực (Monte Carlo)

* Thay vì hứa "xong ngày 15/10" bằng cảm tính, PM hiện đại lấy **phân phối Cycle Time lịch sử** nạp vào **mô phỏng Monte Carlo**.
* Kết quả: dự báo theo xác suất, ví dụ **"85% khả năng hoàn thành trước 15/10; 95% khả năng trước 22/10"**.
* Khách hàng biết mức tự tin để quyết định.

## **Additional**

### **Điều kiện phụ thuộc**

> Agile Estimation & Prioritization (Story Points), Scrum Events (Sprint), Product Backlog & Definition of Done

Xem thêm: [Kanban Method & Workflow Visualization](./pmp_workflow.md), [Sprint Retrospective & Kaizen](./pmp_retrospective.md), [Agile Estimation](./pmp_agile-estimation.md), [Quantitative Risk Analysis](./pmp_quantitative-risk.md) (Monte Carlo).

### **Ví dụ minh họa:** Sprint 10 ngày, 40 điểm.

* **Burndown lý tưởng:** ngày 1 còn 40 → ngày 5 còn 20 → ngày 10 còn 0.
* **Dấu hiệu xấu:** đến ngày 6 vẫn còn 35 điểm → đường nằm cao hơn đường lý tưởng → **sớm cảnh báo** có thể không kịp, cần họp xử lý (cắt story ưu tiên thấp, gỡ blocker).

**Vì sao Burnup hay hơn khi có thay đổi phạm vi?** Khách hàng thêm 20 điểm yêu cầu:

* Trên Burndown: đường bỗng nhảy lên → khó biết đó là do ta chậm hay do phạm vi tăng.
* Trên Burnup: **đường "tổng phạm vi" nhích lên**, còn đường "đã xong" vẫn đi lên bình thường → thấy rõ ràng **nguyên nhân là scope tăng (scope creep)**, không phải đội làm chậm.

### **Tổng hợp: chỉ số nào cho câu hỏi nào?**

| Câu hỏi | Chỉ số |
|---|---|
| "Mỗi Sprint đội làm được bao nhiêu?" | **Velocity** |
| "Còn lại bao nhiêu việc trong Sprint?" | **Sprint Burndown** |
| "Đã làm được bao nhiêu so với tổng phạm vi? Phạm vi có tăng không?" | **Release Burnup** |
| "Từ lúc khách hỏi đến lúc nhận hàng mất bao lâu?" | **Lead Time** |
| "Từ lúc bắt đầu làm một việc đến lúc xong mất bao lâu?" | **Cycle Time** |
| "Mỗi tuần xong bao nhiêu việc?" | **Throughput** |
| "Chỗ nào đang tắc nghẽn?" | **CFD** |
| "Bao giờ xong, tự tin bao nhiêu %?" | **Monte Carlo trên Cycle Time** |

### **Lỗi thường gặp**

| Sai | Hậu quả | Đúng |
|---|---|---|
| Dùng Velocity so sánh các đội | Đội "nâng giá" điểm, mất niềm tin | Chỉ dùng để dự báo cho **chính đội đó** |
| Tính điểm cho story làm dở | Velocity ảo, dự báo sai | Chỉ tính story **đạt DoD** |
| Đo cho có, không hành động | Lãng phí công sức | Dùng số liệu cho Retrospective và cải tiến |
| Nhìn một chỉ số duy nhất | Hiểu sai bức tranh | Xem phối hợp (ví dụ Velocity + Burnup + CFD) |

### **Câu hỏi để bạn tự ôn**

1. Đội hoàn thành 18, 22, 20 điểm trong 3 Sprint. Backlog còn 100 điểm. Dự kiến cần bao nhiêu Sprint?
2. Vì sao không được dùng Velocity để xếp hạng các đội?
3. Phân biệt Lead Time và Cycle Time. Cycle Time 2 ngày nhưng Lead Time 30 ngày nói lên điều gì?
4. Khi phạm vi dự án thay đổi, biểu đồ nào cho thấy rõ hơn: Burndown hay Burnup? Vì sao?
5. Dải "In Test" trên CFD ngày càng rộng. PM nên làm gì?
