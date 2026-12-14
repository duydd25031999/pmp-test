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
	- **Cải tiến quy trình liên tục** (*Continuous Improvement*, PDCA, Six Sigma...; xem mục "Công cụ cải tiến chất lượng" bên dưới).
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

### Công cụ cải tiến chất lượng: PDCA, DPMO, Three Sigma & Six Sigma

> PDCA và Six Sigma là hai **Quality Improvement Methods** phổ biến nhất của **Manage Quality (QA)**: dùng khi muốn **giảm lỗi bằng cách sửa quy trình**, không phải sửa từng sản phẩm. Con số để đo (DPMO, mức sigma) lấy từ kết quả **QC**, đúng thứ tự "đo trước, cải tiến sau" của Vòng cải tiến chất lượng ở trên.

#### 1. Plan-Do-Check-Act (PDCA) – "Thử nhỏ, đo, rồi mới chuẩn hóa"

- **Bản chất chuẩn PMP:** PDCA là vòng lặp 4 bước để **cải tiến liên tục** một quy trình. Walter **Shewhart** đề xuất, W. Edwards **Deming** phổ biến, nên còn gọi là *Shewhart cycle* hay *Deming cycle*. Đây cũng là vòng lặp của **Kaizen** (xem [Retrospective & Kaizen](./pmp_retrospective.md)).

| Bước | Làm gì | Ví dụ Nhạc hội: mối nối dây điện sân khấu hay bị tuột |
| --- | --- | --- |
| **Plan** | Xác định vấn đề, tìm nguyên nhân gốc, đặt **mục tiêu đo được**, lên giải pháp | Buổi tập có 8/40 mối nối bị tuột. Nguyên nhân: CTV quấn băng keo mỗi người một kiểu. Mục tiêu: dưới 1/40 |
| **Do** | Thử giải pháp ở **quy mô nhỏ** (*pilot*) | Dạy 3 CTV dùng đầu cos bấm, làm thử ở khu âm thanh bên trái |
| **Check** | **Đo** kết quả, so với mục tiêu | Khu trái 0/20 mối nối tuột; khu phải (cách cũ) vẫn 4/20 |
| **Act** | Đạt thì **chuẩn hóa** (đưa vào quy trình, đào tạo mọi người); chưa đạt thì điều chỉnh và quay lại Plan | Đưa "bấm đầu cos" vào hướng dẫn thi công, dạy cả 10 CTV |

- **Từ khóa nhận diện:** *"structured approach to problem-solving"*, *"incremental improvements"*, *"continuous improvement"*, hoặc vấn đề **đang xảy ra** kèm mục tiêu giảm đo được.
- **Đừng nhầm với contingency plan:** contingency plan dành cho **rủi ro** (việc *có thể* xảy ra, có trigger). Tỷ lệ lỗi cao **đang xảy ra** là **vấn đề**, cần vòng cải tiến. Xem domain-business-Q56.
- PDCA **không gắn với con số mức lỗi** nào. Nó là cách làm; còn đạt mức lỗi bao nhiêu thì do Quality Metrics hoặc mức sigma quy định.

#### 2. Defects per Million Opportunities (DPMO) – "Đếm lỗi trên mỗi chỗ có thể sai"

- **Bản chất:** DPMO là **số lỗi trên một triệu cơ hội** mắc lỗi. Nó so sánh công bằng được sản phẩm phức tạp (nhiều chỗ có thể sai) với sản phẩm đơn giản.
- **Cơ hội (opportunity)** = một chỗ trên sản phẩm có thể sai và đo được. VD: phiếu đăng ký có 10 ô ➔ mỗi phiếu có 10 cơ hội.

```
DPMO = (Số lỗi × 1.000.000) ÷ (Số đơn vị × Số cơ hội trên mỗi đơn vị)
```

- *Ví dụ Nhạc hội:* BTC kiểm 500 phiếu đăng ký, mỗi phiếu 10 ô, thấy 25 ô ghi sai. DPMO = 25 × 1.000.000 ÷ (500 × 10) = **5.000**. Theo bảng ở mục 3, mức này nằm giữa 4σ (6.210) và 5σ (233).
- **Khác "tỷ lệ sản phẩm lỗi":** nếu 25 ô sai nằm ở 25 phiếu khác nhau thì 5% số phiếu bị lỗi, nhưng chỉ 0,5% số ô bị lỗi. DPMO dùng cách đếm thứ hai.

