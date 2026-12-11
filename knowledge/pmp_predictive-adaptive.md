# **Predictive vs. Adaptive Delivery (Tiên đoán & Thích ứng)**

> *Lưu ý: file [pmp_predictive_adaptive.md](./pmp_predictive_adaptive.md) (dấu gạch dưới) là bản ghi chú chi tiết hơn về Iron Triangle và các approach. File này là bản giải thích từ đầu, dành cho người mới bắt đầu.*

## **Hiểu nhanh bằng ví dụ đời thường**

* **Xây một cây cầu:** Bản vẽ phải xong trước, tính toán chính xác, kiểm định rồi mới thi công. Không ai "xây thử một nửa rồi xem cầu có chịu lực không". Sai là rất đắt và nguy hiểm. → **Predictive**.
* **Làm một ứng dụng đặt món mới:** Chưa ai biết sinh viên có thích dùng không, họ cần tính năng nào nhất. Cách khôn ngoan: làm bản nhỏ, cho dùng thử, nghe phản hồi, chỉnh tiếp. → **Adaptive**.

## **Main Knowledge**

### 1. Ba cạnh của Tam giác Sắt (Iron Triangle) bị "đảo ngược"

Mọi dự án có ba ràng buộc: **Phạm vi (Scope)**, **Thời gian (Time)**, **Chi phí (Cost)**. Câu hỏi: *cái nào cố định, cái nào được co giãn?*

|  | **Predictive (Waterfall)** | **Adaptive (Agile)** |
|---|---|---|
| **Phạm vi** | **Cố định** (khóa bằng baseline) | **Linh hoạt**, tiến hóa dần |
| **Thời gian** | Co giãn (có thể trễ) | **Cố định** (Sprint có độ dài cố định) |
| **Chi phí** | Co giãn (có thể vượt) | **Cố định** (đội ngũ ổn định) |

Hình dung:

```
Predictive:   Phạm vi KHÓA  →  Thời gian, Chi phí là biến số
Adaptive:     Thời gian + Chi phí KHÓA  →  Phạm vi là biến số
```

**Ý nghĩa thực tế:** Hết thời gian mà làm chưa xong tất cả?

* Predictive: *"Cứ làm cho xong đủ, trễ cũng được."* (phạm vi giữ nguyên, thời gian tăng).
* Adaptive: *"Giao đúng hạn, thứ gì ít quan trọng nhất thì bỏ hoặc để sau."* (thời gian giữ nguyên, phạm vi giảm).

### 2. Cách bàn giao giá trị

| | **Predictive** | **Adaptive** |
|---|---|---|
| Kiểu giao | **Một lần, nguyên khối** (monolithic release) vào **cuối** dự án | **Nhiều lần, từng phần** (frequent incremental releases) |
| Khách hàng nhận giá trị | Rất muộn | Sớm, ngay sau những vòng đầu |
| Rủi ro | Phát hiện sai hướng khi đã quá muộn | Phát hiện sớm, sửa khi còn rẻ |

### 3. Cách quản lý thay đổi

|  | **Predictive** | **Adaptive** |
|---|---|---|
| Thái độ với thay đổi | **Hạn chế tối đa** | **Chào đón**, kể cả giai đoạn muộn |
| Cách xử lý | Đi qua quy trình **Perform Integrated Change Control (ICC)**, nhiều khi phải **re-baseline** rất phức tạp | Thay đổi được đưa vào **Product Backlog**, xếp thứ tự ưu tiên và làm trong **Sprint kế tiếp** |
| Hệ quả | Ổn định nhưng cứng | Linh hoạt nhưng cần kỷ luật ưu tiên |

### 4. Khi nào dùng cách nào?

| **Predictive phù hợp khi...** | **Adaptive phù hợp khi...** |
|---|---|
| Môi trường **ổn định**, yêu cầu rõ ràng | Thị trường **biến động nhanh** (VUCA) |
| Công nghệ **đã biết rõ**, đã làm nhiều lần | Công nghệ mới, yêu cầu **chưa rõ** |
| **Tuân thủ quy chế cao** (y tế, hàng không, tài chính) | Dự án phần mềm, sản phẩm số |
| **Xây dựng vật lý** (nhà, cầu, đường) | Độ bất định cao về nhu cầu người dùng |
| Khó sửa khi đã làm (đã đổ bê tông thì không "đổ lại" dễ dàng) | Dễ sửa, dễ thử lại, chi phí sai thấp |

