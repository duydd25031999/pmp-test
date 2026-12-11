# **Uncertainty & Agile Risk (Quản lý Bất định & Rủi ro Agile):** Spikes, Risk-Adjusted Backlog, Risk Burndown Chart, Độ phức tạp và Tính mơ hồ.

## **Main Knowledge**

### 1. Bất định không chỉ là "rủi ro"

- **Rủi ro (risk)** là một **sự kiện cụ thể** có thể xảy ra: "ca sĩ hủy diễn", "máy chủ quá tải". Ta có thể ghi nó vào Risk Register.
- **Bất định (uncertainty)** rộng hơn: là trạng thái **không biết rõ** về tương lai. Nhiều khi ta còn chưa biết **rủi ro cụ thể là gì**.
- PMBOK 7 chia môi trường khó đoán thành 4 loại (hay gọi tắt là **VUCA**). Mỗi loại cần một cách xử lý khác nhau:

| Loại | Là gì | Ví dụ | Cách xử lý |
|---|---|---|---|
| **Volatility** (Biến động) | Thay đổi **nhanh, khó lường** (giá cả, thị trường, nhân sự) | Giá thuê thiết bị âm thanh tăng giảm theo mùa sự kiện | **Theo dõi môi trường** liên tục; chuẩn bị **dự phòng** (tiền, thời gian, nhà cung cấp thay thế) |
| **Uncertainty** (Bất định) | **Thiếu thông tin** về sự kiện tương lai | Chưa biết bao nhiêu sinh viên sẽ đến | **Thu thập thêm thông tin**; chuẩn bị **nhiều kịch bản**; thiết kế linh hoạt |
| **Complexity** (Phức tạp) | **Quá nhiều phần** ràng buộc lẫn nhau, khó đoán kết quả | Tích hợp app căng-tin với hệ thống thẻ sinh viên, ngân hàng, kế toán | **Chia nhỏ** hệ thống; làm từng phần và thử; nhìn tổng thể (systems thinking) |
| **Ambiguity** (Mơ hồ) | **Chưa rõ nghĩa**, nhiều cách hiểu, không rõ nguyên nhân | Thầy cô yêu cầu "app phải thân thiện" | **Làm rõ dần** (progressive elaboration); làm **prototype** và thử nghiệm để hỏi lại |

### 2. Môi trường biến động: luôn cảnh giác, sẵn sàng thích ứng

- Khi thị trường thay đổi nhanh, PM **không thể dự báo chính xác hết**. Điều PM làm được là:
  1. **Theo dõi môi trường bên ngoài** (thị trường, đối thủ, quy định, công nghệ) một cách có hệ thống.
  2. **Xác định trước loại thay đổi nào cần phản ứng ngay**, và ai được quyền quyết định. Như vậy khi tín hiệu xuất hiện, team không mất thời gian họp xem có nên phản ứng không.
  3. **Giao hàng sớm, giao từng phần** để kịp lấy giá trị trước khi thị trường đổi.
- **Chỉ cảnh báo là chưa đủ.** Nói với PO "có thể phải đổi phạm vi" không tạo ra cơ chế phát hiện hay phản ứng.

### 3. Agile quản lý rủi ro thế nào?

#### 3.1. Kiểm soát thực nghiệm: đảo ngược tam giác ràng buộc

- Predictive: **cố định phạm vi**, để thời gian và chi phí co giãn.
- Agile: **cố định thời gian và chi phí** (theo Sprint, theo đội), để **phạm vi** linh hoạt. Mỗi Sprint là một vòng **thử – học – chỉnh**, nên rủi ro được phát hiện và xử lý **sớm và thường xuyên**.

#### 3.2. Spike (Nghiên cứu kỹ thuật ngắn)

- Là công việc **nghiên cứu có giới hạn thời gian** (timebox, ví dụ 2 ngày) đưa vào Sprint để **trả lời một câu hỏi chưa biết** trước khi làm thật.
- **Ví dụ:** "App căng-tin có kết nối được với máy quét thẻ sinh viên không?" → làm Spike 2 ngày thử kết nối. Kết quả: có (làm tiếp) hoặc không (đổi giải pháp sớm, đỡ tốn công).

#### 3.3. Risk-Adjusted Backlog (Backlog có tính rủi ro)

- Đưa rủi ro **vào thẳng Product Backlog** dưới dạng các hạng mục giảm rủi ro (story giảm thiểu, Spike).
- Product Owner xếp ưu tiên **cân bằng giữa giá trị và rủi ro**: những việc vừa có giá trị vừa giảm rủi ro lớn nên làm **sớm**.

#### 3.4. Risk Burndown Chart

- Biểu đồ thể hiện **tổng điểm rủi ro** (cộng P×I của các rủi ro đang mở) qua từng Sprint.
- **Đường đi xuống:** rủi ro đang được giải tỏa. **Đi ngang hoặc đi lên:** cần dừng thêm tính năng mới để xử lý rủi ro và nợ kỹ thuật.

