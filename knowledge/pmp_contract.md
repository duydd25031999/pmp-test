# **Procurement Strategy & Contract Types (Chiến lược Mua sắm & Loại Hợp đồng)**

## **Main Knowledge**

### 1. Procurement là gì?

- **Procurement (mua sắm)** là toàn bộ việc *lấy hàng hóa, dịch vụ hoặc kết quả từ bên ngoài đội dự án*. Ví dụ: thuê công ty thiết kế logo, mua máy chủ, thuê chuyên gia bảo mật theo giờ.

- Hai bên trong hợp đồng:
  1. **Buyer (Người mua)**: Bên cần sản phẩm/dịch vụ - Dự án của bạn
  2. **Seller (Người bán / Nhà thầu / Vendor)**: Bên cung cấp - Công ty thiết kế, nhà cung cấp phần cứng

- **Vòng đời mua sắm** *(khung PMP chung, để biết mỗi mục dưới đây nằm ở đâu)*:
  1. `Make-or-Buy` (mục 2)
  2. `SOW/TOR` (mục 3)
  3. `Chọn nhà thầu` (mục 8)
  4. `Ký hợp đồng` (mục 4-6, 11-12)
  5. `Thực hiện & thực thi điều khoản` (mục 9, 7, 13)
  6. `Đóng mua sắm` (mục 10, 13)
- **Xuyên suốt cả vòng đời:** hợp đồng là "luật chơi" ràng buộc cả hai bên. 
- Sponsor, finance hay quản lý chức năng có thúc ép đến đâu thì PM vẫn đi theo điều khoản đã ký và quy trình mua sắm của tổ chức.

### 2. Make-or-Buy Analysis: tự làm hay mua ngoài?

> Đây là câu hỏi đầu tiên: **công việc này đội mình tự làm, hay thuê ngoài?**

* Người ta so sánh **toàn bộ chi phí**, gồm:
  * **Chi phí trực tiếp:** lương nhân viên làm việc đó, giá mua/thuê.
  * **Chi phí gián tiếp:** thời gian làm thủ tục mua sắm, quản lý nhà thầu, họp hành, kiểm tra chất lượng.
* Ngoài tiền, còn cân nhắc: đội mình có đủ kỹ năng không? Có đủ người rảnh không? Có muốn giữ bí mật công nghệ không?

> **Lỗi hay gặp:** Chỉ so sánh "giá thuê" với "lương", quên mất chi phí quản lý nhà thầu. 
- Thuê ngoài không hề "miễn phí công quản lý".

### 3. SOW và TOR: mô tả thứ cần mua

Trước khi nhà thầu báo giá, họ phải biết chính xác bạn cần gì. Tài liệu mô tả đó gọi là:

* **SOW (Statement of Work – Bản mô tả công việc):** mô tả *sản phẩm hoặc dịch vụ* cần mua, được trích từ **Scope Baseline** của dự án.
  - Một SOW tốt cho biết: làm cái gì, tiêu chuẩn chất lượng, thời hạn, địa điểm, cách nghiệm thu.
* **TOR (Terms of Reference – Điều khoản tham chiếu):** có vai trò tương tự, thường dùng khi mua *dịch vụ*.

> **Ghi nhớ:** SOW mập mờ là nguyên nhân số 1 dẫn đến **tranh chấp hợp đồng**. 
  - Giống như dặn thợ "sơn phòng cho đẹp": "đẹp" của bạn và của thợ có thể khác nhau, rồi cãi nhau khi trả tiền.

### 4. Ba nhóm hợp đồng chính

#### 4.1. Fixed-Price (Trọn gói): người bán gánh rủi ro

> Giá được chốt từ đầu. 
> - Phù hợp khi **phạm vi rất rõ ràng và ổn định**.