### 5. Không phải hai cực, mà là một dải liên tục (Continuum)

Thực tế có nhiều mức nằm giữa hai cực:

```
Predictive ──► Iterative ──► Incremental ──► Agile ──► (và Hybrid kết hợp)
(làm 1 lần)   (lặp để       (giao từng      (lặp +
               làm rõ)       phần)           giao từng phần)
```

| Cách tiếp cận | Yêu cầu | Hoạt động | Cách giao | Tối ưu cho |
|---|---|---|---|---|
| **Predictive** | Cố định | Làm một lần | Một lần ở cuối | Chi phí |
| **Iterative** | Linh hoạt | Lặp lại | Một lần ở cuối | Độ chính xác của giải pháp |
| **Incremental** | Linh hoạt | Làm một lần cho từng phần | Giao từng phần | Tốc độ |
| **Agile** | Linh hoạt | Lặp lại | Giao từng phần | Giá trị cho khách hàng |

Và còn có **Hybrid** (lai): ví dụ lập kế hoạch tổng thể kiểu Waterfall, nhưng phát triển bên trong theo Sprint Agile. Xem [Hybrid Framework](./pmp_hybrid_framework.md).

### 6. Tư duy của PM hiện đại (và của đề thi PMP)

* **Không thiên vị** phương pháp nào. Kỳ thi PMP hiện nay có khoảng một nửa câu hỏi liên quan Agile hoặc Hybrid.
* PM giỏi cần **hiểu cả hai** và **chọn đúng cho từng bối cảnh**, không phải là "fan" của một phương pháp.
* Đây cũng là lý do tồn tại của **Tailoring (cắt may)**, xem [Project Tailoring](./pmp_project-tailoring.md).

### 7. So sánh tổng hợp

| Tiêu chí | **Predictive** | **Adaptive** |
|---|---|---|
| Lập kế hoạch | **Chi tiết ngay từ đầu** | **Vừa đủ**, chi tiết dần theo từng Sprint |
| Phạm vi | Cố định | Linh hoạt |
| Giao hàng | Một lần ở cuối | Thường xuyên, từng phần |
| Phản hồi khách hàng | Ở cuối (và vài mốc nghiệm thu) | Sau mỗi chu kỳ |
| Thay đổi | Tránh, kiểm soát chặt | Chào đón |
| Vai trò PM | Kiểm soát kế hoạch | Phục vụ đội (servant leader), loại bỏ trở ngại |
| Rủi ro lớn nhất | Giao thứ khách không còn cần | Phạm vi phình to, thiếu tầm nhìn tổng thể |

### 8. Lựa chọn Development Approach

#### 8.1: DELIVERIES (Đặc tính của Sản phẩm bàn giao)

> Nhóm tiêu chí này trả lời câu hỏi: **"Sản phẩm chúng ta đang chế tạo có tính chất vật lý và yêu cầu kỹ thuật như thế nào?"**

1. Mức độ đổi mới sáng tạo (Degree of innovation of change needed)
	*   **Mức độ thấp (Low/None):** Chọn **Predictive**. Khi sản phẩm đã quá quen thuộc (như xây một ngôi nhà cấp 4 tiêu chuẩn), quy trình đã được chuẩn hóa, không cần sáng tạo thêm.
	*   **Mức độ cao (High):** Chọn **Adaptive (Agile)**. Khi dự án mang tính đột phá, đổi mới sáng tạo (R&D, thiết kế một app AI tự hành). Bạn cần làm thử, sai và sửa liên tục để tìm ra con đường đúng.

