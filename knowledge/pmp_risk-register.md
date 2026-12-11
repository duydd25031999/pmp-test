# **Risk Register & Prompt Lists (Sổ đăng ký rủi ro):** Danh sách toàn bộ rủi ro nhận diện, nguyên nhân gốc rễ, phân loại RBS.

## **Main Knowledge**

### 1. Risk Register là gì?

- **Risk Register (Sổ đăng ký rủi ro)** là nơi ghi lại **mọi rủi ro đã nhận diện** của dự án, kèm thông tin để theo dõi và xử lý chúng.
- Nó là **"tài liệu sống"**: được tạo ở quy trình *Identify Risks* và **liên tục cập nhật** suốt dự án (phân tích, ứng phó, theo dõi, đóng rủi ro).
- Ví dụ đời thường: trước kỳ thi, bạn ghi ra giấy *"có thể ốm trước ngày thi", "có thể mất điện đêm ôn bài", "có thể quên mang thẻ sinh viên"*, kèm cách phòng cho từng cái. Tờ giấy đó chính là một Risk Register mini.

### 2. Một dòng trong Risk Register gồm những gì?

| Cột | Ý nghĩa | Ví dụ |
|---|---|---|
| **ID** | Mã để theo dõi | R-07 |
| **Mô tả rủi ro** | Viết theo cấu trúc **Nguyên nhân – Sự kiện – Tác động** | *Do* dự án khác cũng cần Lan (**nguyên nhân**), Lan *có thể* bị rút sang dự án đó (**sự kiện**), *dẫn đến* module thanh toán trễ 1 tuần (**tác động**) |
| **Phân loại (RBS)** | Rủi ro thuộc nhóm nào | Nguồn lực / Tổ chức |
| **Xác suất, Tác động, Điểm** | Kết quả phân tích định tính | P = 3, I = 4, Điểm = 12 |
| **Trigger** | Dấu hiệu rủi ro sắp xảy ra | Quản lý dự án kia gửi lịch họp với Lan |
| **Risk Owner** | **Một người** chịu trách nhiệm theo dõi và ứng phó | PM |
| **Chiến lược ứng phó** | Avoid / Mitigate / Transfer / Accept / Escalate | Mitigate: cho Phúc học module thanh toán cùng Lan |
| **Trạng thái** | Mở / Đang xử lý / Đã xảy ra / Đóng | Mở |
| **Rủi ro dư / thứ cấp** | Phần còn lại, rủi ro mới sinh ra từ ứng phó | Phúc mất 2 ngày học, việc của Phúc chậm lại |

- **Vì sao phải viết theo "Nguyên nhân – Sự kiện – Tác động"?** Viết chung chung kiểu *"rủi ro nhân sự"* thì không ai biết phải làm gì. Có nguyên nhân thì biết chỗ để phòng ngừa; có tác động thì biết mức độ nghiêm trọng.

### 3. Nhận diện rủi ro: tìm ở đâu, hỏi ai?

#### 3.1. Kỹ thuật nhận diện

| Kỹ thuật | Cách làm | Khi nào hiệu quả |
|---|---|---|
| **Brainstorming** | Cả nhóm cùng liệt kê | Nhận diện nhanh các rủi ro thông thường |
| **Phỏng vấn (Interviews)** | Hỏi riêng từng stakeholder | Khai thác lo ngại mà người ta ngại nói trước đám đông |
| **Ý kiến chuyên gia (Expert Judgment / SME)** | Mời người có kinh nghiệm trong lĩnh vực | Team **thiếu kiến thức** về mảng đó (pháp lý, công nghệ mới) |
| **Checklist & Lessons Learned** | Xem lại rủi ro của các dự án tương tự | Có dữ liệu lịch sử |
| **Phân tích giả định (Assumption analysis)** | Hỏi: "Nếu giả định này sai thì sao?" | Kế hoạch dựa trên nhiều giả định |
| **Prompt Lists** | Dùng khung gợi ý để quét đủ các mảng | Tránh bỏ sót cả một nhóm rủi ro |

#### 3.2. Prompt Lists: danh sách gợi ý để không bỏ sót

- Trí nhớ con người có hạn, nên khi ngồi nghĩ rủi ro ta hay chỉ nghĩ tới mảng mình quen. **Prompt List** là bộ khung gợi ý các **nhóm** rủi ro để quét lần lượt.

| Prompt List | Các nhóm | Dùng cho |
|---|---|---|
| **PESTLE** | **P**olitical (Chính trị), **E**conomic (Kinh tế), **S**ocial (Xã hội), **T**echnological (Công nghệ), **L**egal (Pháp lý), **E**nvironmental (Môi trường) | Rủi ro **vĩ mô**, môi trường bên ngoài |
| **TECOP** | **T**echnical, **E**nvironmental, **C**ommercial, **O**perational, **P**olitical | Dự án kỹ thuật, xây dựng |
| **VUCA** | **V**olatility, **U**ncertainty, **C**omplexity, **A**mbiguity | Dự án đổi mới, nhiều biến động (xem [Uncertainty](./pmp_uncertainty.md)) |

