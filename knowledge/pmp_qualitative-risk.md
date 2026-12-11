# **Qualitative Risk Analysis (Phân tích rủi ro định tính):** Đánh giá rủi ro bằng Ma trận Xác suất x Tác động (PxI Matrix), phân loại ưu tiên.

## **Main Knowledge**

### 1. Mục tiêu: xếp thứ tự ưu tiên cho rủi ro

- Sau khi nhận diện, dự án có thể có **hàng chục, hàng trăm rủi ro**. Không thể xử lý tất cả với cùng mức công sức.
- **Phân tích định tính** trả lời câu hỏi: *"Rủi ro nào **đáng lo nhất**, cần xử lý trước?"* bằng cách đánh giá **xác suất (Probability)** và **tác động (Impact)** của từng rủi ro.
- Đây là **bộ lọc nhanh và rẻ**: làm cho **mọi rủi ro**, rồi chỉ những rủi ro ưu tiên cao mới được phân tích **định lượng** (tốn công hơn) hoặc lên kế hoạch ứng phó chi tiết.

```
[Identify Risks] ➔ [Qualitative: xếp hạng TẤT CẢ rủi ro] ➔ [Quantitative: tính số cho rủi ro ưu tiên cao] ➔ [Plan Risk Responses]
                         nhanh, rẻ, chủ quan                       chậm, tốn công, dùng số liệu
```

### 2. Ma trận Xác suất × Tác động (P×I Matrix)

- Mỗi rủi ro được chấm **xác suất** và **tác động** theo thang (ví dụ 1–5 hoặc Rất thấp → Rất cao). Nhân hai điểm lại ra **điểm rủi ro**.
- Ma trận chia rủi ro thành vùng **Cao (đỏ)**, **Trung bình (vàng)**, **Thấp (xanh)** theo quy định của tổ chức.

| Xác suất ↓ / Tác động → | 1 Rất thấp | 2 Thấp | 3 Trung bình | 4 Cao | 5 Rất cao |
|---|---|---|---|---|---|
| **5 Rất cao** | 5 | 10 | 15 🔴 | 20 🔴 | 25 🔴 |
| **4 Cao** | 4 | 8 | 12 🟡 | 16 🔴 | 20 🔴 |
| **3 Trung bình** | 3 | 6 | 9 🟡 | 12 🟡 | 15 🔴 |
| **2 Thấp** | 2 | 4 | 6 | 8 🟡 | 10 🟡 |
| **1 Rất thấp** | 1 | 2 | 3 | 4 | 5 |

- **Vùng đỏ:** ứng phó ngay, có thể cần phân tích định lượng.
- **Vùng vàng:** lên kế hoạch ứng phó, theo dõi thường xuyên.
- **Vùng xanh:** đưa vào **danh sách theo dõi (watch list)**.

### 3. Kiểm soát sự chủ quan: phải định nghĩa thang đo trước

- "Tác động cao" với người này có thể là "trung bình" với người khác. Vì vậy, **trước khi chấm điểm**, PM phải **định nghĩa rõ từng mức** (thường ghi trong **Risk Management Plan**).

| Mức tác động | Chi phí | Tiến độ | Chất lượng |
|---|---|---|---|
| 1 Rất thấp | < 1 triệu | Trễ < 1 ngày | Không ai nhận ra |
| 3 Trung bình | 3–5 triệu | Trễ 2–3 ngày | Khán giả phàn nàn nhẹ |
| 5 Rất cao | > 10 triệu | Trễ ngày diễn | Phải hủy tiết mục chính |

- **Rủi ro an toàn con người, môi trường** phải dùng thang đo **nghiêm ngặt hơn nhiều** so với rủi ro tài chính. Một rủi ro chấn thương dù xác suất thấp vẫn có thể phải xếp vào vùng đỏ.
- **Đánh giá chất lượng dữ liệu (Risk Data Quality Assessment):** nếu thông tin về rủi ro còn mơ hồ, điểm số không đáng tin. PM cần thu thập thêm (hỏi chuyên gia, xem Lessons Learned) trước khi kết luận.

### 4. Ngoài P và I: các tham số khác

PMBOK gợi ý thêm một số tham số giúp xếp hạng chính xác hơn:

| Tham số | Câu hỏi | Ví dụ |
|---|---|---|
| **Urgency** (Tính cấp bách) | Cần phản ứng **trong bao lâu**? | Phải đặt máy phát trước 3 ngày, sau đó hết hàng |
| **Proximity** (Độ gần) | Bao lâu nữa rủi ro **có thể tác động**? | Rủi ro mưa chỉ liên quan tới đêm diễn, còn 2 tuần |
| **Dormancy** (Thời gian ngủ) | Xảy ra rồi bao lâu mới **phát hiện**? | Lỗi bảo mật có thể nằm im nhiều tháng |
| **Manageability / Controllability** | PM **kiểm soát được** đến đâu? | Thời tiết: không kiểm soát được |
| **Detectability** | **Dễ phát hiện sớm** không? | Thiếu vé: thấy ngay qua số đăng ký |
| **Connectivity** | Có **liên kết** với nhiều rủi ro khác không? | Mất điện kéo theo hỏng âm thanh, ánh sáng, màn LED |
| **Strategic impact** | Ảnh hưởng đến **mục tiêu chiến lược** không? | Sự cố an ninh làm hỏng uy tín Đoàn trường |
| **Propinquity** (Mức độ quan tâm) | Stakeholder **cảm thấy** rủi ro quan trọng đến đâu? | Thầy Hiệu trưởng rất lo về an ninh |

