# **Integrated Change Control (Kiểm soát thay đổi tích hợp): quy trình xem xét, phân tích tác động "tích hợp" lên các ràng buộc và ra quyết định cho MỌI Change Request trước khi được phép thay đổi Baselines.** 

## **Main Knowledge**

### Concept

> **Perform ICC** là quy trình **xem xét tất cả các Yêu cầu thay đổi (Change Request - CR)**; 
> - **Phê duyệt và quản lý thay đổi** đối với sản phẩm bàn giao (*deliverables*), tài liệu dự án (*project documents*) và kế hoạch quản lý dự án (*PM Plan*)
> - **Truyền thông quyết định** đó. 
> - Tác động của thay đổi được đánh giá một cách **"tích hợp"** lên mọi ràng buộc (*Phạm vi, Tiến độ, Chi phí, Chất lượng, Rủi ro, Nguồn lực*) và cả **mục tiêu kinh doanh** (*Business Case, Benefits*) trước khi ra quyết định **Phê duyệt / Bác bỏ / Hoãn lại** (*Approved / Rejected / Deferred*).

- **Vị trí:** Thuộc nhóm quy trình **Monitoring & Controlling**, lĩnh vực **Project Integration Management** (PMBOK 6). 
	- Được thực hiện **xuyên suốt từ khi bắt đầu đến khi kết thúc dự án**.

- Trong quản trị dự án, các yếu tố luôn tồn tại trong trạng thái **căng thẳng động học (Dynamic Tension)**.
	- Mọi sự thay đổi đều cần đánh đổi => Sự đánh đổi phải do người có thẩm quyền (CCB / Sponsor / PM theo ngưỡng quy định) chấp thuận
	- Không có thay đổi nào đứng độc lập! 
	- Một thay đổi tưởng chừng rất nhỏ ở **Phạm vi** sẽ tạo ra **"hiệu ứng Domino"** kéo theo sự biến động ở **Tiến độ** (trễ hạn), **Chi phí** (tốn tiền), **Rủi ro** (xuất hiện nguy cơ mới) và **Chất lượng** (dễ phát sinh lỗi).
	- "Tích hợp" nghĩa là PM không nhìn thay đổi qua một lăng kính đơn lẻ, mà phải soi chiếu toàn diện bức tranh tổng thể trước khi trình duyệt.

- **Trách nhiệm cuối cùng:** PM là người chịu trách nhiệm cuối cùng (*ultimate responsibility*) về việc **vận hành quy trình** kiểm soát thay đổi — nhưng **không phải** người ra quyết định cho mọi thay đổi.

- **Hội đồng kiểm soát thay đổi (CCB):** Một nhóm được **thành lập chính thức** (*formally chartered*), chịu trách nhiệm xem xét, đánh giá, phê duyệt, trì hoãn hoặc bác bỏ các thay đổi, đồng thời **ghi nhận và truyền thông** các quyết định đó. Vai trò, thành phần và quyền hạn của CCB được quy định trong **Change Management Plan**.

- **Khi nào bắt buộc đi qua ICC?** Trước khi Baselines được phê duyệt, các thay đổi **chưa cần** kiểm soát chính thức qua ICC. 
	- **Sau khi đã có Baseline**, mọi Change Request đều phải đi qua ICC.
	- Giới hạn cho 1 Change Request phải có sự đồng thuận của CCB: Vi phạm tới Baseline
	- Giới hạn cho 1 Change Request mà PM có thể tự quyết: Không vượt quá Baseline

### Ba nguyên tắc "thép" của Quy trình ICC

1. **Một cửa gác duy nhất cho TẤT CẢ thay đổi:** Dù là hành động khắc phục (*Corrective*), phòng ngừa (*Preventive*), sửa lỗi (*Defect Repair*) hay cập nhật (*Updates*) — và dù đến từ bất kỳ stakeholder nào (kể cả Sponsor, Khách hàng) — tất cả đều phải đi qua ICC. Yêu cầu nói miệng **vẫn phải được ghi lại bằng văn bản** và đưa vào hệ thống quản lý thay đổi. (Chi tiết về CR: xem `pmp_cr.md`)
	- **Thay đổi bắt buộc (pháp lý, an toàn, tuân thủ) cũng KHÔNG được đi tắt.** Câu hỏi không còn là "có làm hay không" mà là **"làm thế nào, tốn bao nhiêu, lấy nguồn lực từ đâu"**. PM vẫn phải phân tích tác động để trình duyệt ngân sách/thời gian bổ sung và cập nhật baseline.
	- **Lỗi chất lượng nghiêm trọng** phát hiện trong thực thi ➔ dẫn đến CR loại *Defect Repair* hoặc *Corrective Action* ➔ cũng đi qua ICC nếu đụng đến baseline.