| Loại | Tên đầy đủ | Cách hoạt động | Ví dụ |
|---|---|---|---|
| **FFP** | Firm Fixed Price | Giá cố định tuyệt đối, không đổi. Loại phổ biến và ít rủi ro nhất cho người mua. | In 500 áo lớp, 100.000đ/áo, tổng 50 triệu |
| **FPIF** | Fixed Price Incentive Fee | Giá cố định nhưng có **thưởng** nếu nhà thầu làm tốt hơn mục tiêu (về chi phí, tiến độ, chất lượng) và có **trần giá** (ceiling). | Xây xong sớm 1 tháng được thưởng thêm |
| **FP-EPA** | Fixed Price with Economic Price Adjustment | Giá cố định nhưng **được điều chỉnh theo chỉ số bên ngoài** (lạm phát, giá hàng hóa). Dùng cho hợp đồng dài hạn. | Hợp đồng 3 năm, giá thép tăng thì giá hợp đồng được điều chỉnh theo công thức đã thỏa thuận |

→ **Với FPIF** (chỉ loại này có giá trần): người mua không bao giờ trả quá giá trần; người bán có động lực làm tiết kiệm.

#### 4.2. Cost-Reimbursable (Hoàn chi phí): người mua gánh rủi ro

- Người mua **hoàn lại mọi chi phí thực tế hợp lệ** cho người bán, **cộng thêm một khoản phí** (lợi nhuận). 
- Phù hợp khi **phạm vi chưa rõ** hoặc **rủi ro kỹ thuật cao** (ví dụ: nghiên cứu, thử nghiệm công nghệ mới), vì không nhà thầu nào dám báo giá cố định cho thứ chưa ai làm.

| Loại | Tên đầy đủ | Khoản phí (lợi nhuận) tính thế nào |
|---|---|---|
| **CPFF** | Cost Plus Fixed Fee | Phí **cố định**, tính từ chi phí ước tính ban đầu. Chi phí thực tế tăng thì phí không tăng theo. |
| **CPIF** | Cost Plus Incentive Fee | Phí **thưởng**, người mua và người bán **chia sẻ theo tỷ lệ** phần tiết kiệm/vượt chi phí (ví dụ 80/20). |
| **CPAF** | Cost Plus Award Fee | Có phí cơ bản và thêm một khoản thưởng dựa trên **đánh giá chủ quan** của người mua về chất lượng làm việc. |

#### 4.3. Time & Material (T&M): hợp đồng lai

* Là hợp đồng **lai (hybrid)**: có điểm giống hoàn chi phí (tổng tiền không cố định, mở rộng dần) và điểm giống trọn gói (**đơn giá được thỏa thuận trước**).
* Phù hợp khi cần **bổ sung nhân sự gấp**, chưa rõ khối lượng việc.
* **Nhược điểm:** giá trị hợp đồng có thể "phình" mà không ai kiểm soát. Cách phòng: đặt **trần giá trị hoặc số giờ tối đa** (hay gọi là Not-To-Exceed).

### 5. So sánh nhanh: ai gánh rủi ro?

| Tiêu chí | Fixed Price | Time & Material | Cost-Reimbursable |
|---|---|---|---|
| Rủi ro tài chính chủ yếu thuộc về | **Người bán** | Chia sẻ (lai) | **Người mua** |
| Khi nào dùng | Phạm vi rõ, ổn định | Cần người gấp, chưa rõ khối lượng | Phạm vi mơ hồ, rủi ro kỹ thuật cao |
| Người mua có thể đổi yêu cầu giữa chừng? | Khó, tốn phí | Dễ | Dễ |
| Động lực của người bán | Tiết kiệm chi phí để giữ lợi nhuận | Làm càng nhiều giờ càng được trả | Ít động lực tiết kiệm (trừ CPIF) |

> **Mẹo thi PMP:** Rủi ro lớn với người mua → chọn Fixed Price (chuyển rủi ro cho người bán). Phạm vi chưa rõ → đừng ép nhà thầu ký Fixed Price, họ sẽ tự cộng thêm tiền "phòng thân" vào giá hoặc làm ẩu để giữ lợi nhuận.

### 6. Liên hệ với quản trị rủi ro

