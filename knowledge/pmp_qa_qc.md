# **Quality Assurance vs. Quality Control (Đảm bảo chất lượng vs. Kiểm soát chất lượng): Quy trình ngăn ngừa lỗi (QA) và quy trình phát hiện lỗi (QC) trên sản phẩm.**

## **Main Knowledge**

### Bức tranh tổng thể: 3 quy trình Quản lý Chất lượng (PMBOK 6)

```
[ Plan Quality Management ] ──► [ Manage Quality (QA) ] ──► [ Control Quality (QC) ]
   (Planning)                     (Executing)                 (Monitoring & Controlling)
   Đặt ra "chuẩn"                 Làm đúng quy trình          Kiểm tra sản phẩm có đạt chuẩn
```

- **Plan Quality Management:** Xác định **yêu cầu, tiêu chuẩn chất lượng** và **Quality Metrics** (chỉ số đo lường), ghi vào **Quality Management Plan**. Đây là "thước đo" mà QA và QC dùng.
- **Trách nhiệm:** Chất lượng là trách nhiệm của **mọi người** trong dự án. **PM chịu trách nhiệm cuối cùng** về chất lượng của dự án; **Senior Management** chịu trách nhiệm về chất lượng của **toàn tổ chức**.

#### (!) Quality Metrics: nền móng của mọi hoạt động chất lượng

- **Quality Metric** mô tả **cụ thể** một thuộc tính của sản phẩm hoặc quy trình và **cách đo** nó, kèm **ngưỡng chấp nhận** (*tolerance*). VD: *"Tỷ lệ máy lỗi ≤ 1% mỗi lô"*, *"Thời gian phản hồi ≤ 2 giây"*, *"100% hồ sơ có chữ ký kiểm định"*.
- **Đặt mục tiêu cho từng giai đoạn / deliverable**, không chỉ một mục tiêu chung cho cả dự án ➔ lệch chuẩn được phát hiện ngay tại giai đoạn đó, khi còn rẻ để sửa.
- **"Không đo được thì không cải tiến được."** Muốn **quản lý cải tiến chất lượng**, trước hết phải có thước đo để biết đang ở đâu và tiến bộ bao nhiêu. Audit (QA) hay Inspection (QC) đều cần metrics để **so sánh với cái gì**.
- **Ngành bị quản lý chặt** (*regulated*: y tế, dược, môi trường, hàng không...): metrics phải **gắn trực tiếp với tiêu chuẩn của cơ quan quản lý**, vì đó chính là "yêu cầu" mà sản phẩm phải đáp ứng và là bằng chứng khi bị thanh tra.

#### Vòng cải tiến chất lượng (Quality Improvement Loop)

```
[ 1. Đặt Metrics & mục tiêu ] ➔ [ 2. Làm theo quy trình (QA) ] ➔ [ 3. Đo trên sản phẩm (QC) ] ➔ [ 4. Phân tích nguyên nhân gốc ] ➔ [ 5. Cải tiến quy trình (QA) ] ─┐
      (Plan Quality)                                                                                                                                           │
            ▲──────────────────────────────────── cập nhật Quality Management Plan / Metrics nếu cần ◄─────────────────────────────────────────────────────────────┘
```

- **Thứ tự quan trọng:** **Đo trước (QC) ➔ hiểu nguyên nhân ➔ rồi mới cải tiến (QA).** Chưa có dữ liệu thì chưa thể kết luận "có cần cải tiến không" hay "cải tiến chỗ nào".
- Câu hỏi về **"managing quality improvements"** ➔ hướng đến **nền móng của vòng lặp** (metrics và mục tiêu rõ ràng), không phải một hoạt động đơn lẻ như audit hay theo dõi lỗi.

### Quality Assurance (QA) - Manage Quality

- **Quality Assurance (QA)** là một quy trình quản lý mang tính **chủ động (proactive)** và **hướng quy trình (process-oriented)**. 
	- Mục tiêu của QA không phải là đi tìm xem sản phẩm bị lỗi ở đâu, mà là **bảo đảm các phương pháp, tiêu chuẩn và quy trình làm việc được thực hiện đúng cách ngay từ đầu để NGĂN NGỪA LỖI (prevent defects)** và **tăng xác suất đạt mục tiêu chất lượng**.
- Câu hỏi QA luôn đặt ra: *"Chúng ta có đang làm việc theo ĐÚNG QUY TRÌNH, và quy trình đó có hiệu quả không?"* (*Are we using the right processes, and are they working?*).

- **(!) Manage Quality rộng hơn QA:** Từ PMBOK 6, quy trình được đổi tên từ *Perform Quality Assurance* thành **Manage Quality**. Ngoài QA (audit quy trình), Manage Quality còn bao gồm:
	- **Biến Quality Management Plan thành các hoạt động chất lượng cụ thể** mà team thực hiện hằng ngày.
	- **Cải tiến quy trình liên tục** (*Continuous Improvement*, PDCA, Six Sigma...).
	- **Thiết kế cho chất lượng** (*Design for X*), giải quyết vấn đề (*Problem Solving*), phân tích nguyên nhân gốc (*Root Cause Analysis*).
	- Đầu ra tiêu biểu: **Quality Reports**, **Test and Evaluation Documents** (tài liệu, checklist để QC dùng), **Change Requests** (khi cần cải tiến quy trình).