#### 3.3. RBS: phân loại rủi ro theo cây

- **RBS (Risk Breakdown Structure)** chia rủi ro thành **cây phân cấp** theo nguồn gốc, giống WBS nhưng cho rủi ro.

```
Rủi ro dự án app căng-tin
├── Kỹ thuật ── Máy chủ, Tích hợp thẻ sinh viên, Bảo mật
├── Bên ngoài ── Quy định dữ liệu cá nhân, Nhà cung cấp cổng thanh toán, Đối thủ
├── Tổ chức ── Nhân sự bị rút, Ngân sách nhà trường
└── Quản lý dự án ── Ước lượng sai, Giao tiếp kém
```

- Nhờ RBS, PM thấy **nhánh nào đang tập trung nhiều rủi ro** để ưu tiên xử lý, và kiểm tra **nhánh nào chưa có rủi ro nào** (có thể do bị bỏ sót).

#### 3.4. Hỏi đúng người, từ sớm, và liên tục

- **Từ sớm:** đầu dự án là lúc stakeholder có ảnh hưởng lớn nhất và chi phí thay đổi thấp nhất. Rủi ro tìm ra sớm thì xử lý rẻ.
- **Đúng người:** rủi ro về quy định địa phương, nhu cầu người dùng, pháp lý... thường chỉ **stakeholder và chuyên gia** biết rõ, team nội bộ thì không. Họp thêm nhiều lần với cùng một nhóm người không tìm ra được điều nhóm đó **không biết**.
- **Liên tục:** rủi ro mới xuất hiện trong suốt dự án. Sau lần nhận diện ban đầu, cần **xem lại định kỳ**.

### 4. Quy trình 7 bước duy trì Risk Register

```
[1. Nhận diện] ➔ [2. Mô tả & phân loại (RBS)] ➔ [3. Phân tích (định tính / định lượng)] ➔ [4. Chọn chiến lược ứng phó]
       ▲                                                                                              │
       └──────── [7. Giám sát & cập nhật liên tục] ◄── [6. Xếp ưu tiên] ◄── [5. Chỉ định Risk Owner] ◄┘
```

### 5. Giám sát rủi ro (Monitor Risks)

- Là quy trình **theo dõi** rủi ro đã nhận diện, **nhận diện thêm** rủi ro mới, **đánh giá lại** rủi ro cũ và kiểm tra ứng phó có hiệu quả không.
- **Đánh giá lại (risk reassessment)** nên được làm **định kỳ**, cùng **team và stakeholder**, vì xác suất và tác động thay đổi theo thời gian.

| | Nội dung chính |
|---|---|
| **Inputs** | Risk Management Plan; Issue Log, Lessons Learned Register, Risk Register, Risk Report; Work Performance Data; Work Performance Reports |
| **Tools & Techniques** | Phân tích hiệu suất kỹ thuật, **Reserve Analysis** (quỹ dự phòng còn bao nhiêu), **Audits**, **Meetings** (risk reviews) |
| **Outputs** | Work Performance Information, **Change Requests**, cập nhật PM Plan, cập nhật Issue Log, Lessons Learned, Risk Register, Risk Report, cập nhật OPA |

### 6. Issue và Risk: hai việc khác nhau

> **Điều đã xảy ra là issue (xử lý ngay). Điều có thể xảy ra là risk (ghi vào Risk Register).**

| Bước | Hành động | Câu hỏi cần trả lời | Áp dụng (nguồn lực bị chia giữa 2 dự án) |
|---|---|---|---|
| **1. Phát hiện** | Tiếp nhận tín hiệu từ người trong cuộc hoặc dữ liệu | Có điều gì bất thường? | Lan báo đang bị kéo giữa hai dự án |
| **2. Phân loại** | Đã xảy ra hay chỉ có thể xảy ra? | Đang diễn ra hay chỉ là khả năng? | Đã xảy ra → **issue** |
| **3. Xử lý trực tiếp** | Gặp người liên quan, đánh giá ảnh hưởng, thống nhất kế hoạch | Ảnh hưởng việc nào, mốc nào, đường găng? | Họp với Lan và team, sắp lại ưu tiên |
| **4. Ghi Issue Log** | Mô tả, người phụ trách, hạn, trạng thái | Ai xử lý, đến khi nào? | Ghi sự việc và kế hoạch đã thống nhất |
| **5. Leo thang nếu cần** | Đưa lên sponsor/cấp quản lý | Có vượt thẩm quyền PM không? | Dự án kia vẫn kéo người → nhờ sponsor can thiệp |
| **6. Nhìn về phía trước** | Điều gì **có thể** xảy ra tiếp từ vấn đề này? | Còn sự kiện bất định nào? | Dự án kia có thể lại đổi ưu tiên, rút Lan lần nữa |
| **7. Đăng ký rủi ro** | Ghi rủi ro mới vào Risk Register | Nguyên nhân, sự kiện, tác động? | Dòng **R-07** ở mục 2 |
| **8. Theo dõi** | Cập nhật Issue Log, Risk Register | Rủi ro đã xảy ra chưa? | Nếu xảy ra → thành issue, quay lại bước 3 |

