# **Change Request (Yêu cầu thay đổi): Đề xuất chính thức để thay đổi baseline, kế hoạch, tài liệu hoặc deliverable của dự án, có thể đến từ bất kỳ nguồn nào.**

## **Main Knowledge**


### Concept

> **Change Request (CR)** là một **đề xuất chính thức** nhằm sửa đổi bất kỳ tài liệu, sản phẩm bàn giao (*deliverable*) hoặc đường cơ sở (*baseline*) nào của dự án.

- CR **không chỉ** phát sinh khi dự án bị lệch baseline. Nó có thể đến từ yêu cầu của khách hàng, luật pháp mới, lỗi chất lượng, rủi ro sắp xảy ra, hay ý tưởng cải tiến của team (xem mục "Xuất xứ đa dạng của Change Request").

#### Tại sao nhất thiết phải ghi thành văn bản?

- Một yêu cầu thay đổi **có thể được nêu bằng lời nói** (*"Em ơi sửa cho anh cái này"*), nhưng **bắt buộc phải được ghi lại thành văn bản** và đưa vào hệ thống quản lý thay đổi. Nếu chỉ làm theo lời nói hay tin nhắn, dự án sẽ rơi vào **Scope Creep** (phạm vi phình to mà không ai kiểm soát). Ghi thành văn bản giúp:
	- **Minh bạch:** Lưu vết ai yêu cầu, vì sao, vào lúc nào.
	- **Chính thức hóa quy trình:** Mọi yêu cầu đều phải được **phân tích tác động** trước khi bắt tay vào làm.
- **Quy trình bắt buộc:** Mọi CR tác động đến baseline hoặc tài liệu được kiểm soát đều phải đi qua **Perform Integrated Change Control (ICC)** (xem [ICC](./pmp_icc.md)).
- **Ghi nhận trong Change Log:** Mọi CR, kể cả bị **Rejected** hay **Deferred**, đều phải được ghi vào **Change Log** kèm trạng thái để truyền thông minh bạch.

#### Khi nào cần CR, khi nào không?

| Tình huống | Có cần CR không? |
|---|---|
| Kế hoạch **chưa được duyệt** thành baseline | **Không**. Bản thảo được sửa tự do |
| Thay đổi đụng đến **baseline** (scope, schedule, cost) hoặc tài liệu được kiểm soát | **Có**, phải qua ICC |
| Độ lệch **nhỏ, trong ngưỡng cho phép** (*variance threshold*), chưa cần hành động | **Không**, chỉ theo dõi |
| Cập nhật tài liệu thường ngày không đụng baseline (biên bản họp, Issue Log...) | Thường **không**, theo quy định của Change Management Plan |
| Dự án **Agile** có yêu cầu mới | Thường **không cần CCB**: Product Owner đưa vào và sắp xếp lại **Product Backlog** |

#### Cấu trúc của 1 Change Request

1. **Mã CR & Ngày đề xuất:** Để lưu vết và đăng ký vào Change Log.
2. **Người yêu cầu & Lý do thay đổi:** Xác định nguồn gốc và lý do (bài toán kinh doanh, yêu cầu pháp lý, lỗi chất lượng...).
3. **Mô tả chi tiết thay đổi:** Khóa rõ phạm vi điều chỉnh, tránh hiểu mỗi người một kiểu.
4. **Bản Phân tích Tác động Tích hợp (Impact Analysis):** Cung cấp con số (tiền, ngày, rủi ro) cho người ra quyết định.
	- **Chuyện gì xảy ra nếu thiếu?** CCB hay Sponsor **không thể ra quyết định** vì không biết thay đổi tốn bao nhiêu tiền, trễ bao nhiêu ngày. Khi kiểm toán, đây là hành vi *"Phê duyệt mù"* (*Blind Approval*).
	- **Nội dung bắt buộc:**
		- **Chi phí & Nguồn lực:** Tốn thêm bao nhiêu? Lấy từ *Contingency Reserve* hay phải xin *Management Reserve* / thêm ngân sách? Cần thêm bao nhiêu người?
		- **Tiến độ:** Trễ bao nhiêu ngày? Có nằm trên **Đường găng** (*Critical Path*) hay ảnh hưởng Milestone không?
		- **Phạm vi & Chất lượng:** Có phải sửa WBS / WBS Dictionary không? Có nguy cơ phát sinh lỗi thoát (*escaped defects*) không?
		- **Rủi ro:** Có làm xuất hiện **rủi ro thứ cấp** (*Secondary Risk*) không?
		- **Lợi ích:** Thay đổi mang lại gì (giá trị kinh doanh, tuân thủ pháp lý, niềm tin khách hàng)? Thiếu vế lợi ích thì không so sánh được chi phí với lợi ích.