- **Thời điểm:** Diễn ra **xuyên suốt** quá trình thực thi, từ khi bắt đầu làm ra sản phẩm cho đến khi kết thúc.
	- **Bản chất:** Là một thói quen vận hành hàng ngày nhằm đảm bảo **"quy trình sai được phát hiện và sửa trước khi nó tạo ra sản phẩm lỗi"**.

1. **Nguyên lý "Phòng ngừa hơn Kiểm tra" (Prevention over Inspection):** Chi phí để đào tạo nhân sự và chuẩn hóa quy trình (*Prevention Costs*) **thường rẻ hơn rất nhiều** so với chi phí đập đi làm lại hoặc khắc phục hậu quả khi sản phẩm bị lỗi (*Failure Costs*). Chất lượng phải được **"xây vào" (built-in)** sản phẩm, không thể "kiểm tra vào" (inspected-in) ở cuối.
2. **Triết lý "Làm đúng ngay từ đầu" (DIRFT - Do It Right the First Time):** Thiết kế quy trình tốt giúp giảm tối đa lỗi ngay từ lần thực hiện đầu tiên, bảo vệ tiến độ và ngân sách dự án.

> ⚠️ **QA không thay thế được QC.** QA làm **giảm** số lỗi, nhưng không thể bảo đảm **0 lỗi**. Vẫn cần QC để kiểm tra sản phẩm thực tế. Hai quy trình **bổ trợ** cho nhau, không phải "chọn một trong hai".

#### Gold Plating vs. Scope Creep

> Gold Plating thường bị nhắc trong chủ đề chất lượng vì team hay nhầm "làm thêm cho xịn" là "chất lượng cao". **Theo PMI, chất lượng = đáp ứng ĐÚNG yêu cầu, không phải vượt yêu cầu.** Chi tiết xem `pmp_scope-creep.md`.

| Tiêu chí | Mạ vàng (Gold Plating) | Phình đại phạm vi (Scope Creep) |
| :--- | :--- | :--- |
| **Ai là người khởi xướng?** | **Team dự án / PM tự ý làm thêm**. | **Bất kỳ ai**: thường là Khách hàng / Stakeholders, nhưng cũng có thể từ Sponsor, PM hay chính team. |
| **Khách hàng có yêu cầu không?** | **KHÔNG.** Khách hàng không hề yêu cầu tính năng đó. | **Có người yêu cầu**, nhưng thay đổi được đưa vào **không qua Change Control (ICC)** và không điều chỉnh thời gian, chi phí, nguồn lực. |
| **Động cơ thực hiện** | Team nghĩ "làm thế này cho đẹp/xịn" nhằm **làm hài lòng khách hàng** hoặc thể hiện tay nghề. | Yêu cầu mập mờ, nể nang nhận lời "tiện tay làm thêm", thiếu quy trình kiểm soát thay đổi. |
| **Tác động** | Tốn thêm thời gian, chi phí mà **không tạo giá trị được thỏa thuận**; tính năng không có trong yêu cầu nên **không có tiêu chí và kịch bản kiểm thử**, dễ gây lỗi lọt (*escaped defects*). | Đội ngũ bị phân tán nguồn lực, kiệt sức, trễ hạn và vỡ ngân sách. |

- **Dev tự ý làm thêm tặng/khoe tay nghề** (khách không hề hỏi xin) ➔ **Gold Plating**
   1. **"Đội ngũ phát triển tự ý thêm"** ➔ Hành vi chủ động phát sinh từ **nội bộ team**, không phải do yêu cầu từ bên ngoài.
   2. **"Nhằm làm hài lòng khách hàng" (trong khi không có trong yêu cầu)** ➔ Đây chính là bản chất của **Gold Plating**.
   3. **"Gây rủi ro cho chất lượng"** ➔ Tính năng không có trong tài liệu yêu cầu (SRS), nên **không có tiêu chí nghiệm thu và kịch bản kiểm thử** để QC kiểm tra. Sản phẩm mang theo rủi ro tiềm ẩn.
   4. **Cách xử lý của PM:** Không âm thầm giữ lại. Đưa vào **ICC** để đánh giá tác động; nếu không được duyệt thì phải gỡ bỏ.
- **Có người yêu cầu thêm, nhưng đưa vào làm "chui"** (không điều chỉnh Thời gian & Chi phí, không qua ICC) ➔ **Scope Creep**


### Quality Control (QC) - Control Quality

- **QC (Control Quality)** là quy trình mang tính **phản ứng (reactive)** và **hướng sản phẩm (product-oriented)**. 
	- QC **giám sát và ghi nhận kết quả** của các hoạt động chất lượng: **kiểm tra, đo lường, thử nghiệm sản phẩm đầu ra thực tế (Deliverables)** so với tiêu chuẩn trong Quality Management Plan, nhằm **phát hiện lỗi (identify defects)** và **tìm nguyên nhân** trước khi bàn giao cho khách hàng hay Sponsor.

- Câu hỏi mà QC luôn đặt ra: *"Sản phẩm làm ra có đạt tiêu chuẩn kỹ thuật và đúng đặc tả không?"* (*Is the deliverable correct and does it meet the requirements/specifications?*). Đây là **Verification** (kiểm định nội bộ).