2. **Quyền quyết định theo Change Management Plan:** PM vận hành quy trình và phân tích tác động. Ai được duyệt thay đổi nào thì do **Change Management Plan** quy định:
	- Thay đổi nhỏ, **trong ngưỡng quyền hạn** của PM và **không đụng đến Baselines** ➔ PM có thể tự duyệt.
	- Thay đổi tác động đến **Baselines** ➔ thường do **CCB** hoặc **Sponsor** quyết định.
	- Một số CR sau khi CCB duyệt **còn cần Khách hàng / Sponsor phê duyệt** (nếu họ không nằm trong CCB).

3. **Bảo vệ tính toàn vẹn của Baselines:** Baseline **chỉ được thay đổi thông qua CR đã được phê duyệt**. ICC là công cụ chính để **ngăn chặn Scope Creep** (thay đổi không kiểm soát) và **Gold Plating** (team tự ý làm thêm). Chỉ những thay đổi mang lại giá trị (hoặc bắt buộc về pháp lý) và đã được bố trí đủ nguồn lực mới được tích hợp vào kế hoạch chính thức.

### Lộ trình của Integrated Change Control (Luồng 6 bước - PMP mindset)

> Khi có một nhu cầu thay đổi, PM **KHÔNG** làm ngay, **KHÔNG** từ chối ngay, và cũng **KHÔNG** nộp CR ngay khi chưa có thông tin, mà đi theo đúng thứ tự:

```
[ 1. Đánh giá tác động ] ➔ [ 2. Xác định phương án ] ➔ [ 3. Lập & nộp CR (ghi Change Log) ] ➔ [ 4. CCB/Sponsor ra quyết định ] ➔ [ 5. Cập nhật & Thông báo ] ➔ [ 6. Triển khai & Xác minh ]
```

#### (!) 1. **Đánh giá tác động** (*Evaluate the impact*)

- Ghi nhận nhu cầu thay đổi (nếu là lời nói thì yêu cầu / hỗ trợ người đề xuất viết thành văn bản).
- PM cùng team đánh giá tác động dây chuyền lên **Phạm vi, Tiến độ** (có nằm trên Critical Path không? còn Float không?), **Chi phí, Chất lượng, Rủi ro** (có phát sinh Secondary Risk không?), **Nguồn lực** và mức độ phù hợp với **Project Charter / Business Case**.
- **KHÔNG tạo change request ngay khi có nhu cầu mới**: ĐÁNH GIÁ / THU THẬP THÔNG TIN (Assess / Analyze / Collect) ➔ RỒI MỚI HÀNH ĐỘNG / NỘP CR.
- **Bước 1.1:** Liệt kê các tác nhân gây ảnh hưởng
- **Bước 1.2 (!):** Phân tích thật kĩ ảnh hưởng của từng tác nhân
- **(!) Phân tích tác động ≠ Đo hiệu suất (EV, SPI, CPI):**
	- **EV** trả lời: *"Dự án đang chạy thế nào so với **baseline hiện tại**?"* ➔ nhìn về **quá khứ**, thuộc *Monitor and Control Project Work / Control Costs*.
	- **Impact Analysis** trả lời: *"Nếu chấp nhận thay đổi này, kế hoạch **sẽ** đổi đi bao nhiêu?"* ➔ nhìn về **tương lai**, thuộc **ICC**.
	- Baseline hiện tại **chưa chứa** thay đổi mới, nên kết quả EV tốt hay xấu cũng không giúp quyết định về thay đổi đó.

#### 2. **Xác định phương án** (*Identify options*)