5. **Trạng thái & Người phê duyệt (Approval Sign-off):** Cấp quyền chính thức để **cập nhật baseline và triển khai**.
	- **Chuyện gì xảy ra nếu thiếu?** CR chỉ là "đơn xin", không có giá trị nếu thiếu **trạng thái chính thức** (*Approved / Rejected / Deferred*) kèm xác nhận của người có thẩm quyền (Sponsor, CCB, hoặc PM trong ngưỡng quyền hạn mà *Change Management Plan* cho phép).
	- **Yêu cầu Audit:** Nếu team tự ý làm khi chưa có phê duyệt, đó là **"làm chui"** (*Scope Creep* nếu do người ngoài yêu cầu, *Gold Plating* nếu team tự làm thêm) và vi phạm quy chế tuân thủ (*Compliance Failure*). Bằng chứng phê duyệt là tài liệu kiểm toán quan trọng nhất.
	- (!) Kể cả khi không bị kiểm toán, lưu lại bằng chứng giúp PM có cơ sở khi tranh luận về sau.
6. **Kế hoạch thực thi & Phương án đánh đổi (Implementation Plan & Trade-off Options):**
	* **Chuyện gì xảy ra nếu thiếu?** Dù được duyệt, team không biết đưa thay đổi vào thực tế thế nào mà không làm rối nhịp làm việc.
	* **Nội dung bắt buộc:**
		* **Phương án đánh đổi:** Ví dụ, nếu giữ nguyên deadline thì cắt bớt tính năng nào?
		* **Kế hoạch hành động:** Ai thực hiện, ai kiểm tra (QC), và hạn hoàn thành.

### Xuất xứ đa dạng của Change Request

- CR có thể phát sinh từ **bất kỳ bên liên quan nào**: Sponsor, khách hàng, PM, team kỹ thuật, nhà cung cấp, bộ phận pháp lý, cơ quan nhà nước... Nó có thể trực tiếp hoặc gián tiếp, tự nguyện hoặc bắt buộc theo luật.

- Có 4 trục để nhận diện xuất xứ của một CR:

```
                  ┌── 1. Trực tiếp (Direct)   <--->  Gián tiếp (Indirect)
                  ├── 2. Người khởi tạo: Bất kỳ Stakeholder nào (Khách hàng, PM, Team, Sponsor, Nhà cung cấp...)
XUẤT XỨ CỦA CR ───┼── 3. Nội bộ (Internal)    <--->  Bên ngoài (External)
                  └── 4. Tự chọn (Optional)   <--->  Bắt buộc (Mandatory)
```

#### 1. Trực tiếp (Direct) vs. Gián tiếp (Indirect)

* **Trực tiếp (Direct):** Một bên liên quan chủ động gửi đề xuất thay đổi thẳng cho PM.
* **Gián tiếp (Indirect):** Thay đổi phát sinh như **hệ quả dây chuyền** của một sự kiện khác (lỗi chất lượng, rủi ro xảy ra, luật mới ban hành...).