- **Thời điểm:** QC được thực hiện **lặp đi lặp lại xuyên suốt dự án**, **mỗi khi** một công việc hoặc một deliverable hoàn thành, hoặc tại các mốc kiểm định (*Inspection gates*). **Không phải** chỉ kiểm tra một lần trên sản phẩm cuối cùng.
	- **Bản chất:** Là một điểm dừng nghiệm thu kỹ thuật nhằm đảm bảo **"không có sản phẩm lỗi nào được đi tiếp"**.

- **(!) Hai công cụ "chủ lực" của QC:**
	- **Inspection (Kiểm tra trực tiếp):** Xem xét, đo đạc, thử nghiệm **trực tiếp** sản phẩm để xác định nó **có đạt yêu cầu không** và **lỗi nằm ở đâu, nặng đến mức nào**.
	- **Statistical Sampling (Lấy mẫu thống kê):** Chọn một **mẫu đại diện** từ cả lô để kiểm tra, rồi **suy ra chất lượng của cả lô**. Dùng khi kiểm tra 100% quá tốn kém, mất thời gian, hoặc là kiểm tra phá hủy (*destructive testing*). Kế hoạch lấy mẫu (bao nhiêu, tần suất) được xác định từ Plan Quality Management.
	- **Khi nào dùng?** Đã có **deliverable / lô sản phẩm thực tế** và cần trả lời: *"Lỗi ảnh hưởng đến cả lô thế nào? Lô có đạt yêu cầu chất lượng không?"* ➔ Inspection + Statistical Sampling, **không phải** audit quy trình.
	- *VD:* Test 20 máy thấy 3 máy lỗi (15%) ➔ chưa đủ để kết luận về cả lô ➔ lấy mẫu thống kê để ước lượng tỷ lệ lỗi thật, inspection máy lỗi để xác định bản chất lỗi ➔ so với Quality Metrics ➔ máy đạt thành **Verified Deliverables**, máy không đạt tạo **CR: Defect Repair** ➔ dữ liệu đó là đầu vào cho **Root Cause Analysis**.

- **Ngoài sản phẩm, QC còn kiểm tra:** việc triển khai các **Approved Change Requests** đã đúng như được phê duyệt hay chưa (liên kết với ICC, xem `pmp_icc.md`).

- **Đầu ra tiêu biểu:** **Quality Control Measurements** (kết quả đo), **Verified Deliverables**, **Work Performance Information**, **Change Requests** (VD: Defect Repair).

#### Luồng bàn giao chuẩn PMP: QC ➔ Verified Deliverable ➔ Validate Scope

```
[ Direct and Manage Project Work ] ──► [ Deliverables (Sản phẩm làm xong) ]
                                                    │
                                                    ▼
                                        [ QC (Control Quality) ] ──(Phát hiện lỗi?)──► [ CR: Defect Repair ] ──► [ ICC ] ──► (sửa xong ➔ QC kiểm tra lại)
                                                    │ (Đạt tiêu chuẩn)
                                                    ▼
                                    [ Verified Deliverables (Đã qua QC) ]
                                                    │
                                                    ▼
                         [ Validate Scope (Khách hàng/Sponsor nghiệm thu) ] ──(Không chấp nhận?)──► [ CR: Defect Repair ]
                                                    │ (Chấp nhận)
                                                    ▼
                                    [ Accepted Deliverables (Đã ký nghiệm thu) ]
                                                    │
                                                    ▼
                                         [ Close Project or Phase ]
```

1. **QC kiểm định kỹ thuật (Verification):** Sản phẩm làm xong phải đi qua QC. 
	- **Ai thực hiện?** Đội ngũ nội bộ của dự án (Đội QC, Kỹ thuật viên).
	- **Hành động:** Kiểm tra, đo đạc, test thử sản phẩm dựa trên các tiêu chuẩn và **Quality Metrics** đã đề ra trong Quality Management Plan.
	- **Kết quả đầu ra:** **Verified Deliverables (Sản phẩm đã qua kiểm định kỹ thuật)**.

2. **Validate Scope nghiệm thu chính thức (Validation):** PM cùng Khách hàng / Sponsor (Thầy Bí thư) xem xét **Verified Deliverables**.
	- **Ai thực hiện?** **Khách hàng / Sponsor** nghiệm thu, PM điều phối.
	- **Hành động:** Khách hàng đối chiếu sản phẩm với **tiêu chí nghiệm thu (Acceptance Criteria)** trong Scope Baseline (Scope Statement, WBS, WBS Dictionary) và tài liệu yêu cầu. Căn cứ là **tiêu chí đã thỏa thuận**, không phải cảm giác "thích hay không thích".
	- **Kết quả đầu ra:** **Accepted Deliverables (Sản phẩm đã được nghiệm thu chính thức)**. Deliverable không được chấp nhận ➔ ghi nhận lý do và tạo **Change Request (Defect Repair)**.
	- **Thời điểm:** Validate Scope cũng diễn ra **định kỳ** suốt dự án (sau mỗi deliverable/giai đoạn), không chỉ ở cuối.

- QC thường được thực hiện **trước** Validate Scope (Để KH nghiệm thu kết quả cuối, có thể song song)
   - => PM **không** mang sản phẩm chưa qua QC đi trình khách hàng nghiệm thu.