2. Tính ổn định và chắc chắn của Yêu cầu (Stability or certainty of Requirement)
	*   **Ổn định cao (Stable/Certain):** Chọn **Predictive**. Yêu cầu rõ ràng 100% từ đầu và không thay đổi (ví dụ: lắp đặt hệ thống đường ống nước theo quy chuẩn kỹ thuật).
	*   **Biến động liên tục (Dynamic/Emergent):** Chọn **Adaptive (Agile)**. Yêu cầu cực kỳ mơ hồ lúc khởi đầu và tiến hóa dần qua trải nghiệm của người dùng.

3. Độ dễ dàng khi thay đổi (Ease of change)
	* **Rất khó và đắt đỏ (Difficult/High cost of change):** Chọn **Predictive**. Đối với sản phẩm vật lý, phần cứng (phun bê tông móng cầu, đúc vỏ máy bay). Sai một ly đi một tỷ, nên mọi thứ phải chuẩn từ đầu.
	*   **Dễ dàng và rẻ (Easy/Low cost of change):** Chọn **Adaptive (Agile)**. Đối với sản phẩm kỹ thuật số, phần mềm. Bạn có thể dễ dàng sửa code, tinh chỉnh giao diện nút bấm mà không tốn quá nhiều chi phí.

4. Yêu cầu về rủi ro và an toàn (Risk or safety requirements)
	*   **An toàn tối cao (Life-critical/High-risk):** Chọn **Predictive**. Các dự án y tế, hàng không vũ trụ đòi hỏi quy trình kiểm định, ký duyệt (sign-off) ngặt nghèo, tuần tự từng bước.
	*   **Rủi ro bình thường:** Chọn **Adaptive (Agile)**. Cho phép áp dụng triết lý "Fail fast, learn faster" (Thất bại sớm để học hỏi sớm) để tiết kiệm tài nguyên.

5. Cơ chế nhận phản hồi (Feedback)
	*   **Định kỳ theo cột mốc (Milestones):** Chọn **Predictive**. Khách hàng chỉ kiểm tra sản phẩm tại các buổi nghiệm thu lớn (Phase Gates).
	*   **Liên tục và trực tiếp (Continuous):** Chọn **Adaptive (Agile)**. Khách hàng tham gia sâu sát hàng ngày và đánh giá sản phẩm chạy được sau mỗi Sprint (Sprint Review).

6. Quy chế và Pháp lý bắt buộc (Regulations)
	*   **Ràng buộc nghiêm ngặt (Strict compliance):** Chọn **Predictive** hoặc **Hybrid (mô hình Water-Scrum-Fall)**. Việc tuân thủ pháp luật, bảo mật dữ liệu đòi hỏi hồ sơ tài liệu đầy đủ và quy trình kiểm toán tuân thủ (Compliance Audit) độc lập, tuần tự để đảm bảo pháp lý an toàn.


#### 8.2: PROJECT (Đặc tính của Dự án)

> Nhóm tiêu chí này trả lời câu hỏi: **"Bối cảnh vận hành, con người và ràng buộc của dự án này là gì?"**

1. Sự tham gia của khách hàng (More or less stakeholder/customer involvement)
	*   **Tham gia ít (Low involvement):** Chọn **Predictive**. Khách hàng bận rộn, chỉ muốn ký hợp đồng lúc đầu và nhận bàn giao kết quả ở cuối dự án.
	*   **Tham gia nhiều và liên tục (Daily collaboration):** Chọn **Adaptive (Agile)**. Khách hàng/Product Owner sẵn sàng làm việc hàng ngày với đội kỹ thuật để định hình sản phẩm.

2. Ràng buộc về Tiến độ (Schedule constraints)
	*   **Hạn chót cứng của thị trường (Hard deadline):** Chọn **Agile** hoặc **Hybrid**. Khóa cứng thời gian (Timeboxed) và chủ động cắt tỉa phạm vi (Scope) để đảm bảo bàn giao đúng hạn.
	*   **Tiến độ linh hoạt:** Chọn **Predictive** hoặc **Iterative**. Cho phép làm đi làm lại cho đến khi giải pháp đạt mức độ hoàn hảo.