#### 2. Bởi bất kỳ bên liên quan nào (Any Stakeholder)

- Không chỉ khách hàng mới có quyền đề xuất thay đổi. Bất kỳ ai trong danh sách **Stakeholders** đều có thể khởi tạo CR:
	1. **Sponsor / Khách hàng:** Thay đổi yêu cầu, thêm hoặc bớt tính năng.
	2. **PM:** Đề xuất hành động khắc phục hoặc phòng ngừa.
	3. **Thành viên team:** Đề xuất cải tiến kỹ thuật, phát hiện lỗi cần sửa.
	4. **Nhà cung cấp / Đối tác:** Đề nghị thay vật tư, đổi lịch giao hàng.
	5. **Bộ phận pháp lý / Compliance:** Yêu cầu điều chỉnh theo quy định.
- **Lưu ý:** Nếu khách hàng yêu cầu thay đổi **trực tiếp với một thành viên team**, thành viên đó **không được tự làm**, mà phải chuyển yêu cầu cho PM để đưa vào quy trình.

#### 3. Nội bộ (Internal) vs. Bên ngoài (External)

* **Nội bộ tổ chức (Internal):** Phát sinh từ các phòng ban, chính sách hoặc quy trình bên trong tổ chức.
* **Bên ngoài tổ chức (External):** Phát sinh từ môi trường bên ngoài: cơ quan quản lý, luật pháp, thị trường, khách hàng, nhà cung cấp.

#### 4. Tự chọn (Optional) vs. Bắt buộc (Mandatory)

* **Tự chọn (Optional / Discretionary):** Các đề xuất mang tính nâng cấp hoặc làm đẹp thêm. CCB có quyền **duyệt hoặc bác bỏ** tùy theo giá trị và ngân sách.
* **Bắt buộc (Mandatory / Legally Required):** Các thay đổi do luật pháp, quy định an toàn, tiêu chuẩn tuân thủ (*Compliance*) hoặc hợp đồng bắt buộc.
	- CCB **không thể từ chối việc tuân thủ**. Nhưng CR vẫn phải đi qua ICC, vì câu hỏi chuyển từ *"có làm không?"* sang **"làm thế nào, tốn bao nhiêu, lấy nguồn lực từ đâu, ảnh hưởng tiến độ ra sao?"**.
	- Thay đổi bắt buộc **không được đi tắt** (tự làm khi chưa duyệt), nhưng cũng **không được trì hoãn** vì hạn hiệu lực của quy định không chờ dự án.

---

#### 💡 Bài học "bỏ túi" cho sinh viên năm nhất:
> **"Change Request không phải là đặc quyền riêng của Khách hàng. Nó có thể đến từ bất kỳ đâu: từ luật pháp, từ lỗi QC, từ ý kiến của team, hay từ biến động thị trường. PM giỏi không phân biệt đối xử nguồn gốc CR, mà đưa TẤT CẢ vào quy trình kiểm soát thay đổi tích hợp (ICC) để phân tích tác động trước khi thực hiện!"**

### Bốn "màu áo" phân loại của Change Request (4 Nhóm chính)

| Loại | Thời điểm | Đối tượng | Từ khóa |
|---|---|---|---|
| **Corrective Action** | Dự án **đã** lệch | Hiệu suất dự án | *Off-baseline, realign, get back on track* |
| **Preventive Action** | Dự án **chưa** lệch nhưng sắp có nguy cơ | Hiệu suất tương lai | *Future performance, proactive* |
| **Defect Repair** | Phát hiện sản phẩm **không đạt chuẩn** | Một deliverable cụ thể | *Non-conforming, rework, fix the product* |
| **Updates** | Có nội dung mới **đã được duyệt** | Tài liệu, kế hoạch, baseline | *Modify plans, reflect new direction* |

#### 1. Corrective Action (Hành động khắc phục) – "Chữa bệnh khi dự án ĐÃ bị lệch"