#### 3.5. Đánh giá lại rủi ro định kỳ, cùng cả team và stakeholder

- Risk Register lập lúc đầu dự án sẽ **lỗi thời** sau vài Sprint. Cần **xem lại xác suất và tác động** định kỳ (*risk reassessment*).
- Rủi ro đến từ **cả bên trong** (kỹ thuật) **lẫn bên ngoài** (thị trường), nên buổi xem xét rủi ro phải có **cả team và stakeholder** (PO, khách hàng, kinh doanh).
- **Lưu ý:** Retrospective là để cải tiến **cách team làm việc**, không thay thế buổi đánh giá rủi ro sản phẩm và thị trường.

### 4. Các chiến lược chung khi bất định cao (PMBOK 7)

| Chiến lược | Ý nghĩa | Ví dụ |
|---|---|---|
| **Thu thập thông tin** | Nghiên cứu, hỏi chuyên gia, khảo sát trước khi quyết | Khảo sát nhanh 200 sinh viên trước khi chốt ngày diễn |
| **Chuẩn bị nhiều kết quả** | Có phương án cho nhiều kịch bản | Kịch bản 500, 1.000, 1.500 khán giả |
| **Set-based design** | Phát triển **song song** vài giải pháp, loại dần | Thử 2 thiết kế giao diện, giữ cái được chọn nhiều hơn |
| **Xây dựng khả năng phục hồi (resilience)** | Thiết kế để chịu được sự cố | Hệ thống có máy chủ dự phòng |

## **Bài học từ đề thi**

> **LMS Business Q39:** *Ngành có thị trường biến động; PM lo điều kiện bên ngoài làm giảm giá trị sản phẩm, phải luôn cảnh giác và sẵn sàng thích ứng nhanh.*

- **Đáp án đúng:** *Theo dõi môi trường bên ngoài và xác định loại thay đổi nào cần hành động ngay.*
- **Sai:** *"Cảnh báo PO về khả năng đổi phạm vi"* (thụ động, không có cơ chế); *"Bỏ bớt tính năng để làm xong trước khi thị trường đổi"* (phản ứng vội, có thể bỏ mất giá trị).

> **LMS Business Q16:** *Team Agile có Risk Register từ đầu, sau 3 Sprint gặp thách thức kỹ thuật mới và thị trường thay đổi.*

- **Đáp án đúng:** *Lên lịch họp xem xét rủi ro định kỳ với team và stakeholder để đánh giá lại tác động và xác suất.*
- **Sai:** *"Đưa đánh giá rủi ro vào Sprint Planning và Retrospective"*: chỉ có team, thiếu stakeholder hiểu thị trường; Retrospective dùng sai mục đích.

## **Additional**

### **Điều kiện phụ thuộc**

> Học sau các chủ đề Risk: [Risk](./pmp_risk.md), [Risk Register](./pmp_risk-register.md), [Qualitative](./pmp_qualitative-risk.md), [Risk Response - Threats](./pmp_threat.md)

Xem thêm: [Iterative & Incremental Delivery](./pmp_iterative-incremental.md), [Agile Suitability & Tailoring](./pmp_project-tailoring.md) (ma trận Stacey), [Scope Creep](./pmp_scope-creep.md) (Progressive Elaboration).

### **Ví dụ: app đặt món căng-tin, Sprint 1–4**

| Sprint | Bất định / rủi ro | Cách xử lý kiểu Agile |
|---|---|---|
| 1 | Chưa biết máy quét thẻ sinh viên có kết nối được không (**Uncertainty**) | **Spike** 2 ngày; kết quả: kết nối được qua API của phòng CTSV |
| 2 | "App phải thân thiện" là gì? (**Ambiguity**) | Làm **prototype** giấy, cho 10 sinh viên thử, rút ra 3 yêu cầu cụ thể |
| 3 | Tích hợp thanh toán + thẻ + kế toán (**Complexity**) | Chia nhỏ: làm thanh toán tiền mặt trước, tích hợp ngân hàng ở Sprint sau |
| 4 | Một app giao đồ ăn lớn mở chi nhánh gần trường (**Volatility**) | Họp đánh giá rủi ro cùng PO và Ban Giám hiệu; ưu tiên tính năng "đặt trước, không xếp hàng" mà đối thủ không có |

**Risk Burndown:** tổng điểm rủi ro 60 → 45 → 32 → 35 (tăng lại ở Sprint 4 do rủi ro thị trường mới) → team dành một phần Sprint 5 để xử lý.

### **Câu hỏi để bạn tự ôn**

1. Phân biệt Volatility, Uncertainty, Complexity và Ambiguity. Mỗi loại xử lý thế nào?
2. Spike là gì? Vì sao Spike phải có timebox?
3. Risk Burndown Chart đi ngang qua 3 Sprint nói lên điều gì?
4. Vì sao buổi đánh giá rủi ro cho dự án Agile nên có cả stakeholder, không chỉ team?
5. Trong môi trường biến động, vì sao "cảnh báo trước" là chưa đủ?