3. Sự bất định về tài chính (Financing uncertainty)
	*   **Ngân sách cố định, một cục (Fixed Budget):** Chọn **Predictive**. Đòi hỏi ước lượng chi tiết từ dưới lên (Bottom-up) để bảo vệ đường cơ sở chi phí.
	*   **Ngân sách linh hoạt/Theo giai đoạn (Dynamic funding):** Chọn **Adaptive**. Nhà đầu tư cấp vốn dần dựa trên giá trị thực tế của các sản phẩm bàn giao (Increments) qua từng chu kỳ.

4. Quy mô và độ phức tạp của dự án (Project size and complexity)
	*   **Quy mô khổng lồ, đa tầng (Monolithic):** Chọn **Predictive** hoặc **Hybrid**.
	*   **Cực kỳ phức tạp nhưng quy mô vừa phải:** Chọn **Adaptive**. Giúp chia nhỏ bài toán để xử lý thực nghiệm, kiểm soát rủi ro cuốn chiếu.

5. Kinh nghiệm và kỹ năng của đội ngũ (Team experience and skills)
	*   **Đội ngũ quen làm việc tuần tự, thiếu tư duy Agile:** Chọn **Predictive** hoặc chuyển đổi dần qua **Hybrid** để làm quen.
	*   **Đội ngũ liên chức năng (Cross-functional), có kỹ năng chữ T và tự chủ cao:** Chọn **Adaptive (Agile)**.

6. Các mối quan hệ phụ thuộc (Interdependencies)
	*   **Phụ thuộc tuần tự, cứng (Task-logic):** Chọn **Predictive**. Sử dụng Phương pháp Đường găng (CPM) để quản lý các tác vụ buộc phải làm tuần tự (ví dụ: Đào móng ➡️ Xây tường ➡️ Lợp mái).
	*   **Phụ thuộc lỏng (Decoupled):** Chọn **Adaptive**. Các tính năng hoạt động độc lập (INVEST), cho phép team tự do phân chia và làm song song.

#### 8.3: ORGANIZATION (Đặc tính của Tổ chức)

> Nhóm tiêu chí này trả lời câu hỏi: **"Môi trường doanh nghiệp và văn hóa công ty có hỗ trợ phương pháp này không?"**

1. Cơ cấu tổ chức (Organizational structure)
	*   **Cơ cấu chức năng, nặng tính phân cấp (Functional):** Phù hợp với **Predictive**. PM đóng vai trò điều phối viên.
	*   **Cơ cấu hướng dự án, phẳng, linh hoạt (PBO - Project-Based):** Cực kỳ tối ưu cho **Adaptive (Agile)**.

2. Văn hóa doanh nghiệp (Culture)
	*   **Mệnh lệnh và Kiểm soát (Command-and-Control, micromanagement):** Buộc phải chạy **Predictive**.
	*   **An toàn tâm lý, tin tưởng và trao quyền (Psychological safety & Empowerment):** Là "đất diễn" bắt buộc phải có của **Adaptive/Servant Leadership**.

3. Năng lực của tổ chức (Organizational capability)
	*   **Chưa từng làm Agile:** Bắt buộc bắt đầu bằng **Predictive** hoặc áp dụng các kỹ thuật Agile cơ bản (như họp Stand-up, bảng Kanban) vào Waterfall để nâng cấp dần.

4. Quy mô và địa điểm của đội ngũ dự án (Project team size and location)
	*   **Quân số lớn, phân tán toàn cầu (Distributed Virtual Teams):** Ưu tiên **Predictive** hoặc **Hybrid** để đảm bảo quản trị.
	*   **Nhóm nhỏ (3-12 người), co-location (ngồi cùng phòng):** Chọn **Adaptive (Agile)** để tối ưu hóa giao tiếp thẩm thấu.

#### 8.4: DELIVERY CADENCE (Nhịp độ bàn giao giá trị)

> Tiêu chí này giúp định hình: **"Chúng ta sẽ mang sản phẩm đến tay khách hàng theo nhịp điệu nào?"**