- **Bản chất:** Giải pháp mang tính **phản ứng (reactive)**.
	- Hiệu suất thực tế của dự án **đã và đang lệch** so với kế hoạch (baseline).
	- Mục tiêu là kéo dự án trở lại đúng quỹ đạo kế hoạch (*realign*).
- **Từ khóa PMP:** *Actual performance is off-baseline*, *Realign*, *Get back on track*.

#### 2. Preventive Action (Hành động phòng ngừa) – "Uống thuốc bổ để TƯƠNG LAI không bị bệnh"

* **Bản chất:** Giải pháp mang tính **chủ động (proactive)**. Dự án hiện tại **chưa bị trễ hay hỏng**, nhưng PM thấy trước một nguy cơ có thể làm dự án chệch hướng.
	- Mục tiêu là ngăn chặn trước để hiệu suất tương lai vẫn đúng kế hoạch.
* **Từ khóa PMP:** *Future performance*, *Proactive*, *Reduce probability of negative risk*.

#### 3. Defect Repair (Sửa chữa sai lỗi) – "Sửa lại MỘT SẢN PHẨM HỎNG cụ thể"

* **Bản chất:** Yêu cầu sửa hoặc làm lại **một deliverable cụ thể** không đạt chuẩn chất lượng. Lỗi thường do **Control Quality (QC)** phát hiện, nhưng cũng có thể do khách hàng phát hiện khi nghiệm thu (**Validate Scope**).
* **Từ khóa PMP:** *Non-conforming product*, *QC Inspection*, *Rework*, *Fix the product*.

#### 4. Updates (Cập nhật) – "Sửa lại sổ sách & kế hoạch theo bối cảnh mới"

* **Bản chất:** Chỉnh sửa, bổ sung tài liệu, kế hoạch con hoặc baseline của dự án để phản ánh nội dung, định hướng hoặc yêu cầu mới (ví dụ: thêm phạm vi, áp dụng quy định mới).
* **Từ khóa PMP:** *Modify documents/plans*, *Reflect new direction*, *Incorporate new requirements*, *Re-baseline*.

### Vòng đời của một Change Request

```
[Nhu cầu thay đổi] ➔ [Đánh giá tác động & phương án] ➔ [Lập CR, ghi Change Log] ➔ [CCB/Sponsor quyết định]
                                                                                        │
                        ┌───────────────────────────────┬───────────────────────────────┤
                        ▼                               ▼                               ▼
                   APPROVED                         REJECTED                        DEFERRED
     Cập nhật baseline/kế hoạch ➔ Thông báo    Ghi Change Log, báo người      Ghi Change Log, hẹn
     ➔ Triển khai ➔ Control Quality xác minh   đề xuất, KHÔNG được làm        xem xét lại sau
```

- Chi tiết từng bước xem [ICC](./pmp_icc.md).
- **PM vận hành quy trình**, nhưng **không phải** lúc nào cũng là người duyệt. Ai duyệt thay đổi nào do **Change Management Plan** quy định.

### Có nên tạo Change Request ngay khi có thay đổi mới?

> **Nguyên tắc chung: KHÔNG làm ngay, KHÔNG từ chối ngay, và KHÔNG nộp CR "trắng" khi chưa có thông tin.** ĐÁNH GIÁ / THU THẬP THÔNG TIN (Assess / Analyze / Collect) ➔ RỒI MỚI NỘP CR.

1. **Liệt kê các tác nhân bị ảnh hưởng** bởi thay đổi (scope, schedule, cost, quality, risk, resources).
2. **Phân tích tác động** của từng tác nhân và các phương án xử lý.
3. **Đóng gói** phân tích + phương án + khuyến nghị thành **CR hoàn chỉnh**, nộp cho người có thẩm quyền.

**Nhưng phải phân biệt hai trường hợp:**