- **Bước 2.1:** Phân tích các phương pháp đối ứng với từng tác nhân ảnh hưởng (VD: Crashing, Fast-tracking, cắt giảm phạm vi khác, dùng Reserve, giải pháp thay thế rẻ hơn...).
- **Bước 2.2 (!):** So sánh **TẤT CẢ** các phương án (*Alternatives analysis, Cost-benefit analysis*) và chọn ra **phương án khuyến nghị**.
	- Mỗi phương án phải được phân tích **tích hợp** trên mọi ràng buộc. **Không** chọn theo một tiêu chí duy nhất (*"an toàn nhất"*, *"rẻ nhất"*, *"nhanh nhất"*) khi chưa phân tích.
	- **Định lượng cả hai vế:** cái giá phải trả (scope, cost, schedule, risk) **và lợi ích** mang lại (tuân thủ, niềm tin khách hàng, giá trị kinh doanh). Thiếu vế lợi ích thì không thể làm Cost-benefit analysis.
- **Chuẩn bị dữ liệu trước, rồi mới thảo luận với stakeholder:** Khi stakeholder đang **mâu thuẫn ưu tiên**, gọi họ họp lúc chưa có con số dễ thành tranh cãi cảm tính. Có bản phân tích thì cuộc thảo luận dựa trên **dữ liệu khách quan**. (Không có nghĩa là bỏ qua stakeholder, mà là **mang dữ liệu đến bàn họp**.)

#### 3. **Lập & nộp Change Request**

- Đóng gói bản phân tích tác động + các phương án + khuyến nghị thành **Change Request hoàn chỉnh**.
- Change Request bao gồm: Phân tích tác động + Phương án xử lý/Kế hoạch thực hiện
- Ghi nhận CR vào **Change Log** (trạng thái: *Submitted / Pending*).

#### 4. **Ra quyết định**

- PM trình CR lên **người có thẩm quyền** (CCB / Sponsor / PM tùy ngưỡng trong Change Management Plan), thường qua **CCB meeting**.
- Kết quả: **Approved / Rejected / Deferred**.

#### 5. **Cập nhật & Thông báo**

- Cập nhật trạng thái chính thức vào **Change Log** — kể cả CR bị **Rejected / Deferred** cũng phải ghi lại.
- Nếu được duyệt (*Approved*), PM cập nhật một chuỗi đồng bộ:
	1. Điều chỉnh **các Baselines bị ảnh hưởng** và các kế hoạch con trong PM Plan (không phải làm lại toàn bộ Baselines)
	2. Cập nhật các tài liệu dự án liên quan: estimates chi phí/thời gian, **Risk Register**, Requirements Traceability Matrix, Lessons Learned...
- Truyền thông kết quả đến các bên liên quan bị ảnh hưởng theo **Communications Management Plan**.
	- Thông báo **sau khi có quyết định**, không phải "làm xong rồi mới báo".
	- Communications Management Plan **đã có từ giai đoạn lập kế hoạch**. Đáp án nào "develop a communications management plan" lúc đang xử lý thay đổi thường là sai thứ tự.

#### 6. **Triển khai & Xác minh**

- CR đã duyệt được đưa vào thực hiện trong quy trình **Direct and Manage Project Work**.
- Quy trình **Control Quality** xác minh thay đổi đã được triển khai **đúng như được phê duyệt**.
- PM quản lý dự án theo **kế hoạch đã được điều chỉnh**.

### Mẹo xác định "bước tiếp theo" (câu hỏi có chữ *first / next*)

> Đọc đề để xác định dự án **đang đứng ở bước nào** trong luồng ICC, rồi chọn đáp án là **bước kế tiếp**, không nhảy cóc.

| Dấu hiệu trong đề | Đang ở đâu | Việc cần làm tiếp |
| --- | --- | --- |
| Vừa phát sinh nhu cầu / vấn đề mới | Trước Bước 1 | **Đánh giá tác động** |
| *"An initial assessment has identified X potential strategies"* | Xong Bước 1 và 2.1 | **So sánh kỹ tất cả phương án** (Bước 2.2) |
| Đã có phân tích và khuyến nghị | Xong Bước 2 | **Lập & nộp CR** |
| CR đã nộp | Bước 3 | Trình **CCB / Sponsor** quyết định |
| CR đã được duyệt | Xong Bước 4 | **Cập nhật** baseline/tài liệu ➔ **Thông báo** ➔ triển khai |