- Trong 5 chiến lược đối phó rủi ro tiêu cực có **Transfer (Chuyển giao)**: đẩy trách nhiệm tài chính của rủi ro sang bên thứ ba. 
- Hợp đồng **Fixed Price** là một công cụ chuyển giao như vậy (ngoài ra còn bảo hiểm, bảo lãnh hiệu suất).
- **Transfer không làm rủi ro biến mất**, chỉ đổi người chịu trách nhiệm tài chính. Nếu nhà thầu phá sản hoặc rút nhân sự giữa chừng, dự án vẫn bị ảnh hưởng (xem mục 9).

### 7. Claims (Khiếu nại) & giải quyết tranh chấp

Khi hai bên bất đồng (ví dụ: nhà thầu cho rằng bạn đổi yêu cầu nên phải trả thêm tiền), thứ tự xử lý theo PMI:

1. **Thương lượng (Negotiation):** ngồi nói chuyện trực tiếp. Luôn thử đầu tiên, rẻ và nhanh nhất.
2. **Giải quyết tranh chấp thay thế (ADR – Alternative Dispute Resolution):**
   * **Mediation (Hòa giải):** bên thứ ba trung lập giúp hai bên tìm tiếng nói chung, *không có quyền ra phán quyết*.
   * **Arbitration (Trọng tài):** bên thứ ba nghe và *đưa ra phán quyết có tính ràng buộc*.
3. **Litigation (Kiện tụng ra tòa):** **phương án cuối cùng**, tốn kém và làm hỏng quan hệ.

### 8. Lựa chọn nhà thầu (Source Selection)

> Việc đánh giá nhà thầu phải **khách quan, công bằng và kiểm toán được (auditable)** theo chính sách mua sắm của tổ chức. *(Kiến thức PMP chung, phần trước chưa nói đến.)*

**Cách làm đúng — đánh giá có cấu trúc:**

1. **Đặt tiêu chí trước** khi nhìn vào nhà thầu cụ thể, dựa trên **SOW** và chính sách mua sắm. Ví dụ: năng lực kỹ thuật, kinh nghiệm, nguồn lực, giá, rủi ro, hiệu quả làm việc trước đây.
2. **Áp dụng cùng một thước đo cho mọi nhà thầu** (thường chấm điểm có trọng số).
3. **Ghi chép lại** điểm số và lý do để người ngoài kiểm tra được.
4. **Đề xuất dựa trên kết quả chấm**, không dựa trên cảm tính.

- **KPI / hiệu quả hợp đồng cũ chỉ là một tiêu chí đầu vào**, không thay thế đánh giá đầy đủ: nó chỉ nhìn quá khứ, và nếu chỉ áp cho nhà thầu mà sponsor thích thì vẫn thiên vị.
- **Không dùng:** sự quen thuộc, hợp tác thành công trước đây, ý kiến miệng của quản lý chức năng. Đây là chủ quan và không kiểm toán được.
- **Sponsor đã "chọn sẵn" nhà thầu** là rủi ro xung đột lợi ích. PM giữ đúng quy trình, không chạy theo áp lực.

### 9. Thực thi điều khoản & quản lý hợp đồng

- Điều khoản hợp đồng là **nghĩa vụ ràng buộc**, không phải "chuyện nội bộ" của nhà thầu. Ví dụ điều khoản **named resources**: nhà thầu phải giữ đúng những người đã nêu tên; rút họ đi giữa chừng là vi phạm.
- **Khi nhà thầu vi phạm,** thứ tự gợi ý: 
  1. `xác nhận điều khoản → yêu cầu khắc phục bằng văn bản → thương lượng cách bù (nếu cần)`
  2. `leo thang theo quy trình khiếu nại (mục 7)`
- **Thực thi trước, biện pháp tạm thời sau.** Mục tiêu là đưa nhà thầu về đúng nghĩa vụ.
- **Tránh:**
  - Chấp nhận vi phạm để "giữ thiện chí" (bỏ quyền đã ký).
  - Dùng nhân lực nội bộ lấp chỗ trống rồi tự gánh chi phí (chuyển gánh nặng sang người mua, có thể bị coi là chấp nhận việc thay người).
  - Thương lượng để giảm nghĩa vụ (xin vắng mặt ít hơn) khi điều khoản đã rõ.