| | **Thông tin còn mơ hồ / chưa chắc chắn** | **Thay đổi đã chắc chắn và bắt buộc** |
|---|---|---|
| **Ví dụ** | Có tin đồn luật sắp thay đổi. Khách hàng nói "có thể sẽ cần thêm tính năng X" | Luật **đã ban hành**, sắp có hiệu lực. Khách hàng **đã yêu cầu** chính thức |
| **Câu hỏi** | *"Có cần thay đổi không?"* | *"Thay đổi thế nào, tốn bao nhiêu?"* |
| **Hành động** | Đánh giá trước. Nếu là sự kiện **chưa chắc chắn** thì ghi vào **Risk Register** và theo dõi | **Nộp CR chính thức ngay**, phần phân tích tác động nằm **bên trong** CR |
| **Sai lầm hay gặp** | Vội nộp CR khi chưa biết thay đổi có cần thiết không | Coi thay đổi đã chắc chắn như một rủi ro, đi vòng qua nhiều bước rồi mới vào quy trình thay đổi |

- **Lưu ý:** Ở trường hợp thứ hai, PM **vẫn phân tích tác động**, chỉ là không tách nó thành một bước riêng kéo dài. Bản phân tích là **mục 4 bắt buộc** trong cấu trúc của mọi CR.

#### Yêu cầu chưa rõ ≠ Thay đổi: làm rõ trước, CR sau

> **Mơ hồ ➔ Làm rõ.** Yêu cầu chưa rõ (*unclear, ambiguous*) là bài toán **thiếu thông tin**, chưa phải bài toán **thay đổi**. Chưa biết yêu cầu thật sự là gì thì **chưa có gì để thay đổi**.

- **Vì sao không vội nộp CR?**
	- CR phải trả lời được *"đổi cái gì, tốn bao nhiêu, trễ bao lâu"*. Khi yêu cầu còn mơ hồ, PM chưa trả lời được câu nào, nên CR lúc này là **CR "trắng"**.
	- Sau khi làm rõ, rất có thể yêu cầu **vẫn nằm trong phạm vi** đã duyệt và team **vẫn kịp hạn**. Khi đó không cần CR nào cả.
	- Xin lùi hạn hay đổi phạm vi khi chưa làm rõ là **bỏ cuộc trước khi thử**, và làm stakeholder mất niềm tin vào PM.
- **Làm rõ bằng cách nào?**
	1. **Hỏi đúng người đưa ra yêu cầu** (khách hàng, Product Owner, stakeholder liên quan). Chỉ họ mới biết họ thật sự cần gì.
	2. **Ưu tiên làm rõ phần quan trọng nhất trước** để giữ tiến độ. Phần ít quan trọng có thể chi tiết hóa dần (*progressive elaboration*).
	3. **Ghi lại kết quả làm rõ** vào tài liệu yêu cầu (*Requirements Documentation*, *Requirements Traceability Matrix*) hoặc Product Backlog, để mọi người hiểu giống nhau.
	4. **Chỉ khi làm rõ xong** mà thấy phải đổi baseline (scope, schedule, cost) thì mới lập CR, lúc này CR đã có đủ thông tin để phân tích tác động.

- **Phân biệt 3 tình huống dễ nhầm:**

| Tình huống | Gốc vấn đề | PM làm gì trước? |
|---|---|---|
| Yêu cầu **chưa rõ, mơ hồ** | Thiếu thông tin | **Làm rõ với stakeholder**. Chưa nộp CR |
| Yêu cầu **rõ nhưng nằm ngoài phạm vi** | Yêu cầu mới, chưa được duyệt | **Đưa vào quy trình CR** (xem [Scope Creep](./pmp_scope-creep.md)) |
| Có người cho rằng tiêu chí/tài liệu **đã duyệt bị thiếu** | Có thể chỉ hiểu khác nhau, có thể thiếu thật | **Đánh giá trước**, cần sửa baseline thì **mới nộp CR** |

