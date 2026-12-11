# **Management Reserve (Dự phòng quản lý)**

> **Nói đơn giản:** Là khoản **tiền hoặc thời gian dự phòng do cấp cao (Sponsor) giữ**, dành cho những biến cố **hoàn toàn bất ngờ**, mà không ai trong đội dự án đã nghĩ tới hay ghi vào Risk Register. PM **không được tự ý dùng**; muốn dùng phải **làm Change Request** xin phê duyệt.


## **Main Knowledge**

### 1. Mục đích: Unknown-Unknowns

* Dùng cho rủi ro **"hoàn toàn chưa từng được nhận diện hay lường trước" (Unknown-Unknowns)**.
* Gồm cả các **biến cố bất khả kháng** hoặc **sự kiện hiếm gặp, thiệt hại lớn (Black Swan)**.

| Ví dụ Unknown-Unknowns |
|---|
| Đơn vị cung cấp cổng thanh toán bị đóng cửa đột ngột giữa dự án |
| Chính sách mới của nhà nước làm thay đổi hoàn toàn cách xử lý dữ liệu |
| Thiên tai làm hỏng thiết bị, gián đoạn cả tháng |
| Một công nghệ mới xuất hiện làm giải pháp đang làm trở nên lỗi thời |

Vì **chưa ai nghĩ ra** nên không có trong Risk Register, và **không thể tính bằng EMV** (không biết xác suất, không biết tác động).

### 2. Nằm ở đâu? Ngoài Cost Baseline, nhưng trong ngân sách dự án

Đây là phần dễ nhầm nhất. Nhìn sơ đồ:

```
┌───────────────────────────────────────────────┐
│            PROJECT BUDGET (Ngân sách dự án)   │
│                                               │
│   ┌───────────────────────────────────────┐   │
│   │       COST BASELINE                   │   │
│   │  ┌─────────────────────────────────┐  │   │
│   │  │ Ước tính chi phí hoạt động/WP   │  │   │
│   │  ├─────────────────────────────────┤  │   │
│   │  │ Contingency Reserve (Known)     │  │   │
│   │  └─────────────────────────────────┘  │   │
│   └───────────────────────────────────────┘   │
│                                               │
│   ┌───────────────────────────────────────┐   │
│   │ MANAGEMENT RESERVE (Unknown) ← Ngoài  │   │
│   │ baseline, Sponsor kiểm soát           │   │
│   └───────────────────────────────────────┘   │
└───────────────────────────────────────────────┘
```

$$\text{Project Budget} = \text{Cost Baseline} + \text{Management Reserve}$$

* **Nằm ngoài và phía trên** Cost Baseline và Performance Measurement Baseline (PMB).
* Nhưng vẫn **là một phần** của tổng ngân sách dự án.
* Vì ngoài baseline, nó **không bị tính vào Planned Value (PV)** khi đo Earned Value (EVM).

### 3. Con số bao nhiêu? Dựa trên kinh nghiệm

* Không có công thức EMV vì rủi ro chưa biết.
* Thường dựa trên **thông lệ (heuristics) của tổ chức** và **dữ liệu từ các dự án trước**: thường dao động **5% đến 10% tổng chi phí dự án**.
* Dự án càng mới lạ, càng bất định → tỷ lệ có thể cao hơn.

### 4. Ai có quyền dùng? PM có 0% quyền tự quyết

* **PM không được dùng quỹ này một mình.**
* Quy trình mở khóa:

```
Có biến cố bất ngờ
      ↓
PM tìm giải pháp tình thế (Workaround) và ước tính chi phí
      ↓
PM lập CHANGE REQUEST chính thức
      ↓
Trình lên CCB hoặc SPONSOR phê duyệt (qua Integrated Change Control)
      ↓
Được duyệt → tiền được chuyển VÀO Cost Baseline
      ↓
Cost Baseline được cập nhật (re-baseline) và PM thực hiện
```

* **Ghi nhớ:** Khi tiền chuyển vào Cost Baseline thì baseline **tăng lên**, và Management Reserve **giảm đi** tương ứng. **Tổng ngân sách dự án không đổi.**