**Ba điểm cần nhớ:**
1. **Hai loại chuyển hóa cho nhau.** Rủi ro xảy ra thì thành issue; issue xử lý xong có thể để lại rủi ro mới.
2. **Đăng ký rủi ro không thay thế việc xử lý.** Ghi "Lan có thể quá tải" vào sổ khi Lan đã báo quá tải chỉ là chép lại điều đã biết.
3. **Chỉ đăng ký điều thật sự bất định.** Điều đã chắc chắn (ví dụ luật đã ban hành) thì xử lý ngay, không coi là rủi ro (xem [Change Request](./pmp_cr.md)).

## **Bài học từ đề thi**

> **LMS Business Q6:** *Dự án lọc nước ở nước đang phát triển, công nghệ mới, quy định địa phương có thể làm đổi phạm vi. PM thấy bất định cao, phải chuẩn bị cho rủi ro chưa biết. Việc đầu tiên?*

- **Đáp án đúng:** *Mời stakeholder chủ chốt tham gia sớm để nhận diện rủi ro và ghi vào Risk Register.*
- **Sai:** *"Thiết lập quy trình nhận diện liên tục, cập nhật khi rủi ro mới xuất hiện"*: đúng ý nhưng là việc **duy trì**, chưa phải việc **khởi động**, và không nói lấy thông tin từ ai.

> **LMS Business Q18:** *Team nội bộ chỉ tìm ra rủi ro thông thường; stakeholder lo về tích hợp và tuân thủ mà team có thể chưa hiểu hết.*

- **Đáp án đúng:** *Mời chuyên gia bên ngoài (SME) xác nhận rủi ro và tìm thêm điểm yếu.*
- **Sai:** *"Brainstorm thêm với team"*: cùng một nhóm người, cùng vùng kiến thức. **Từ khóa:** *"team may not fully understand"* → **chuyên gia**.

## **Additional**

### **Điều kiện phụ thuộc**

> [Risk (Rủi ro)](./pmp_risk.md), [Risk Appetite & Thresholds](./pmp_risk-appetite.md), [Compliance](./pmp_compliance.md)

Xem thêm: [Qualitative Risk Analysis](./pmp_qualitative-risk.md) (bước 3), [Risk Response - Threats](./pmp_threat.md) (bước 4), [Contingency Plan & Fallback Plan](./pmp_contingency_fallback.md).

### **Stakeholder Need vs. Risk Register**

- Khi vấn đề xuất phát từ việc **chưa hiểu nhu cầu** của stakeholder, hãy tìm hiểu nhu cầu trước. Risk Register là bước sau, không thay thế được bước này.

| | Stakeholder Need (nhu cầu) | Risk Register (sổ đăng ký rủi ro) |
|---|---|---|
| **Bản chất** | Điều stakeholder *thực sự cần* | Các *sự kiện bất định* có thể xảy ra |
| **Trả lời câu hỏi** | "Họ cần gì?" | "Điều gì *có thể* làm lệch kế hoạch?" |
| **Thời điểm** | Làm sớm, làm nền cho kế hoạch | Làm khi đã có kế hoạch cụ thể |
| **Tác dụng** | Loại bỏ nguyên nhân gốc (ví dụ chọn sai hình thức) | Chỉ ghi nhận khả năng, chưa ngăn được |

- **Một điều đã có thể biết trước thì không nên coi là bất định.** Hỏi stakeholder là biết thì hãy hỏi, đừng ghi nó thành rủi ro.

### **Câu hỏi để bạn tự ôn**

1. Viết lại rủi ro *"rủi ro thời tiết"* theo cấu trúc Nguyên nhân – Sự kiện – Tác động.
2. PESTLE gồm những nhóm nào? Áp dụng cho một dự án bạn đang làm.
3. Vì sao Risk Owner phải là **một người** cụ thể?
4. Nếu nguồn lực chỉ nói "tháng sau có thể mình sẽ bận" mà chưa có xung đột cụ thể, bước nào trong lộ trình ở mục 6 là phù hợp trước tiên?
5. Vì sao ghi một issue vào Risk Register có thể làm PM chậm xử lý?
6. Khi team thiếu kiến thức về một mảng, nên dùng kỹ thuật nhận diện nào?