#### 3. Three Sigma & Six Sigma – "Quy trình dao động ít đến mức nào?"

- **Sigma (σ) = độ lệch chuẩn**, đo mức **dao động** (*variation*) của quy trình. Quy trình càng ít dao động thì càng ít sản phẩm rơi ra ngoài giới hạn cho phép, nghĩa là càng ít lỗi.
- **Mức sigma** = số độ lệch chuẩn "nhét vừa" giữa giá trị trung bình của quy trình và giới hạn yêu cầu. **Số sigma càng cao, lỗi càng ít.**

**Hai cách đọc con số (đề có thể dùng cả hai):**

| Mức | Tỷ lệ nằm trong ±σ quanh trung bình (phân phối chuẩn) | DPMO theo quy ước Six Sigma (đã tính độ trôi 1,5σ dài hạn) |
| --- | --- | --- |
| 1σ | 68,27% | 691.462 (đạt 30,9%) |
| 2σ | 95,45% | 308.538 (đạt 69,1%) |
| **3σ** | **99,73%** | **66.807** (đạt 93,32%) |
| 4σ | 99,9937% | 6.210 (đạt 99,38%) |
| 5σ | 99,99994% | 233 (đạt 99,977%) |
| **6σ** | 99,9999998% | **3,4** (đạt **99,99966%**) |

- **Cột giữa** dùng cho **control chart**: giới hạn kiểm soát thường đặt ở **±3σ**, nên khoảng 99,73% điểm đo của một quy trình ổn định nằm trong đó.
- **Cột phải** dùng cho **chương trình cải tiến Six Sigma**: **Six Sigma = 3,4 DPMO**, con số đề hay hỏi nhất.
- **Three Sigma còn rất xa 3,4 DPMO:** khoảng 66.807 DPMO theo quy ước Six Sigma, hoặc khoảng 2.700 lỗi/triệu nếu tính thẳng từ 99,73%. Thấy "3,4 DPMO" là chọn **Six Sigma** (xem full-test-01-Q87).

**Three Sigma trên Control Chart (QC):**
- **Control limits** (giới hạn kiểm soát) = trung bình ± 3σ, tính từ **dữ liệu của chính quy trình** ➔ cho biết quy trình có **ổn định** không.
- **Specification limits** (giới hạn yêu cầu) = do **khách hàng / yêu cầu** đặt ra ➔ cho biết sản phẩm có **đạt** không.
- Quy trình **mất kiểm soát** (*out of control*) khi có điểm vượt control limit, hoặc **7 điểm liên tiếp nằm cùng một phía** đường trung bình (**Rule of Seven**), dù vẫn trong giới hạn.

**Six Sigma là một phương pháp (methodology), không chỉ là một con số:**
- **Mục tiêu:** giảm dao động của quy trình bằng **dữ liệu và thống kê**, hướng tới 3,4 DPMO.
- **DMAIC** cho quy trình **đang có**: **D**efine (xác định vấn đề, mục tiêu) ➔ **M**easure (đo hiện trạng) ➔ **A**nalyze (tìm nguyên nhân gốc) ➔ **I**mprove (cải tiến) ➔ **C**ontrol (duy trì kết quả). Có thể xem DMAIC là PDCA được làm chặt hơn bằng thống kê.
- **DMADV** (*Design for Six Sigma*) cho quy trình hay sản phẩm **mới**: Define ➔ Measure ➔ Analyze ➔ **D**esign ➔ **V**erify.
- Hay đi cùng **Lean** (cắt bỏ lãng phí) thành **Lean Six Sigma**.
- **Phù hợp khi:** chi phí lỗi cực cao, dung sai rất chặt, có nhiều dữ liệu đo (hàng không vũ trụ, thiết bị y tế, sản xuất số lượng lớn). VD: tên lửa tái sử dụng với ngưỡng 3,4 DPMO trong full-test-01-Q87.

#### So sánh nhanh

| Tiêu chí | PDCA | Six Sigma | Three Sigma |
| --- | --- | --- | --- |
| **Là gì** | Vòng cải tiến 4 bước | Phương pháp cải tiến dựa trên thống kê (DMAIC, DMADV) | Một mức chất lượng; giới hạn ±3σ trên control chart |
| **Con số mức lỗi** | Không có | **3,4 DPMO** | Khoảng 66.807 DPMO (99,73% nằm trong ±3σ) |
| **Dùng khi** | Cải tiến từng bước, liên tục, hợp mọi loại dự án | Cần mức lỗi gần như bằng 0, có nhiều dữ liệu | Đặt control limits để xem quy trình có ổn định không |
| **Thuộc quy trình** | Manage Quality | Manage Quality | Control Quality (control chart) |