### 5. Dùng để làm gì? Workaround

* **Workaround (Giải pháp tình thế):** phản ứng **bộc phát, tức thời** cho một rủi ro **chưa từng được lên kế hoạch** khi nó xảy ra.
* Management Reserve **tài trợ cho Workaround**.
* Khác với **Contingency Plan**: Contingency Plan là kế hoạch **đã soạn sẵn** cho rủi ro **đã biết**.

## **Ví dụ số hoàn chỉnh**

Dự án xây hệ thống thông tin cho trường:

| Thành phần | Số tiền |
|---|---|
| Ước tính chi phí các Work Package | 460 triệu |
| + Contingency Reserve (từ EMV các rủi ro đã biết) | 40 triệu |
| **= Cost Baseline** | **500 triệu** |
| + Management Reserve (khoảng 6% baseline) | 30 triệu |
| **= Project Budget** | **530 triệu** |

**Tình huống:** Giữa dự án, nhà cung cấp dịch vụ đám mây bất ngờ chấm dứt dịch vụ cho khu vực. Phải chuyển sang nhà cung cấp khác, tốn thêm 20 triệu. Rủi ro này **chưa ai nhận diện**.

1. PM **không** được lấy 20 triệu từ Contingency Reserve (nó chỉ dành cho rủi ro đã biết).
2. PM lập **Change Request** xin 20 triệu từ Management Reserve, trình Sponsor.
3. Sponsor duyệt → **Cost Baseline tăng thành 520 triệu**; **Management Reserve còn 10 triệu**.
4. **Project Budget vẫn là 530 triệu.**

## **Bảng so sánh Contingency Reserve và Management Reserve**

| | **Contingency Reserve** | **Management Reserve** |
|---|---|---|
| Loại rủi ro | **Known-Unknowns** | **Unknown-Unknowns** |
| Vị trí | **Trong** Cost Baseline | **Ngoài** Cost Baseline, trong Project Budget |
| Cách tính | EMV, Monte Carlo | Kinh nghiệm tổ chức, 5–10% |
| Quyền dùng | **PM tự quyết** | **Sponsor/CCB** phê duyệt (Change Request) |
| Cần Change Request? | **Không** | **Có** |
| Ứng phó bằng | Contingency Plan / Fallback Plan | Workaround |
| Đo EVM | Nằm trong PV | **Không** nằm trong PV |

> **Câu thần chú:** *Contingency = Có tên (Known) = Có trong baseline = PM tự dùng. Management = Mới toanh (Unknown) = Ngoài baseline = Xin phép Sponsor.*

## **Additional**

### **Điều kiện phụ thuộc**

> [Contingency Reserve](./pmp_contingency-reserve.md)

Xem thêm: [Cost Baseline](./pmp_cost-baseline.md), [Change Request](./pmp_cr.md), [Integrated Change Control](./pmp_icc.md), [Baseline](./pmp_baseline.md), [Quantitative Risk Analysis](./pmp_quantitative-risk.md).

### **Lỗi thường gặp**

| Sai | Đúng |
|---|---|
| Cộng Management Reserve vào Cost Baseline | **Không** cộng. Baseline chỉ có Contingency Reserve |
| PM tự dùng Management Reserve khi gặp sự cố | PM phải lập **Change Request** |
| Dùng Management Reserve cho rủi ro đã có trong Risk Register | Rủi ro đã biết dùng **Contingency Reserve** |
| Tính Management Reserve bằng EMV | Không tính được bằng EMV, dùng kinh nghiệm tổ chức |

### **Câu hỏi để bạn tự ôn**

1. Management Reserve dùng cho loại rủi ro nào? Cho 2 ví dụ.
2. Công thức tổng ngân sách dự án là gì? Management Reserve nằm trong hay ngoài Cost Baseline?
3. PM có thể tự dùng Management Reserve không? Nếu không, phải làm gì?
4. Cost Baseline là 800 triệu, Management Reserve là 8% của baseline. Tổng ngân sách là bao nhiêu? (Gợi ý: 800 + 8% × 800)
5. Một rủi ro đã có trong Risk Register xảy ra. Dùng quỹ nào?