- **Từ khóa nhận diện trong đề:** *"unclear"*, *"ambiguous"*, *"ambiguities"*, *"not well defined"*, *"may affect"* ➔ ưu tiên đáp án **clarify / work with stakeholders**. Đáp án *"submit a change request to extend the deadline"* thường là bẫy.

### Risk, Issue và Change Request: đừng xếp nhầm chỗ

| | **Risk (Rủi ro)** | **Issue (Vấn đề)** | **Change Request** |
|---|---|---|---|
| **Bản chất** | Sự kiện **chưa xảy ra, chưa chắc chắn** | Sự kiện **đã xảy ra** hoặc chắc chắn xảy ra, cần xử lý | **Đề xuất chính thức** để thay đổi kế hoạch, baseline, deliverable |
| **Ghi vào đâu** | Risk Register | Issue Log | Change Log |
| **Ví dụ** | *"Có thể cơ quan quản lý sẽ ra quy định mới"* | *"Quy định mới đã ban hành, sản phẩm chưa đáp ứng"* | *"Đề xuất sửa thiết kế và lùi ngày giao 2 tuần để đáp ứng quy định mới"* |

- Một rủi ro **xảy ra** sẽ trở thành **issue**. Nếu xử lý issue đó cần đụng đến baseline, PM lập **CR**.
- **Đề thi hay bẫy:** đáp án *"cập nhật Risk Register"* cho một sự kiện **đã chắc chắn** là xếp sai chỗ.

## **Bài học từ đề thi**

> *Nhà sản xuất radar sắp giao sản phẩm cho khách hàng mới. Ngay trước khi giao, cơ quan quản lý ban hành quy định chứng nhận mới, có hiệu lực rất sớm. Khách hàng yêu cầu thiết bị phải tuân thủ và an toàn, nếu không sẽ đòi hoàn tiền.*

- **Nhận diện loại CR:** Gián tiếp + Bên ngoài + **Bắt buộc** (pháp lý), thuộc nhóm **Updates** (đưa yêu cầu mới vào kế hoạch).
- **Nhận diện trạng thái:** Quy định **đã ban hành** ➔ đây là sự thật, **không còn là rủi ro**.
- **Đáp án đúng:** *Nộp CR chính thức để đưa yêu cầu quy định mới vào kế hoạch đã duyệt **trước khi giao hàng**.*
	- CR bắt buộc phải có phân tích tác động, nên việc "phân tích quy định mới" đã nằm trong CR.
	- Cụm *"before delivery"* giải quyết đúng điều khách hàng lo nhất.

| Đáp án sai | Vì sao sai |
|---|---|
| Phân tích cùng team compliance, **cập nhật Risk Register**, rồi mới khởi động quy trình thay đổi | Coi sự thật đã xảy ra là rủi ro. Đi vòng trong khi thời gian rất gấp. Không cam kết trước ngày giao |
| Xem lại hợp đồng và **đàm phán** lại scope, cost, schedule với khách hàng | Đàm phán không thay thế được quy trình thay đổi chính thức. Yêu cầu tuân thủ không phải thứ để mặc cả |
| **Giao hàng như cũ**, gia hạn bảo hành, làm bản mới sau | Cố ý giao hàng không tuân thủ, trái với yêu cầu rõ ràng của khách hàng và luật pháp |

**Từ khóa nhận diện:** *"issues new guidance, effective in the very near term"*, *"must meet all regulatory requirements"*, *"before delivery"* ➔ thay đổi **bắt buộc, chắc chắn, gấp** ➔ **CR chính thức ngay**.

---

> *Team đã giao một phần sản phẩm đúng hạn. Khi bắt đầu làm phần còn lại, PM phát hiện nhiều yêu cầu chưa rõ ràng. Sự mơ hồ này có thể ảnh hưởng đến khả năng giữ hạn chót đã thống nhất.* (Question 27, LMS Domain Business)