- **Chi tiết gây nhiễu:** Đề hay chèn áp lực như *"pressure to demonstrate progress"* để kéo người làm sang đáp án đo tiến độ (EV). Hãy bám vào **ưu tiên đề nêu rõ** (VD: *"Compliance adherence and long-term patient trust are a priority"*).

### Change Management vs. Configuration Management

- **Change Management:** Kiểm soát việc **thay đổi kế hoạch & baselines** (cái gì được phép thay đổi?).
- **Configuration Management:** Kiểm soát quá trình **thực thi dự án** => kiểm soát **đặc tả và phiên bản** (*version control*) của deliverables và tài liệu (đang dùng phiên bản nào? đã khớp với đặc tả chưa?). Gồm: *Configuration Identification, Configuration Status Accounting, Configuration Verification & Audit*.

## **Additional**

### **Điều kiện phụ thuộc**

- *Change Request, Project Constraints, Baseline* (Đây là trạm "gác cổng" bắt buộc. Bất cứ Change Request nào cũng phải đi qua quy trình này để phân tích tác động lên các Ràng buộc, trước khi được phê duyệt để cập nhật lại Baseline)  

### **ITTO (PMBOK 6)**

- **Inputs:** PM Plan (*Change Management Plan, Configuration Management Plan, Scope/Schedule/Cost Baselines*), Project Documents (*Basis of Estimates, Requirements Traceability Matrix, Risk Report*), **Work Performance Reports**, **Change Requests**, EEF, OPA.
- **Tools & Techniques:** Expert Judgment, Change Control Tools, Data Analysis (*Alternatives Analysis, Cost-Benefit Analysis*), Decision Making (*Voting, Autocratic, Multicriteria Decision Analysis*), Meetings (*CCB meetings*).
- **Outputs:** **Approved Change Requests**, PM Plan Updates, Project Documents Updates (**Change Log**).

### Ví dụ thực tế tại "Đại nhạc hội Chào tân sinh viên"

Hãy cùng xem sự khác biệt sinh tử khi dự án **CÓ** và **KHÔNG CÓ** trạm gác cổng ICC:

#### ❌ Kịch bản KHÔNG CÓ ICC (Thảm họa "Làm chui"):
> Ban Hậu cần thấy sân khấu hơi tối nên tự ý thuê thêm **1 màn hình LED 3D** đặt ở góc sân khấu. 
> * **Hậu quả:** Tiền thuê màn hình làm hụt quỹ mua hoa tặng ca sĩ (vỡ *Cost*); điện lưới bị sụt áp đột ngột làm nổ cầu chì chính sát giờ diễn (vỡ *Risk & Quality*); chương trình phải hoãn 1 tiếng để sửa điện (vỡ *Schedule*).