- Thương lượng vẫn là bước đầu của giải quyết tranh chấp (mục 7), nhưng đúng thứ tự là **sau** khi đã khẳng định điều khoản.

### 10. Đóng mua sắm (Close Procurements)

- Mua sắm cần được **đóng chính thức**, kể cả khi dự án hoàn thành sớm hơn kế hoạch. *(Kiến thức PMP chung, phần trước chưa nói đến.)*
- **Thứ tự gợi ý:**
  `kiểm tra điều khoản hợp đồng (kể cả chấm dứt sớm) → xác nhận nhà cung cấp chấp nhận bàn giao → đóng mua sắm chính thức → ghi nhận tài chính → cập nhật tài sản quy trình tổ chức (OPA) và bài học kinh nghiệm`
- **Yêu cầu hoàn tiền** (ví dụ phần thuê thiết bị chưa dùng) chỉ chính đáng khi hợp đồng cho phép. Đọc hợp đồng trước khi cam kết với finance.
- **Tránh:**
  - Trả thiết bị hoặc cập nhật hồ sơ trước khi xác nhận điều khoản.
  - Đưa bộ phận pháp lý vào quá sớm, khi chưa biết có tranh chấp hay không.
  - Thương lượng lại hợp đồng khi việc đã xong.

### 11. Contracting Techniques (Kỹ thuật cấu trúc hợp đồng)

Đừng nhầm hai câu hỏi:

| Câu hỏi | Tên gọi | Ví dụ |
|---|---|---|
| **Trả tiền** kiểu gì? | **Contract type** (mục 4) | FFP, CPIF, T&M |
| **Tổ chức** hợp đồng thế nào cho linh hoạt? | **Contracting technique** | MSA, Multi-tiered, chia increment |

Đề hỏi "what **contracting technique**..." thì thường **không** phải chọn một loại tính tiền như Cost Plus Award Fee.

#### 11.1. Master Services Agreement (MSA – Hợp đồng khung)

- **MSA** là hợp đồng "mẹ", ghi các điều khoản **dùng chung và ít đổi**: bảo mật, bảo hành, sở hữu trí tuệ, thanh toán, giải quyết tranh chấp.
- Mỗi phần việc cụ thể được giao bằng một **SOW** hoặc **work order** (phiếu giao việc) riêng bên dưới, không phải đàm phán lại từ đầu.
- Ví dụ: giống đăng ký gói thành viên một lần (luật chơi chung), sau đó mỗi lần cần gì thì đặt một đơn riêng.
- **Khi nào dùng:** một nhà cung cấp làm nhiều phần việc, hoặc làm nhiều đợt, mỗi phần một cách làm. Ví dụ: một vendor làm cả phần cứng (SOW theo predictive) và phần mềm (SOW theo agile) dưới cùng một MSA.
- Nếu một nhà thầu đủ sức làm trọn gói thì tách ra hai nhà thầu chỉ làm tăng công điều phối và rủi ro tích hợp.

#### 11.2. Multi-tiered Structure (Cấu trúc nhiều tầng)

Thay vì nhét mọi thứ vào một tài liệu, hợp đồng được **chia tầng theo mức độ hay thay đổi**:

| Tầng | Chứa gì | Mức độ thay đổi |
|---|---|---|
| 1. **Master agreement** (MSA) | Bảo hành, trọng tài, bảo mật, trách nhiệm pháp lý | Gần như cố định |
| 2. **Schedule of services** (bảng dịch vụ) | Đơn giá, mô tả sản phẩm/dịch vụ | Thỉnh thoảng đổi |
| 3. **SOW** gọn nhẹ | Phạm vi, tiến độ, ngân sách từng đợt | Đổi thường xuyên |

- Lợi ích: muốn đổi phạm vi chỉ sửa tầng dưới cùng, không phải đàm phán lại cả hợp đồng.
- **Dấu hiệu trong đề:** "một số phần đã rõ ngay từ đầu, phần khác chỉ rõ sau khi nghiệm thu kết quả ban đầu" → **Multi-tiered structure**.