- **Nhận diện gốc vấn đề:** **Thiếu thông tin** về yêu cầu, không phải thiếu thời gian hay có yêu cầu mới.
- **Nhận diện mức độ:** Đề nói *"may affect"* (**có thể** ảnh hưởng), tức là chưa chắc dự án bị trễ.
- **Đáp án đúng:** *Làm việc với stakeholder để làm rõ các yêu cầu mơ hồ và tập trung vào nhu cầu ưu tiên cao.*
	- Xử lý tận gốc: yêu cầu chưa rõ thì hỏi người đưa ra yêu cầu.
	- Tập trung vào ưu tiên cao giúp giữ hạn chót mà không cần đổi baseline.

| Đáp án sai | Vì sao sai |
|---|---|
| **Nộp CR chính thức** để gia hạn và điều chỉnh phạm vi | Hành động quá sớm. Chưa biết yêu cầu thật sự là gì thì chưa biết đổi cái gì, tốn bao nhiêu: đây là **CR "trắng"**. Đề chỉ nói *"may affect"*, xin lùi hạn ngay là bỏ cuộc khi chưa thử |

**Từ khóa nhận diện:** *"several requirements are unclear"*, *"ambiguities"*, *"may affect"* ➔ **mơ hồ ➔ làm rõ trước**. Chỉ khi làm rõ xong mà thật sự không kịp thì mới đến lượt CR.

## **Additional**

### **Điều kiện phụ thuộc**

> *Baseline* (CR là cánh cổng duy nhất để thay đổi baseline đã được phê duyệt)
> *Work Performance Data, Scope Creep* (Khi dữ liệu thực tế lệch khỏi baseline **vượt ngưỡng cho phép**, hoặc khi phát hiện Scope Creep, PM cân nhắc lập CR cho hành động khắc phục)
> *Perform ICC, Change Management Plan* (Quy trình xử lý CR và quy định ai được duyệt thay đổi nào)

### **Ví dụ ở Nhạc hội:**

- **CR trực tiếp:** Thầy Bí thư Đoàn (Sponsor) nhắn: *"Thầy muốn đổi màu phông nền Backdrop từ xanh sang đỏ để đúng màu nhận diện mới của Trường."*
- **CR gián tiếp:** Đội QC cắm điện test dàn âm thanh thì phát hiện 2 củ loa bị cháy (**Defect**). Sự cố này gián tiếp dẫn đến một CR *"Thay mới 2 củ loa"* để tiến độ không bị gián đoạn.
- **CR nội bộ (Internal):** Phòng Tài chính - Kế toán của Nhà trường ban hành mẫu hóa đơn thanh toán mới, PM lập CR để cập nhật Kế hoạch quản lý chi phí.
- **CR bên ngoài (External):** Công an Phường yêu cầu mọi sự kiện âm nhạc ngoài trời phải tắt âm thanh trước 22h00 để tránh ô nhiễm tiếng ồn. PM lập CR cập nhật **Schedule Baseline**.
- **CR tự chọn (Optional):** Ban Truyền thông đề xuất *"Làm thêm khung Photo Booth 3D cho tân sinh viên check-in"*. Hội đồng CCB cân nhắc ngân sách để **Duyệt (Approved)** hoặc **Bác bỏ (Rejected)**.
- **CR bắt buộc (Mandatory):** Quy định PCCC mới bắt buộc sân khấu ngoài trời trên 100m² phải có 4 bình chữa cháy CO2. CCB **không thể từ chối việc tuân thủ**, nhưng vẫn phải quyết định **lấy tiền ở đâu** (Contingency Reserve hay cắt hạng mục khác) và **lắp khi nào** để không ảnh hưởng lịch dựng sân khấu.
- **Corrective Action:** Theo **Schedule Baseline**, 12h00 trưa nay phải dựng xong khung sân khấu, nhưng thực tế mới xong 60% (đã trễ thật). PM lập CR xin thuê thêm 5 thợ chuyên nghiệp làm tăng ca (*Crashing*) để kịp tiến độ chung.
- **Preventive Action:** Hiện tại trời đẹp, thi công đúng tiến độ. Nhưng dự báo 2 ngày nữa có mưa rào lớn. PM lập CR mua sẵn bạt chống nước bọc ổ điện ngoài trời, để khi mưa xuống, tiến độ và an toàn không bị ảnh hưởng.
- **Defect Repair:** Đội QC test dàn loa 2000W, phát hiện 2 loa bên trái bị rè, không đạt chuẩn. PM lập CR yêu cầu nhà cung cấp thay ngay 2 loa mới đạt chuẩn.
- **Updates:** Thầy Bí thư duyệt thêm 1 ca sĩ khách mời VIP. PM cập nhật Kịch bản chương trình, **Scope Baseline** (thêm tiết mục) và **Cost Baseline** (thêm cát-xê).