> - **QC = Verification** (đúng đặc tả, nội bộ kiểm) ➔ **Validate Scope = Validation** (khách hàng chấp nhận). Đề thi rất hay đánh tráo hai khái niệm này.

```txt
Deliverables => QC (Verification - kiểm tra kỹ thuật) => Verified Deliverables => Validate Scope (Validation - khách hàng nghiệm thu) => Accepted Deliverables => Close Project or Phase
```

---

### So sánh "Song kiếm hợp bích": QA vs. QC

| Tiêu chí | QA (Manage Quality) | QC (Control Quality) |
| :--- | :--- | :--- |
| **Nhóm quy trình** | **Executing** | **Monitoring & Controlling** |
| **Trọng tâm** | **HƯỚNG QUY TRÌNH** (*Process-oriented*) | **HƯỚNG SẢN PHẨM** (*Product-oriented*) |
| **Thái độ** | **Chủ động** (*Proactive*) – Xây dựng từ trước | **Phản ứng** (*Reactive*) – Kiểm tra sau khi một phần việc làm xong |
| **Mục tiêu** | **Ngăn ngừa lỗi** (*Prevent defects*) | **Phát hiện lỗi** (*Identify defects*) và xác nhận deliverable đạt chuẩn |
| **Hành động** | Audit quy trình, đào tạo nhân sự, chuẩn hóa mẫu biểu, cải tiến quy trình | Inspection, Testing, đo đạc, Statistical Sampling, Control Charts |
| **Thời điểm** | Xuyên suốt quá trình thực thi | Lặp lại mỗi khi một deliverable / phần việc hoàn thành |
| **Đầu ra tiêu biểu** | Quality Reports, Test & Evaluation Documents | Quality Control Measurements, **Verified Deliverables** |
| **Chi phí chất lượng (CoQ)** | Gắn chủ yếu với **Chi phí phòng ngừa** (*Prevention Costs*) | Gắn chủ yếu với **Chi phí đánh giá** (*Appraisal Costs*) |

### Tư duy QA/QC không chỉ dành cho sản phẩm: áp dụng cho thông tin & tài liệu dự án

- Thông tin của dự án (thư mục chung, dashboard, bảng Kanban, báo cáo tiến độ, Risk Register...) cũng là một **"sản phẩm"** mà stakeholder sử dụng. Nó cũng có **yêu cầu chất lượng** riêng: **đầy đủ, chính xác, cập nhật**.
- Vì vậy nguyên lý **"Phòng ngừa hơn Kiểm tra"** cũng áp dụng được cho thông tin:

| | **Cách QC (kiểm tra trước khi đưa ra)** | **Cách QA (xây quy trình để luôn đúng)** |
|---|---|---|
| **Hành động** | PM **rà soát** thư mục/báo cáo **mỗi khi** có người cần xem | Đặt **quy trình cập nhật định kỳ**: ai cập nhật, cái gì, khi nào (VD: Burndown cập nhật cuối mỗi ngày, trạng thái cập nhật sau Daily Stand-up) |
| **Hiệu quả** | Đúng **tại thời điểm** được kiểm tra | Đúng **vào mọi thời điểm** |
| **Khi có yêu cầu đột xuất** | Phải chờ PM rà soát, bổ sung ➔ thông tin đến chậm | Stakeholder tự vào xem ngay, thông tin đã sẵn sàng |
| **Vai trò của PM** | PM thành **"nút thắt cổ chai"** của luồng thông tin | Thông tin **tự chảy** đến người cần (đúng tinh thần **Information Radiator**, xem [Agile Metrics](./pmp_agile-metrics.md)) |
| **Phòng ngừa lần sau?** | **Không**: lần sau không rà soát thì lại thiếu | **Có**: quy trình chạy liên tục, không phụ thuộc trí nhớ của ai |

- **Định nghĩa "chất lượng" cho thông tin dự án** (giống Quality Metrics cho sản phẩm):
	- **Đầy đủ:** có đủ các tài liệu stakeholder cần (tiến độ iteration hiện tại, blocker, rủi ro, quyết định gần nhất).
	- **Chính xác:** khớp với thực tế đang diễn ra.
	- **Cập nhật:** *"Số liệu cũ còn tệ hơn không có số liệu"*, vì nó khiến người xem ra quyết định sai.
	- **Dễ hiểu:** người xem tự hiểu được mà không cần PM giải thích.

#### Bài học từ đề thi

> *Lãnh đạo hỏi cập nhật đột xuất về iteration hiện tại. PM chỉ họ vào thư mục chung của dự án. Lãnh đạo thấy thiếu thông tin quan trọng, không nắm được tình hình thời gian thực. PM lẽ ra nên làm gì để phòng ngừa?*

- **Đáp án đúng:** *Thiết lập quy trình cập nhật thư mục dự án thường xuyên để các tài liệu luôn chính xác và mới nhất.* ➔ Đây là tư duy **QA**: xây quy trình để thông tin **luôn đúng**, phòng ngừa từ gốc.