#### 11.3. Các kỹ thuật hợp đồng agile khác

| Kỹ thuật | Cách hoạt động |
|---|---|
| **Fixed-price increments** | Chia nhỏ phạm vi thành từng phần giá cố định, ví dụ theo từng user story |
| **Not-to-exceed T&M** | Trả theo giờ thực tế nhưng có trần (mục 4.3) |
| **Graduated T&M** | Giao sớm thì đơn giá giờ cao hơn (thưởng), giao trễ thì đơn giá thấp hơn |
| **Early cancellation option** | Người mua đã đủ giá trị thì được dừng sớm, trả một phí hủy đã thỏa thuận |
| **Dynamic scope option** | Được đổi phạm vi tại các mốc định trước, ví dụ thay việc ưu tiên thấp bằng việc ưu tiên cao |
| **Team augmentation** | Thuê người của nhà thầu bổ sung thẳng vào đội mình |

- Với hợp đồng theo user story: **Product Owner chấp nhận hoặc từ chối từng story ở Sprint Review**. Đó là bằng chứng nhà thầu đã làm đúng nghĩa vụ của đợt đó, không cần chờ xong toàn bộ.

### 12. Agile Manifesto và hợp đồng

- Giá trị liên quan trực tiếp: **Customer collaboration over contract negotiation** (cộng tác với khách hàng hơn là đàm phán hợp đồng).
- "Over" nghĩa là **ưu tiên vế trái hơn**, không phải bỏ vế phải. Agile **vẫn cần hợp đồng**, nhưng hợp đồng phải chừa chỗ cho cộng tác và thay đổi.
- Ví dụ: khách chưa rõ yêu cầu, nhà thầu đòi ghi thật chi tiết thông số vào hợp đồng rồi làm đúng từng chữ. Kết quả "đúng hợp đồng" nhưng khách không hài lòng → đã bỏ quên giá trị này.
- Bốn giá trị để loại đáp án giả:
  1. **Individuals and interactions** over processes and tools
  2. **Working software** over comprehensive documentation
  3. **Customer collaboration** over contract negotiation
  4. **Responding to change** over following a plan
- **Bẫy:** "Business people and developers must work together" là một trong **12 principles**, không phải một trong 4 giá trị.

### 13. Walkthrough và Procurement Audit

#### 13.1. Walkthrough (Cùng đi xem tại chỗ)

- Người mua và người bán **cùng xem trực tiếp công việc đang làm** (ví dụ đi một vòng công trường) để **hiểu giống nhau** về tiến độ và chất lượng.
- **Dấu hiệu trong đề:** nghi nhà thầu trễ, nhà thầu nói "vẫn đúng kế hoạch", câu hỏi cần **mutual understanding of work in progress** → **Walkthrough**.
- Không chọn **EVA** ở đây: số liệu do nhà thầu báo cáo chính là thứ đang bị nghi ngờ. Cũng chưa cần ADR hay audit.
- Ở giai đoạn đóng: khách đã walkthrough và **chính thức chấp nhận** bàn giao thì không nghiệm thu lại, mà đi tiếp các bước đóng (mục 10).

#### 13.2. Procurement Audit (Kiểm toán mua sắm)

- Là việc **rà soát có hệ thống quá trình mua sắm**, từ lập kế hoạch mua sắm đến quản lý hợp đồng.
- Mục đích: tìm điều làm tốt và chưa tốt để **áp dụng cho lần mua sắm khác** (bài học kinh nghiệm).
- Nó **không** phải là: cách nghiệm thu sản phẩm từng sprint, một loại hợp đồng, hay cách giải quyết tranh chấp.

#### 13.3. Chọn cái nào?

| Tình huống | Chọn |
|---|---|
| Hai bên hiểu khác nhau về công việc đang làm | **Walkthrough** |
| Cần xác nhận user story đã đạt (agile) | **Sprint Review** (PO duyệt) |
| Muốn đánh giá quy trình mua sắm đã làm đúng chưa, rút bài học | **Procurement audit** |
| Đã bất đồng và thương lượng không xong | **ADR** (mục 7) |