#### Ví dụ: Thay đổi bắt buộc đã chắc chắn ➔ Nộp CR ngay

* **Tình huống:** 5 ngày trước đêm diễn, Ban Quản lý Ký túc xá **ban hành chính thức** quy định: mọi sự kiện trong khuôn viên phải có **hàng rào phân luồng và 10 bảo vệ** khi quy mô trên 500 người, áp dụng từ tuần sau. Đêm nhạc dự kiến có 1.000 sinh viên.
* **Cách sai:** PM ghi *"Có thể bị yêu cầu thêm bảo vệ"* vào Risk Register rồi họp thêm 2 buổi để bàn. Quy định đã có hiệu lực mà kế hoạch vẫn chưa thay đổi.
* **Cách đúng:** Quy định **đã ban hành** và **bắt buộc** ➔ PM lập ngay CR:
  1. **Lý do:** Quy định bắt buộc của Ban Quản lý KTX, có văn bản kèm theo.
  2. **Phân tích tác động:** Thuê 10 bảo vệ + hàng rào: 4 triệu. Lắp hàng rào mất nửa ngày, không nằm trên đường găng.
  3. **Phương án:** Lấy 4 triệu từ Contingency Reserve, hoặc cắt photobooth để bù.
  4. Trình Thầy Bí thư duyệt **trong ngày**, cập nhật Scope, Cost Baseline và thông báo cho Ban Hậu cần.

#### Ví dụ: Yêu cầu mơ hồ ➔ Làm rõ trước, chưa nộp CR

* **Tình huống:** Phần dựng sân khấu đã xong đúng hạn. Khi chuẩn bị phần ánh sáng, PM thấy kịch bản chỉ ghi *"ánh sáng hoành tráng cho tiết mục mở màn"*. Không ai biết "hoành tráng" là bao nhiêu đèn, có cần laser hay khói không. Nếu hiểu sai, có thể không kịp tổng duyệt.
* **Cách sai:** PM lập ngay CR *"Xin thêm 10 triệu và lùi tổng duyệt 1 ngày để nâng cấp ánh sáng"*, trong khi chưa ai biết Ban Văn nghệ thật sự muốn gì.
* **Cách đúng:** PM hẹn 15 phút với Trưởng Ban Văn nghệ (người viết kịch bản) để hỏi rõ:
  1. Tiết mục mở màn cần hiệu ứng gì **bắt buộc**, hiệu ứng gì **có thì tốt**?
  2. Hóa ra Ban Văn nghệ chỉ cần **đèn đuổi theo nhịp nhạc**, dàn đèn hiện tại làm được. Không cần thêm tiền, không lùi lịch ➔ **không cần CR**.
  3. PM ghi kết quả vào kịch bản để Ban Kỹ thuật hiểu giống nhau.
  4. Nếu Ban Văn nghệ thật sự cần laser (ngoài ngân sách đã duyệt), **lúc đó** PM mới lập CR với con số cụ thể.