### 5. Đầu ra

- **Risk Register** được cập nhật: điểm P, I, mức ưu tiên, phân loại, các tham số khác, danh sách theo dõi.
- **Risk Report** được cập nhật: rủi ro ưu tiên cao nhất, mức rủi ro tổng thể.
- Đầu vào cho bước tiếp theo: **Quantitative Risk Analysis** (với rủi ro cao) và **Plan Risk Responses**.

## **Bài học từ đề thi**

> **LMS Business Q1:** *Sau buổi họp, nhiều rủi ro được nhận diện. Sponsor muốn biết rủi ro nào cần chú ý nhất và ảnh hưởng thế nào. PM muốn xếp ưu tiên trước buổi họp.*

- **Đáp án đúng:** *Thực hiện phân tích định tính để đánh giá xác suất và tác động.*
- **Sai:** Monte Carlo, phân tích định lượng (tốn công, dùng cho rủi ro đã được ưu tiên); nhờ chuyên gia xác nhận các mục trong Risk Register (chưa xếp ưu tiên).

> **LMS Business Q24:** *Dự án mới được nhiều người chú ý. Sponsor yêu cầu phân tích rủi ro ban đầu hiệu quả, chính xác, xem mỗi rủi ro ảnh hưởng thế nào đến kết quả.*

- **Đáp án đúng:** *Đánh giá từng rủi ro theo xác suất và tác động.*
- **Sai:** *"Xác định tất cả risk owner và ghi vào Risk Register"*: chỉ định owner là bước **sau** phân tích, và không trả lời câu "rủi ro ảnh hưởng thế nào". *"Mô phỏng tất cả rủi ro"*: định lượng, không phải bước ban đầu.
- **Từ khóa:** *"prioritize"*, *"initial risk analysis"*, *"which risks require the most attention"* → **Qualitative**.

## **Additional**

### **Điều kiện phụ thuộc**

> [Risk Register & Prompt Lists](./pmp_risk-register.md) (phải có danh sách rủi ro để phân tích), [Risk Appetite & Thresholds](./pmp_risk-appetite.md) (ngưỡng quyết định rủi ro nào là "cao")

Xem thêm: [Quantitative Risk Analysis](./pmp_quantitative-risk.md) (bước tiếp theo cho rủi ro ưu tiên cao), [Risk Response - Threats](./pmp_threat.md).

### **Ví dụ: chấm điểm rủi ro cho app đặt món căng-tin**

| Rủi ro | P (1–5) | I (1–5) | Điểm | Mức | Hành động |
|---|---|---|---|---|---|
| Máy chủ quá tải giờ trưa tuần khai trương | 4 | 4 | 16 | 🔴 Cao | Phân tích kỹ, lập Plan B, có thể định lượng |
| Lộ dữ liệu thanh toán | 2 | 5 | 10 | 🟡 TB (nhưng **nâng lên Cao** vì liên quan pháp lý) | Ứng phó ngay, đưa vào DoD |
| Nhân viên căng-tin ngại dùng app | 3 | 3 | 9 | 🟡 TB | Lên kế hoạch đào tạo |
| Màu giao diện không hợp ý thầy cô | 2 | 1 | 2 | 🟢 Thấp | Watch list |

➔ Lưu ý dòng thứ 2: điểm chỉ là **công cụ hỗ trợ**. Rủi ro pháp lý, an toàn phải được xem xét với **thang đo nghiêm ngặt hơn**, không chỉ nhìn con số.

### **Lỗi thường gặp**

| Sai | Hậu quả | Đúng |
|---|---|---|
| Chấm điểm khi chưa định nghĩa thang đo | Mỗi người hiểu một kiểu, kết quả cảm tính | Định nghĩa từng mức trong Risk Management Plan |
| Nhảy thẳng sang Monte Carlo cho mọi rủi ro | Tốn công, chậm | Định tính trước, định lượng sau cho rủi ro cao |
| Chỉ nhìn điểm P×I | Bỏ sót rủi ro gấp hoặc liên quan an toàn | Xem thêm Urgency, Proximity, mức nghiêm trọng an toàn |
| Phân tích một lần đầu dự án rồi thôi | Xếp hạng lỗi thời | Đánh giá lại định kỳ (risk reassessment) |

### **Câu hỏi để bạn tự ôn**

1. Vì sao phân tích định tính được làm trước phân tích định lượng?
2. Hai rủi ro có cùng điểm P×I = 12, một rủi ro cần phản ứng trong 2 ngày, rủi ro kia trong 2 tháng. Tham số nào giúp phân biệt?
3. Vì sao phải định nghĩa thang đo "tác động cao" trước khi chấm điểm?
4. Vì sao rủi ro an toàn cần thang đo nghiêm ngặt hơn rủi ro tài chính?
5. Rủi ro ở vùng xanh có bị bỏ qua hoàn toàn không?