| Đáp án sai | Vì sao sai |
|---|---|
| PM **tự rà soát kỹ** thư mục trước khi chia sẻ | Tư duy **QC**: chỉ kiểm tra cho đúng **lần này**. Không ngăn được lần sau, không hợp với yêu cầu đột xuất |
| Yêu cầu **team rà soát, cập nhật** thư mục trước khi cho lãnh đạo xem | Vẫn là **kiểm tra một lần** trước khi chia sẻ, chỉ đổi người làm. Thông tin vẫn không luôn cập nhật |
| **Họp** với lãnh đạo và team để làm rõ chỗ thiếu | **Xử lý sau khi** vấn đề đã xảy ra, không phải phòng ngừa. Đề hỏi *"lẽ ra nên làm gì để ngăn chặn"* |

- **Từ khóa nhận diện:** *"to prevent this situation"* + *"ad-hoc"* + *"real-time"* ➔ chọn đáp án tạo ra **quy trình liên tục** (QA), không chọn đáp án **kiểm tra một lần** (QC).

--- 

## **Additional**

### **Điều kiện phụ thuộc**

> *WBS, Project Constraints, Quality Management Plan* (Chất lượng được kiểm soát dựa trên các tiêu chuẩn và Quality Metrics trong Quality Management Plan, áp dụng vào từng Deliverable/Work Package của WBS)

### Bẫy thường gặp trong đề thi PMP

| Tình huống | Đáp án hướng đến |
| --- | --- |
| *"Team không làm theo quy trình / quy trình đang không hiệu quả"* | **QA / Manage Quality** (Quality Audit, cải tiến quy trình) |
| *"Kiểm tra deliverable có đạt chuẩn trước khi bàn giao"* | **QC / Control Quality** (Inspection, Testing) |
| *"Khách hàng ký chấp nhận sản phẩm"* | **Validate Scope** (không phải QC) |
| *"Lỗi lặp đi lặp lại nhiều lần"* | Không chỉ sửa từng lỗi (QC) mà phải **tìm nguyên nhân gốc** (Root Cause Analysis) và **sửa quy trình** (QA). Nhưng nếu **chưa rõ mức độ ảnh hưởng của lỗi**, bước đầu tiên vẫn là **đo bằng QC** |
| *"Lô sản phẩm đang test, lỗi xuất hiện ở X/Y mẫu, team chưa rõ ảnh hưởng đến cả lô"* | **Inspection + Statistical Sampling** (QC) ➔ không phải audit tuân thủ Quality Management Plan (QA) |
| *"Cần nhấn mạnh điều gì để quản lý cải tiến chất lượng"* (nhất là ngành bị quản lý chặt) | **Thiết lập Quality Metrics và mục tiêu rõ ràng cho từng giai đoạn**, gắn với tiêu chuẩn quy định |
| Đáp án *"audit thường xuyên + theo dõi lỗi để phát hiện và xử lý vấn đề"* | Là hoạt động **phản ứng**, chạy **trên nền** metrics. Không phải là nền móng của cải tiến chất lượng |
| Đáp án *"giao trách nhiệm QC cho một thành viên"* | **Sai**: chất lượng là trách nhiệm của mọi người, PM chịu trách nhiệm cuối cùng |
| Đáp án *"phát hành nhanh rồi dựa vào phản hồi khách hàng để sửa"* (ngành bị quản lý chặt) | **Sai**: để lỗi đến tay khách hàng là **External Failure** và vi phạm tuân thủ |
| *"Team làm thêm tính năng khách không yêu cầu để gây ấn tượng"* | **Gold Plating** ➔ không được khuyến khích; đưa vào ICC |
| *"Sản phẩm 'chất lượng thấp' vs. 'cấp độ thấp'"* | **Low Grade** có thể chấp nhận được; **Low Quality** thì **không bao giờ** chấp nhận được (xem phần Additional) |
| *"Thư mục / dashboard / báo cáo dự án thiếu hoặc cũ. PM lẽ ra nên làm gì để phòng ngừa?"* | **Quy trình cập nhật định kỳ** (QA), không phải "rà soát trước khi chia sẻ" (QC một lần) |

### Quality vs. Grade

- **Quality (Chất lượng):** Mức độ sản phẩm **đáp ứng yêu cầu** đã thỏa thuận. Chất lượng thấp = **có lỗi, không đạt yêu cầu** ➔ **luôn là vấn đề**.
- **Grade (Cấp độ):** Hạng mục **đặc tính kỹ thuật** của sản phẩm cùng công năng (VD: loa thường và loa cao cấp). Cấp độ thấp **có thể chấp nhận được** nếu đúng yêu cầu.
- *Ví dụ ở Nhạc hội:* Thuê loa **phổ thông** (low grade) nhưng phát tiếng rõ, không rè ➔ **chấp nhận được**. Thuê loa **cao cấp** (high grade) nhưng bị rè suốt đêm diễn ➔ **chất lượng thấp, không chấp nhận được**.

### Công cụ thường gặp (ITTO rút gọn)

| Manage Quality (QA) | Control Quality (QC) |
| --- | --- |
| Audits (Quality Audit) | Inspection |
| Data Analysis: Process Analysis, Root Cause Analysis, Alternatives/Document Analysis | Testing / Product Evaluations |
| Data Representation: Cause-and-Effect (Fishbone), Flowcharts, Histograms, Matrix, Scatter, Affinity Diagrams | Data Gathering: Checklists, Check Sheets, **Statistical Sampling**, Questionnaires |
| Design for X, Problem Solving, Quality Improvement Methods (PDCA, Six Sigma) | Data Representation: **Control Charts**, Cause-and-Effect, Histograms, Scatter Diagrams |
| | Data Analysis: Performance Reviews, Root Cause Analysis |