### Scatter Diagram & Affinity Diagram: hai công cụ biểu diễn dữ liệu hay bị nhầm

> Cả hai thuộc nhóm **Data Representation**. **Scatter** làm việc với **số đo** (hai trục, các điểm); **Affinity** làm việc với **ý tưởng, chữ** (các nhóm thẻ). Đề nhắc **"correlation"** (tương quan) thì chỉ Scatter trả lời được, vì Affinity không có trục và không có số.

#### 1. Scatter Diagram (Biểu đồ phân tán) – "Hai biến có đi cùng nhau không?"

- **Bản chất chuẩn PMP:** Còn gọi là *correlation chart*. Vẽ **từng cặp giá trị của hai biến** thành các điểm trên hai trục: trục X là biến ta nghi là **nguyên nhân** (biến độc lập), trục Y là **kết quả** (biến phụ thuộc). Nhìn hình dạng đám điểm để biết hai biến có **tương quan** không, và mạnh hay yếu.
- **Thuộc quy trình:** Manage Quality và Control Quality. Là một trong **7 công cụ chất lượng cơ bản** (*7 Basic Quality Tools*: cause-and-effect, flowchart, check sheet, Pareto, histogram, control chart, scatter diagram).

| Hình dạng đám điểm | Kết luận | Ví dụ Nhạc hội (minh họa) |
| --- | --- | --- |
| Đi lên, **bám sát** một đường thẳng | Tương quan **dương, mạnh** | Âm lượng loa (dB) càng cao, số lần loa rè càng nhiều |
| Đi xuống, **bám sát** một đường thẳng | Tương quan **âm, mạnh** | Số giờ tập huấn CTV càng nhiều, số mối nối bị tuột càng ít |
| Có hướng nhưng **tản rộng** quanh đường | Tương quan **yếu** | Số khán giả và thời gian chờ ở cửa: có tăng theo, nhưng còn phụ thuộc số cửa mở |
| Đám mây tròn, không có hướng | **Không tương quan** | Tuổi CTV và số mối nối bị tuột |

- **Mạnh hay yếu nhìn ở độ "bám" của các điểm quanh đường xu hướng, không nhìn ở độ dốc.** Đường dốc mà điểm tản rộng thì vẫn là tương quan yếu.
- **Tương quan không phải nhân quả.** Scatter chỉ cho thấy hai biến đi cùng nhau. Muốn biết *vì sao* thì dùng Root Cause Analysis, Ishikawa.
- *Đề thi:* xe tự lái, trục X là tốc độ, trục Y là số lần lệch làn ngoài ý muốn, các điểm bám sát đường đi lên ➔ **Scatter diagram, tương quan mạnh**. Xem full-test-01-Q69.

#### 2. Affinity Diagram (Sơ đồ tương đồng) – "Gom một đống ý tưởng thành nhóm"

- **Bản chất chuẩn PMP:** Sắp xếp **rất nhiều ý tưởng, ý kiến, dữ liệu dạng chữ** thành **nhóm theo sự giống nhau tự nhiên**, rồi đặt tên cho từng nhóm. Còn gọi là **phương pháp KJ** (theo tên Kawakita Jiro). Không có trục, không có số, nên **không cho thấy tương quan hay xu hướng**.
- **Thuộc quy trình:**
    - **Collect Requirements:** gom hàng trăm ý kiến sau brainstorming thành các nhóm yêu cầu để phân tích.
    - **Manage Quality:** gom các **nguyên nhân tiềm ẩn** của lỗi thành nhóm, để thấy vùng nào cần tập trung nhất.