```
┌────────────────────────────────────────────────────────────────────────┐
│                        NHỊP ĐỘ BÀN GIAO (CADENCE)                      │
├───────────────────┬────────────────────────────────────────────────────┤
│ Single Delivery   │ Bàn giao 1 lần duy nhất ở cuối dự án (Predictive/  │
│                   │ Iterative)                                         │
├───────────────────┼────────────────────────────────────────────────────┤
│ Multiple Deliveries│ Chia nhỏ thành nhiều phần tăng trưởng để giao dần │
│                   │ (Incremental)                                      │
├───────────────────┼────────────────────────────────────────────────────┤
│ Periodic Deliveries│ Bàn giao đều đặn theo chu kỳ cố định (Agile)      │
├───────────────────┼────────────────────────────────────────────────────┤
│ Continue Delivery │ Bàn giao liên tục ngay khi làm xong (Kanban/Flow)  │
└───────────────────┴────────────────────────────────────────────────────┘
```

1.  **Bàn giao một lần duy nhất (A single delivery):** 
	*   *Sản phẩm:* Công trình cầu đường, kịch bản chương trình hoàn chỉnh.
  *   *Phương pháp:* **Predictive** hoặc **Iterative** (Làm đi làm lại để sửa lỗi nhưng chỉ bàn giao một lần duy nhất ở cuối).
2.  **Bàn giao nhiều lần/nhiều cấu phần (Multiple deliveries/components):**
	*   *Sản phẩm:* Đóng gói 1.000 phần quà theo đợt, nâng cấp tính năng phần mềm.
  *   *Phương pháp:* **Incremental** (Tập trung vào tốc độ bàn giao sớm từng mảnh độc lập).
3.  **Bàn giao định kỳ theo lịch cố định (Periodic deliveries on a regular schedule):**
	*   *Sản phẩm:* Các bản cập nhật ứng dụng điện thoại (vào ngày 15 hàng tháng).
  *   *Phương pháp:* **Adaptive (Agile / Sprints)**. Tận dụng nhịp tim (Cadence) thời gian cố định để rèn luyện thói quen và kỷ luật cho team.
4.  **Bàn giao liên tục (Continuous delivery):**
  *   *Sản phẩm:* Dịch vụ hỗ trợ kỹ thuật, DevOps, sửa lỗi khẩn cấp.
	*   *Phương pháp:* **Flow-based Agile (Kanban / Scrumban)**. Không có Sprint, việc nào vào trước - xong trước - deploy ngay lập tức để tối ưu hóa hiệu suất dòng chảy.

## Additional

## **Additional**

### **Điều kiện phụ thuộc**

> [Project Constraints](./pmp_project_constraint.md) (Tam giác ràng buộc), [Scope Creep](./pmp_scope-creep.md), [Integrated Change Control](./pmp_icc.md)

Xem thêm: [Iterative & Incremental Delivery](./pmp_iterative-incremental.md), [Project Tailoring](./pmp_project-tailoring.md), [Hybrid Framework](./pmp_hybrid_framework.md).

### **Ví dụ thực tế**

| Dự án | Nên chọn | Vì sao |
|---|---|---|
| Xây tòa nhà thư viện mới cho trường | **Predictive** | Phạm vi rõ, thay đổi tốn kém, quy chuẩn an toàn nghiêm ngặt |
| App kết nối sinh viên với gia sư (chưa rõ thị trường) | **Adaptive** | Cần thử nghiệm và học từ người dùng thật |
| Hệ thống đồng hồ thông minh (phần cứng + phần mềm) | **Hybrid** | Phần cứng chuỗi cung ứng cố định (Predictive), phần mềm ứng dụng cần linh hoạt (Agile) |

### **Câu hỏi để bạn tự ôn**

1. Trong Predictive, cạnh nào của Tam giác Sắt bị khóa? Trong Adaptive thì sao?
2. Vì sao xây cầu thường dùng Predictive còn làm app mới thường dùng Adaptive?
3. Khách hàng muốn thay đổi yêu cầu ở giữa dự án. Quy trình xử lý của hai cách khác nhau thế nào?
4. Vì sao nói Predictive và Adaptive là một "dải liên tục" chứ không phải hai lựa chọn tách rời?
5. Chọn một dự án của lớp/bạn bè và giải thích bạn sẽ chọn approach nào, tại sao.