### Ví dụ

#### Quality Assurance (QA)

- **Trước khi thi công sân khấu:** Bạn Trưởng ban Hậu cần không vội cho tình nguyện viên lao vào làm ngay. Bạn ấy thiết lập một **Quy trình chuẩn**:
  1. *Đào tạo (Training):* Hướng dẫn 10 bạn tình nguyện viên cách siết ốc khung thép chuẩn kỹ thuật.
  2. *Quy định an toàn (Safety Procedure):* Quy định bắt buộc 100% người leo cao phải đeo dây an toàn và kiểm tra nguồn điện bằng bút thử điện trước khi cắm dây.
  3. *Audit quy trình:* Nhờ chú Kỹ thuật viên nhà trường đứng quan sát xem các bạn có làm đúng theo tài liệu hướng dẫn không. Thấy bước nào hay bị làm sai ➔ sửa lại tài liệu hướng dẫn cho rõ hơn (**cải tiến quy trình**).
- **Kết quả:** Sân khấu được lắp ráp đúng kỹ thuật, số lỗi giảm mạnh, không xảy ra sự cố chập điện hay đứt cáp. Lỗi đã được **phòng ngừa từ trong trứng nước**, nhưng vẫn cần QC kiểm tra lại trước khi đưa vào sử dụng.

- **Bảng theo dõi tiến độ chung (QA cho thông tin dự án):** BTC dùng một Google Sheet theo dõi tiến độ các ban để Thầy Bí thư xem bất cứ lúc nào.
  - *Cách QC (kiểm tra một lần):* Mỗi lần Thầy hỏi, PM vội nhắn các ban cập nhật rồi kiểm tra lại mới gửi link ➔ Thầy phải chờ. Có hôm Thầy tự mở ra xem thì thấy số liệu của 3 ngày trước.
  - *Cách QA (xây quy trình):* Quy định **mỗi trưởng ban cập nhật cột "Trạng thái" trước 21h hằng ngày**, kèm cột "Cập nhật lần cuối" để ai cũng thấy thông tin mới đến đâu. Thầy mở ra lúc nào cũng thấy tình hình mới nhất, PM không phải đứng giữa.

#### Quality Control (QC)

- **Thử âm thanh (Sound Check):** Dàn loa 2000W vừa được lắp xong. Đội QC (Kỹ thuật viên) bật hết công suất, phát thử các dải âm bass/treble để đo xem có bị rè, méo tiếng hay sập nguồn điện không. Nếu thấy loa trái bị rè ➔ QC ghi nhận **Lỗi (Defect)** và tạo yêu cầu **Defect Repair** để đội kỹ thuật thay dây cáp mới, sau đó **test lại**.

- **Soi Băng rôn / Backdrop:** Tấm bạt phông nền chính vừa được in xong. Đội QC mang ra trải rộng, soi từng logo nhà tài trợ xem có bị mờ, sai màu pantone hay gõ sai chính tả tên Thầy Hiệu trưởng không. Nếu sai ➔ yêu cầu nhà in in lại tấm bạt mới trước khi cho treo lên.

- **Kiểm định độ chịu lực Sân khấu:** Kỹ thuật viên dùng **tải thử** (bao cát/tạ theo tiêu chuẩn tải trọng) đặt lên sàn sân khấu, đo độ võng và kiểm tra độ chắc của chân đế, **trước khi** cho bất kỳ ai lên biểu diễn. (Không cho người lên nhảy thử, vì chính cách thử đó đã là một rủi ro an toàn.)


#### Sự khác biệt về Thời điểm: "Xuyên suốt" vs. "Theo từng deliverable"

Tiến trình thực hiện dự án **"Đại nhạc hội Chào tân sinh viên"**:

```
[ Bắt đầu thực thi ] ══════════════ QA diễn ra XUYÊN SUỐT ══════════════► [ Kết thúc ]
                          │                    │                    │
                    [Loa lắp xong]      [Backdrop in xong]   [Sân khấu dựng xong]
                          ▼                    ▼                    ▼
                       QC kiểm tra          QC kiểm tra          QC kiểm tra
```

#### QA (Manage Quality) – Diễn ra XUYÊN SUỐT (Continuous)

- **Hình ảnh thực tế ở Nhạc hội:** Trong suốt 2 tuần chuẩn bị, bạn Trưởng ban Hậu cần liên tục đào tạo (training) cách siết ốc an toàn cho CTV, ngày nào cũng đi quan sát xem các bạn có làm đúng quy trình không (process audit).

#### QC (Control Quality) – Diễn ra THEO TỪNG DELIVERABLE (Milestone / Gatekeeper)

- **Hình ảnh thực tế ở Nhạc hội:** Mỗi hạng mục làm xong là được kiểm tra ngay: dàn loa 2000W lắp xong thì đội kỹ thuật cắm điện chạy thử (Soundcheck); backdrop in xong thì soi lỗi in; sân khấu dựng xong thì kiểm định tải trọng.