- **Cách làm:** mỗi ý viết lên một thẻ (giấy note) ➔ cả nhóm xếp mỗi thẻ cạnh những thẻ giống nó (thường làm trong im lặng để không ai áp đảo) ➔ đặt tên cho từng nhóm ➔ nhóm đông thẻ thường là chỗ cần ưu tiên.
- *Ví dụ Nhạc hội (minh họa):* Sau đêm diễn thu được 80 góp ý của khán giả. Gom lại thành: **Âm thanh** (loa rè, mic hú: 25 thẻ), **Thời gian** (bắt đầu trễ, kéo dài: 22), **Chỗ ngồi** (18), **Ăn uống** (15). Nhìn vào là biết năm sau nên ưu tiên âm thanh.
- **Đừng nhầm:**
    - **Mind map:** tỏa nhánh từ **một chủ đề trung tâm** để nghĩ thêm ý. Affinity gom những ý **đã có** thành nhóm.
    - **Ishikawa (Fishbone):** truy **nguyên nhân** của **một vấn đề cụ thể** theo các nhánh (con người, máy móc, phương pháp, vật liệu...). Affinity chỉ gom nhóm, không truy nhân quả. Vì vậy chất lượng không đạt mà **chưa rõ nguyên nhân** ➔ Ishikawa (xem full-test-01-Q45). Bảng phân biệt Ishikawa, 5 Whys, Pareto, Mind map, Affinity: xem [Stakeholder](./pmp_stakeholder.md).
    - **Affinity estimating** trong Agile là việc khác: xếp các user story có **kích cỡ** tương tự vào cùng nhóm để ước lượng nhanh.

#### 3. Chọn công cụ nào?

| Đề cần biết | Công cụ | Dữ liệu |
| --- | --- | --- |
| Hai biến có liên quan nhau không, mạnh hay yếu | **Scatter diagram** | Cặp số đo (X, Y) |
| Gom nhiều ý tưởng, nguyên nhân thành nhóm | **Affinity diagram** | Chữ, ý kiến |
| Quy trình có ổn định không, có cần chỉnh dây chuyền không | **Control chart** | Số đo **theo thời gian**, kèm control limits |
| Dữ liệu phân bố thế nào, tập trung nhiều ở đâu | **Histogram** | Số đo, đếm theo từng khoảng |
| Vài nguyên nhân nào gây ra phần lớn lỗi (80/20) | **Pareto** | Số lỗi theo nguyên nhân, xếp giảm dần |
| Vấn đề xảy ra do đâu (chưa rõ nguyên nhân) | **Ishikawa / Fishbone** | Nguyên nhân chia theo nhánh |

- **Mẹo đọc đề:** *"correlation"*, *"relationship between two variables"*, *"compares X with Y"* ➔ **Scatter**. *"group"*, *"organize a large number of ideas"* ➔ **Affinity**. *"something needs to be changed in the production line"*, *"process is in control"* ➔ **Control chart** (xem full-test-04-Q86).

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

### Lessons Learned Register: đầu ra của Manage Project Knowledge, đầu vào của Direct and Manage Project Work

> **Ghi nhớ (PMBOK 6):** **Lessons Learned Register** là **đầu ra** (*output*) của **Manage Project Knowledge** và là **đầu vào** (*input*) của **Direct and Manage Project Work**.

```
[ Manage Project Knowledge ] ──(tạo và ghi bài học)──► [ Lessons Learned Register ] ──(đầu vào)──► [ Direct and Manage Project Work ]
      (Executing)                                                                                      (Executing: dùng bài học cho phần việc còn lại)
```

- **Manage Project Knowledge** là nơi **tạo ra** sổ bài học: ghi lại điều làm tốt, điều trục trặc, cách đã xử lý, ngay **trong lúc** dự án đang chạy (không đợi đến cuối, xem [Sprint Retrospective & Kaizen](./pmp_retrospective.md) mục 10–11 và [Quản lý tri thức dự án](./pmp_coaching.md)).
- **Direct and Manage Project Work** là nơi **dùng** sổ bài học: PM và team áp dụng bài học vào **phần việc còn lại** để làm tốt hơn. Đây là quy trình "làm việc" chính của dự án, nên bài học chung của cả dự án được đưa vào đây.
- **Vì sao để trong file QA & QC:** **Manage Quality** và **Control Quality** cũng nhận Lessons Learned Register làm đầu vào và cập nhật nó, nhưng chỉ dùng **bài học về chất lượng**. Đề hỏi dùng bài học để cải thiện **hiệu suất của cả dự án** thì đáp án là **Direct and Manage Project Work**, không phải hai quy trình chất lượng.