#### ✅ Kịch bản CÓ ICC (Trạm gác cổng vận hành chuẩn chỉ):
> Ban Hậu cần đề xuất *"Thuê thêm màn hình LED 3D vì sân khấu hơi tối"*. PM không gật đầu ngay, cũng không gạt đi, mà đưa đề xuất vào **Trạm gác cổng ICC**:
> 1. **Đánh giá tác động Tích hợp (Impact Analysis):**
>    * **Scope:** Bổ sung 1 màn hình LED 3D.
>    * **Cost:** Tốn thêm **4 triệu VNĐ**.
>    * **Schedule:** Cần thêm **2 giờ** để kỹ thuật viên chạy thử tín hiệu video. Lịch dựng sân khấu còn **3 giờ Float** trước tổng duyệt ➔ **không làm trễ giờ diễn**.
>    * **Risk:** Tăng nguy cơ quá tải điện ➔ Cần thuê thêm 1 máy phát điện dự phòng (**tốn thêm 1 triệu**).
> 2. **Xác định phương án:**
>    * **A:** LED 3D + máy phát điện = **5 triệu**, tăng hiệu ứng thị giác.
>    * **B:** Thuê thêm 4 đèn PAR = **1,5 triệu**, giải quyết đúng gốc vấn đề "sân khấu tối", không rủi ro quá tải điện.
>    * **C:** Giữ nguyên kế hoạch.
> 3. **Lập CR:** PM đóng gói phân tích + 3 phương án thành CR, ghi vào **Change Log** (*Pending*).
> 4. **Ra quyết định (Sponsor):** Thầy Bí thư Đoàn trường (Sponsor) chọn phương án A và đồng ý trích **5 triệu từ Management Reserve** (quỹ dự phòng do Sponsor kiểm soát) ➔ **Cost Baseline** tăng thêm 5 triệu.
> 5. **Cập nhật & Thông báo:** PM cập nhật Change Log (*Approved*), **Cost Baseline**, lịch dựng sân khấu, **Risk Register** (rủi ro quá tải điện + máy phát dự phòng), rồi thông báo cho Ban Hậu cần, Ban Kỹ thuật và MC.
> 6. **Triển khai & Xác minh:** Đội hậu cần thi công, kỹ thuật viên chạy thử tín hiệu và nghiệm thu màn hình + máy phát. Dự án diễn ra an toàn và rực rỡ!

### Bẫy thường gặp trong đề thi PMP

| Tình huống | Hành động ĐÚNG đầu tiên |
| --- | --- |
| Stakeholder / Sponsor yêu cầu thay đổi (kể cả "thay đổi nhỏ") | **Đánh giá tác động** — không làm ngay, không từ chối ngay |
| Quy định pháp lý / tuân thủ mới ảnh hưởng dự án | **Đánh giá tác động** lên scope, cost, schedule và **định lượng lợi ích** — không phải chạy EV để đo tiến độ hiện tại |
| Lỗi chất lượng nghiêm trọng, đã có vài phương án xử lý | **Phân tích tác động toàn diện từng phương án** trước khi đưa ra stakeholder |
| Đáp án "tự triển khai giải pháp an toàn / tốt nhất" | **Sai**: PM tự quyết định thay đổi đụng baseline khi chưa có CR và phê duyệt là "làm chui" |
| Đáp án "leo thang ngay lên lãnh đạo / họp khẩn với stakeholder" | Thường **chưa phải bước đầu**: PM phải có bản phân tích trước rồi mới trình hoặc thảo luận |
| Team member đã **tự ý** thực hiện một thay đổi | Đánh giá tác động, đưa thay đổi vào quy trình ICC, trao đổi riêng với thành viên đó và nhắc lại quy trình |
| CR bị **Rejected** | Ghi Change Log, thông báo cho người đề xuất; **không được** thực hiện |
| Thay đổi đã được CCB duyệt | Cập nhật PM Plan / Baselines / tài liệu ➔ thông báo ➔ triển khai |
| Dự án **Agile** có yêu cầu mới | **Product Owner** đưa vào và ưu tiên lại **Product Backlog** — không cần CCB; thường không chèn vào Sprint đang chạy để bảo vệ Sprint Goal |
| Dự án **Hybrid** | Thay đổi trong phạm vi Backlog do PO xử lý; thay đổi đụng đến ngân sách tổng / mốc hợp đồng vẫn có thể cần CCB |

### Question Bank

| Câu | Ngày | Chọn → Đúng | Task | Nguyên nhân |
|---|---|---|---|---|
| domain-business-Q10 | 20/11 | A → D | BE3 | R1 |
| domain-business-Q19 | 20/11 | C → A | BE3 | R3 |
| domain-business-Q34 | 20/11 | C → D | BE4 | R2 |
| domain-business-Q38 | 20/11 | C → D | BE3 | R3 |
| domain-business-Q49 | 20/11 | A → C | BE3 | R3 |
| domain-business-Q59 | 20/11 | D → C | BE3 | R3 |
| domain-business-Q66 | 20/11 | B → C | BE3 | R5 |
| domain-process-Q35 | 20/11 | A → B | PR2 | R3;R4 |
| domain-process-Q47 | 20/11 | D → A | PR7 | R4 |
| mock-test-01-Q13 | 23/11 | D → A | BE3 | R4 |