---

### 2. Chi phí chất lượng (Cost of Quality - CoQ): Bài toán kinh tế "1 - 10 - 100 - 1000"

- Trong PMP, **Chi phí chất lượng (CoQ)** là tổng toàn bộ chi phí bỏ ra **trong suốt vòng đời sản phẩm** để đạt được chất lượng (phòng ngừa, đánh giá) VÀ chi phí phải trả do sản phẩm không đạt yêu cầu (lỗi). CoQ được chia làm 2 nhóm lớn:

```
                          ┌─── Prevention Costs (Chi phí Phòng ngừa) ───► [ Gắn với QA ]
     ┌── Tiền NGOAN ──────┤
     │ (Cost of Conformance) └── Appraisal Costs (Chi phí Đánh giá) ───────► [ Gắn với QC ]
CoQ ─┤
     │                      ┌── Internal Failures (Lỗi phát hiện nội bộ) ─► [ QC soi ra trước khi bàn giao ]
     └── Tiền DẠI ──────────┤
       (Cost of Non-conformance) └── External Failures (Lỗi lọt ra ngoài) ─────► [ Thảm họa thực sự! ]
```

- **Quy tắc "1 - 10 - 100 - 1000"** (quy tắc kinh nghiệm, không phải công thức của PMBOK): lỗi được phát hiện càng muộn thì chi phí khắc phục càng tăng theo cấp số nhân, từ phòng ngừa ➔ đánh giá ➔ lỗi nội bộ ➔ lỗi bên ngoài.
- **Mục tiêu CoQ không phải là chi tối đa cho phòng ngừa**, mà là tìm **điểm cân bằng** giữa chi phí đầu tư cho chất lượng và chi phí do lỗi gây ra.

Nhóm 1: "Tiền NGOAN" (Cost of Conformance - Tiền đầu tư để làm đúng)

1. **Prevention Costs (Chi phí phòng ngừa - gắn với QA):** Tiền bỏ ra từ đầu để xây quy trình, đào tạo nhân sự, mua thiết bị phù hợp, lập tài liệu hướng dẫn.
   * *Ví dụ ở Nhạc hội:* Bỏ **500k VNĐ** thuê thợ điện chuyên nghiệp về hướng dẫn các bạn CTV quấn dây điện đúng chuẩn chống cháy nổ.
2. **Appraisal Costs (Chi phí đánh giá - gắn với QC):** Tiền bỏ ra để đo đạc, kiểm thử, kiểm tra sản phẩm.
   * *Ví dụ ở Nhạc hội:* Bỏ **200k VNĐ** thuê máy đo âm thanh (SPL meter) để test dàn loa và thiết bị đo điện để kiểm tra tải.

Nhóm 2: "Tiền DẠI" (Cost of Non-conformance - Tiền trả giá vì bị LỖI)

1. **Internal Failure Costs (Lỗi nội bộ - QC soi ra trước khi giao):** Lỗi phát hiện *trước khi* bàn giao cho Sponsor/Khán giả: chi phí làm lại (*rework*), phế phẩm (*scrap*).
   * *Ví dụ ở Nhạc hội:* Đội QC test loa thấy bị rè, phải tốn **2 triệu VNĐ** mua khẩn cấp cuộn dây cáp mới thay thế sát giờ diễn.
2. **External Failure Costs (Lỗi bên ngoài - Thảm họa bùng nổ trước mặt khán giả!):** Lỗi lọt qua QC và xảy ra khi đã bàn giao/vận hành: bồi thường, trách nhiệm pháp lý, mất uy tín, mất khách hàng tương lai.
   * *Ví dụ ở Nhạc hội:* Đang diễn thì sập khung sân khấu hoặc nổ trạm điện toàn trường ➔ Bị đền hợp đồng ca sĩ, bị kỷ luật, mất uy tín tàn khốc (thiệt hại lên tới **hàng trăm triệu VNĐ**).

---

### 3. Ví dụ quản lý chất lượng khi sản phẩm còn chưa rõ: Chatbot AI quản lý công trình trên app chat

> Tiếp nối ví dụ trong [Iterative & Incremental Delivery](./pmp_iterative-incremental.md). Xem thêm DoR/DoD tại [Agile Quality](./pmp_agile-quality.md). *Các con số là giả định để minh họa.*

#### Bối cảnh: "Chất lượng" chưa định nghĩa được

- Anh Danh làm chatbot AI gắn vào app chat để tóm tắt tin nhắn công trường, ngân sách **150 triệu**, chọn cách làm **iterative & incremental** (sprint 2 tuần).
- Vấn đề về chất lượng: theo PMI, chất lượng là **đáp ứng đúng yêu cầu**, nhưng ở đây **yêu cầu chưa rõ**: chưa ai biết *"tóm tắt tốt"* là dài bao nhiêu, chia mục thế nào, *"hiểu đúng"* tin nhắn viết tắt nghĩa là gì.
- ➔ **Không thể viết đầy đủ Quality Metrics ngay từ đầu** như dự án predictive. Nếu cố viết, metrics sẽ dựa trên **phỏng đoán** và có thể "đạt chuẩn" mà vẫn vô dụng (đúng output, outcome bằng 0).

#### Cách làm: Chia chất lượng thành 2 lớp