| Quy trình (PMBOK 6) | Làm gì với Lessons Learned Register | Dấu hiệu trong đề |
| --- | --- | --- |
| **Manage Project Knowledge** | **Tạo** sổ (đầu ra) và ghi bài học suốt dự án | *"capture"*, *"document lessons learned"*, *"share knowledge"* |
| **Direct and Manage Project Work** | **Dùng** bài học (đầu vào) cho phần việc còn lại, rồi cập nhật thêm | *"use lessons learned to improve the future performance of the project"* |
| **Manage Quality / Control Quality** | Dùng và cập nhật, nhưng chỉ trong phạm vi chất lượng | *"quality process"*, *"deliverables meet requirements"* |
| **Close Project or Phase** | Tổng hợp lần cuối, chuyển vào **Lessons Learned Repository** (OPA) cho các dự án sau | *"at the close"*, *"future projects"* |

- *Ví dụ ở Nhạc hội:* Buổi tổng duyệt 1 bị hú âm thanh vì micro đặt sát loa. Ban Kỹ thuật ghi vào sổ bài học: *"đặt micro cách loa ít nhất 2 m, test âm thanh trước giờ tổng duyệt 30 phút"* (**Manage Project Knowledge**). Ở buổi tổng duyệt 2 và đêm diễn, đội sân khấu làm theo bài học đó khi lắp đặt (**Direct and Manage Project Work**).

#### Bài học từ đề thi

> *Dự án xây 100 trạm phát sóng vừa xong trạm thứ 50. PM tổ chức buổi ăn mừng mốc quan trọng này, chia sẻ tiến triển, khó khăn và lessons learned tới giờ. Thông tin và kiến thức này được dùng ở quy trình nào để cải thiện hiệu suất của dự án về sau?* (Question 99, full-test-01)

- **Đáp án đúng:** *Direct and Manage Project Work.* Lessons Learned Register là **đầu vào** của quy trình này: bài học từ 50 trạm đầu được dùng cho 50 trạm **còn lại**.
- **Kết quả:** chọn *Control Quality* ở cả lượt 1 (24/11/2026) và lượt 2 (12/12/2026), cùng một đáp án sai. Nguyên nhân đã ghi ở lượt 1: R5, bị lừa bởi từ khóa *"Control Quality"* trong lựa chọn.

| Đáp án sai | Vì sao sai |
| --- | --- |
| Perform Continuous Improvement | **Không phải** quy trình của PMBOK |
| Manage Quality | Chỉ dùng bài học trong phạm vi **chất lượng**, không phải hiệu suất của cả dự án |
| Control Quality | **Kiểm tra deliverable** so với yêu cầu chất lượng, không phải nơi áp dụng bài học chung của dự án |

- **Từ khóa nhận diện:** *"use this information and knowledge gained so far"* + *"improve the future performance of the project"* ➔ **Direct and Manage Project Work**. Chữ *"Quality"* trong lựa chọn là bẫy: đề không hỏi về chất lượng.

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
| *"Ngưỡng 3,4 defects per million opportunities (DPMO)"* | **Six Sigma**. Không phải Three Sigma (khoảng 66.807 DPMO), không phải PDCA (không có mức lỗi). Xem full-test-01-Q87 |
| *"Tỷ lệ lỗi cao đang xảy ra, mục tiêu giảm X%, cần cách giải quyết vấn đề có cấu trúc"* | **Lặp vòng PDCA**. Không phải contingency plan (dành cho rủi ro tương lai có trigger). Xem domain-business-Q56 |
| *"Các điểm trên control chart vẫn trong giới hạn, nhưng 7 điểm liên tiếp nằm cùng một phía trung bình"* | Quy trình **mất kiểm soát** (Rule of Seven) ➔ tìm nguyên nhân, dù chưa điểm nào vượt giới hạn |
| *"Biểu đồ so sánh hai biến (VD: tốc độ xe và số lần lệch làn), các điểm bám sát một đường thẳng"* | **Scatter diagram, tương quan mạnh**. Affinity diagram không có trục nên không nói được gì về tương quan. Xem full-test-01-Q69 |
| *"Khiếu nại tăng, cần biết có phải chỉnh dây chuyền sản xuất không"* | **Control chart** (dữ liệu quy trình theo thời gian), không phải Affinity diagram (chỉ gom ý tưởng). Xem full-test-04-Q86 |
| *"Dùng lessons learned tới giờ để cải thiện hiệu suất của dự án về sau"* | **Direct and Manage Project Work** (Lessons Learned Register là đầu vào; nó là đầu ra của Manage Project Knowledge). Không phải Control Quality hay Manage Quality. Xem full-test-01-Q99 |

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