> **Tóm tắt:** hợp đồng là luật chơi. Đọc điều khoản trước, làm đúng quy trình, tiêu chí đặt trước và áp đồng đều; áp lực từ sponsor hay finance không đổi luật.

## **Additional**

### **Điều kiện phụ thuộc**

1. [Risk](./pmp_risk.md)
2. [Contingency Reserve](./pmp_contingency-reserve.md)
3. [WBS](./pmp_wbs.md) (nguồn của Scope Baseline dùng để viết SOW).

### **Ví dụ số cho FPIF** (để hiểu cơ chế chia sẻ):

* Chi phí mục tiêu (Target cost): 100 triệu
* Lợi nhuận mục tiêu (Target fee): 10 triệu → Giá mục tiêu (Target price) = 110 triệu
* Giá trần (Ceiling price): 120 triệu
* Tỷ lệ chia sẻ chênh lệch (Share ratio): người mua 80% / người bán 20%

| Chi phí thực tế | Chênh lệch so với 100 triệu | Phần người bán | Lợi nhuận người bán | Người mua trả |
|---|---|---|---|---|
| 90 triệu | Tiết kiệm 10 | được chia 2 | 10 + 2 = **12** | 90 + 12 = **102** |
| 110 triệu | Vượt 10 | gánh 2 | 10 − 2 = **8** | 110 + 8 = **118** |
| 130 triệu | Vượt 30 | bị chặn bởi giá trần | Lỗ **10** | **120** (tối đa) |

## **Ví dụ thực tế: ứng dụng đặt món căng-tin trường**

Nhóm dự án cần thuê ngoài một số việc. Chọn hợp đồng nào?

| Phần việc | Tình huống | Hợp đồng hợp lý | Lý do |
|---|---|---|---|
| In 200 poster quảng bá | Số lượng, kích thước, giấy đều rõ | **FFP** | Phạm vi cố định, giá chốt luôn |
| Thuê freelancer hỗ trợ lập trình trong 2 tuần, chưa biết cần bao nhiêu việc | Khối lượng chưa rõ, cần người gấp | **T&M** (có trần giờ) | Trả theo giờ thực tế, linh hoạt |
| Thử nghiệm công nghệ nhận diện khuôn mặt để lấy món, chưa ai trong nhóm làm | Rủi ro kỹ thuật cao, phạm vi mờ | **Cost-Reimbursable** (ví dụ CPIF) | Không nhà thầu nào báo giá cố định cho việc chưa biết trước |

### Question Bank

| Câu | Lượt | Ngày | Chọn → Đúng | Task | Nguyên nhân |
| --- | --- | --- | --- | --- | --- |
| domain-business-Q52 | 1 | 20/11/2026 | A → D | BE3 | R5 |
| domain-people-Q32 | 1 | 19/11/2026 | C → B | PE3 | R3;R5 |
| domain-process-Q10 | 1 | 20/11/2026 | A → B | PR10 | R1 |
| domain-process-Q26 | 2 | 29/11/2026 | D → A | PR5 | chưa ghi |
| domain-process-Q59 | 1 | 20/11/2026 | C → B | PR5 | R2 |
| domain-process-Q63 | 1 | 20/11/2026 | A → C | PR5 | R5 |
| full-test-01-Q29 | 1 | 24/11/2026 | C → A | PR5 | chưa ghi |
| full-test-01-Q51 | 1 | 24/11/2026 | A → D | PR5 | chưa ghi |
| full-test-01-Q114 | 1 | 24/11/2026 | B → A | PR5 | chưa ghi |
| full-test-01-Q125 | 1 | 24/11/2026 | D → A | PR5 | chưa ghi |
| full-test-01-Q136 | 1 | 24/11/2026 | B → D | PR5 | chưa ghi |
| full-test-01-Q178 | 1 | 24/11/2026 | D → A | PR5 | chưa ghi |