| Lớp | Đặc điểm | Ví dụ ở chatbot | Cách quản lý |
|---|---|---|---|
| **Ràng buộc chất lượng CỐ ĐỊNH** | Biết rõ ngay từ đầu, **không thương lượng** | Bảo mật dữ liệu công trình; **không bỏ sót** tin báo sự cố an toàn; bot không tự đặt vật tư khi chưa có người xác nhận | Đưa vào **DoD** của mọi sprint ngay từ sprint 1 |
| **Tiêu chí chất lượng HỌC DẦN** | Chỉ rõ dần qua phản hồi người dùng | Độ dài tóm tắt, cách chia mục, hiểu từ viết tắt, số lần bot hỏi lại | Bắt đầu bằng **giả thuyết**, **tinh chỉnh metrics** sau mỗi sprint (*progressive elaboration* cho chất lượng) |

#### Quality Metrics "lớn dần" theo từng sprint

| Sprint | Phản hồi / phát hiện | Quality Metric được thêm hoặc chỉnh |
|---|---|---|
| 1 | *"Tóm tắt dài quá"*; bot hiểu sai "xm", "cp" | Tóm tắt **≤ 1 màn hình điện thoại**; **≥ 95%** từ viết tắt trong từ điển được hiểu đúng |
| 2 | *"Thiếu vật tư thì tôi muốn biết ngay"* | Phân loại đúng 3 mục (tiến độ / vật tư / sự cố) **≥ 90%** trên mẫu kiểm tra |
| 3 | *"Bot hỏi lại nhiều quá, phiền"* | Cảnh báo thiếu vật tư **trong ≤ 5 phút**, **0 tin bị bỏ sót**; **≤ 3** câu hỏi xác nhận / ngày / người |
| 4 | Mở rộng ra 3 công trình | Các metrics trên phải giữ nguyên khi dữ liệu tăng gấp 3 |

- Metrics **không bị hạ thấp** để chạy kịp tiến độ (Scrum: *no reduction in quality*). Cái thay đổi là **hiểu biết về thế nào là "tốt"**, không phải mức cam kết chất lượng.

#### QA và QC trong từng sprint

| | QA (Manage Quality) – Hướng quy trình | QC (Control Quality) – Hướng sản phẩm |
|---|---|---|
| **Hoạt động** | **DoR**: story phải có Acceptance Criteria đo được trước khi vào sprint; xây và cập nhật **từ điển viết tắt** công trường; **Sprint Retrospective** xem quy trình test có bỏ sót loại tin nào không ➔ cải tiến | Bộ **tin nhắn mẫu thật** (đã ẩn danh) để chạy test mỗi lần sửa bot; **Statistical Sampling**: mỗi ngày lấy ngẫu nhiên 50 tin để kiểm tra bot phân loại đúng không; **Inspection**: đối chiếu tóm tắt với tin gốc |
| **Ví dụ** | Retro sprint 2 phát hiện bộ tin mẫu thiếu tin nhắn **viết không dấu** ("het xm roi") ➔ bổ sung loại tin này vào bộ test (sửa **quy trình**, không chỉ sửa một lỗi) | Mẫu 50 tin cho thấy bot hiểu "cp" là "chi phí" thay vì "cốt pha" ở 6/50 tin (12%) ➔ không đạt metric 95% ➔ ghi lỗi vào backlog, sửa trước khi story được tính là "Done" |

- **Verification vs. Validation trong Agile:**
	- Đạt **DoD** + metrics ➔ tương đương **Verified Deliverable** (team tự kiểm).
	- **Sprint Review**: anh Danh và chỉ huy công trường dùng thử và chấp nhận theo Acceptance Criteria ➔ tương đương **Validate Scope** (người dùng nghiệm thu).

#### Các khái niệm chất lượng áp vào chatbot

- **Quality vs. Grade:** Sprint 1 bot chỉ gửi tóm tắt dạng **chữ thuần**, chưa có biểu đồ (**low grade**) ➔ **chấp nhận được** nếu tóm tắt **đúng và đủ**. Bot có giao diện đẹp nhưng **tóm tắt sai** thông tin vật tư (**low quality**) ➔ **không chấp nhận được**.
- **Gold Plating:** Team hào hứng muốn thêm *"nhận diện giọng nói"* và *"biểu đồ tiến độ 3D"* mà không ai yêu cầu ➔ **không tự làm**, đưa ý tưởng vào **Product Backlog** để anh Danh (người nắm nhu cầu) quyết định thứ tự ưu tiên.
- **Cost of Quality:**
	- **Prevention:** Xây từ điển viết tắt, viết Acceptance Criteria rõ ràng, phỏng vấn chỉ huy công trường trước sprint.
	- **Appraisal:** Thời gian người kiểm tra mẫu 50 tin mỗi ngày, chạy bộ test tự động.
	- **Internal Failure:** Lỗi hiểu sai "cp" bị phát hiện trong sprint, sửa lại trước Sprint Review.
	- **External Failure:** Bot báo *"đủ xi măng"* trong khi thực tế đã hết ➔ công trường **dừng thi công nửa ngày**, anh Danh mất niềm tin vào bot ➔ đây là lý do **"0 tin vật tư bị bỏ sót"** là ràng buộc cố định ngay từ đầu.
