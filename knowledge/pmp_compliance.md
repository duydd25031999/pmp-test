# **Compliance & Compliance Audit (Tuân thủ & Kiểm toán tuân thủ)**

## **Main Knowledge**

### 1. Bản chất của tuân thủ

Dự án phải tuân thủ nghiêm ngặt:

| Nhóm | Ví dụ | Giải thích |
|---|---|---|
| **Pháp luật** | Luật bảo vệ dữ liệu cá nhân, luật an toàn thông tin | Vi phạm có thể bị phạt, kiện, đình chỉ |
| **Tiêu chuẩn dữ liệu quốc tế** | **GDPR** (bảo vệ dữ liệu cá nhân ở EU), **HIPAA** (bảo mật thông tin sức khỏe ở Mỹ) | Áp dụng nếu dự án xử lý dữ liệu của người thuộc phạm vi đó |
| **Tiêu chuẩn kỹ thuật/quản lý** | **ISO** (ví dụ ISO 27001 về an toàn thông tin, ISO 9001 về quản lý chất lượng) | Thường là điều kiện để được khách hàng lớn nhận |
| **Cam kết xã hội** | **ESG** (Môi trường – Xã hội – Quản trị) | Ví dụ: chọn nhà cung cấp có đạo đức, tiết kiệm năng lượng |
| **Chính sách nội bộ** | Quy tắc bảo mật của công ty, quy trình mua sắm | Do chính tổ chức đặt ra |
| **Hợp đồng & yêu cầu bắt buộc của khách hàng** | Điều khoản yêu cầu nhà cung cấp có chứng nhận còn hiệu lực; client yêu cầu *"certified suppliers are mandatory"* | Vi phạm dẫn đến tranh chấp, phạt hợp đồng, bị bác bỏ nghiệm thu |

- **Điểm chung của mọi nhóm trên:** đây là **yêu cầu bắt buộc** (*mandatory*), **không phải ràng buộc có thể đánh đổi** như tiến độ hay chi phí (xem mục 7).

### 2. Regulatory Compliance vs. Project Compliance

Hai khái niệm này dễ nhầm. Cách nhớ: **"Cái gì" và "Làm như thế nào"**.

| | **Regulatory Compliance** *("Cái gì")* | **Project Compliance** *("Làm như thế nào")* |
|---|---|---|
| Quy mô | **Vĩ mô**, toàn tổ chức | **Vi mô**, trong một dự án |
| Thời gian | **Liên tục, vĩnh viễn** | **Tạm thời**, trong vòng đời dự án |
| Là gì | Quy chế pháp lý bắt buộc | Chuyển hóa quy chế đó thành **checkpoint, quy trình nghiệp vụ, tiêu chuẩn kỹ thuật** cụ thể |
| Ví dụ | "Phải bảo vệ dữ liệu cá nhân của người dùng" | "Mọi mật khẩu phải được mã hóa, có bước review bảo mật ở mỗi sprint, dữ liệu sinh viên chỉ lưu trên máy chủ trong nước" |

→ **Quy định** nói bạn *phải* làm gì. **Project Compliance** là cách *đội bạn* thực hiện nó hằng ngày.

### 3. Tuân thủ trong môi trường Agile: không "gác cổng" ở cuối

* **Cách cũ (kiểu gác cổng):** làm xong mới mời bộ phận pháp lý/bảo mật kiểm tra cuối cùng. Nếu phát hiện lỗi lúc đó thì phải sửa lại cả khối, rất tốn kém.
* **Cách Agile:** đưa yêu cầu tuân thủ **vào thẳng Definition of Done (DoD)** của từng sprint.

> Ví dụ DoD có tuân thủ: "Một tính năng chỉ được coi là Done khi: (1) code đã review, (2) có unit test, (3) dữ liệu cá nhân đã được mã hóa, (4) đã qua quét bảo mật".
> Nghĩa là **không có tính năng nào được coi là hoàn thành nếu chưa vượt qua kiểm định tuân thủ.**

Lợi ích: phát hiện sai sót sớm, mỗi sprint đều "sạch", không dồn đống rủi ro đến phút chót.

### 4. Đặc tính "đuôi dài" (Long-tail) của rủi ro tuân thủ

* Một lỗi tuân thủ (ví dụ: **quên mã hóa dữ liệu**) thường **không biểu hiện gì lúc làm dự án**: ứng dụng vẫn chạy ngon, khách hàng vẫn hài lòng.
* Nhưng vài năm sau, khi bị tấn công và dữ liệu bị lộ, hậu quả mới **bùng nổ**: phạt tiền nặng, kiện tụng, mất uy tín, mà lúc đó **dự án đã đóng và đội PM đã giải tán** từ lâu.
* Bài học: *"chưa thấy sự cố" không có nghĩa là "đã tuân thủ".* Tuân thủ phải kiểm tra bằng bằng chứng, không phải bằng cảm giác.

### 5. Compliance Audit (Kiểm toán tuân thủ)

* Là quy trình kiểm tra **có cấu trúc** và **độc lập**, do một bên **không trực tiếp làm công việc đó** thực hiện: có thể là **kiểm toán nội bộ** của tổ chức (độc lập với đội dự án) hoặc **bên ngoài** (bên thứ ba, cơ quan quản lý).
* Mục đích: **xác thực biện pháp kiểm soát tuân thủ có thực sự hiệu quả** và **có bằng chứng auditable** (có thể kiểm tra lại được).

| Tiêu chí | Giải thích | Ví dụ |
|---|---|---|
| **Có cấu trúc** | Theo checklist/tiêu chuẩn định sẵn, không kiểm tra tùy hứng | Kiểm tra từng điều khoản của ISO 27001 |
| **Độc lập** | Người kiểm tra không phải người đã làm công việc đó | Không tự chấm bài của mình |
| **Dựa trên bằng chứng** | Cần hồ sơ, log, biên bản, ảnh chụp cấu hình, báo cáo test | Nhật ký ai truy cập dữ liệu, biên bản review bảo mật |
| **Kết quả** | Báo cáo kiểm toán: đạt/không đạt, danh sách điểm cần khắc phục | "Phát hiện 2 điểm chưa tuân thủ, cần khắc phục trước ngày X" |

> **Câu thần chú của kiểm toán viên:** *"Nếu không có bằng chứng thì coi như chưa làm."*

### 6. Compliance Audit khác gì với các hoạt động khác?

| | **Compliance Audit** | **QC (Control Quality)** | **Quality Audit** |
|---|---|---|---|
| Hỏi gì | "Có tuân thủ quy định/luật/tiêu chuẩn không?" | "Sản phẩm có đạt yêu cầu kỹ thuật không?" | "Quy trình chất lượng có được thực hiện đúng không?" |
| Đối tượng | Biện pháp kiểm soát tuân thủ | Sản phẩm đầu ra | Quy trình |

### 7. (!) Khi tuân thủ đối đầu với áp lực tiến độ / chi phí

> **Quy tắc vàng:** **Tuân thủ bắt buộc > Tiến độ / Chi phí.** Tiến độ, chi phí, phạm vi là ràng buộc **có thể đánh đổi**. Yêu cầu của luật, quy định, hợp đồng và yêu cầu *mandatory* của khách hàng thì **không đánh đổi được**, vì mức chấp nhận rủi ro tuân thủ gần như bằng 0.

#### Ai cũng không "miễn" được yêu cầu bắt buộc

- **Sponsor** có quyền lớn trong dự án (ngân sách, ưu tiên), nhưng **không có quyền bỏ qua** luật, quy định, điều khoản hợp đồng, hay yêu cầu mà **client đã nói là bắt buộc**.
- Khi sponsor hoặc client gây áp lực *"cứ làm tiếp cho kịp"*, PM **không chạy theo**, nhưng cũng **không chỉ nói "không"**.

#### PM làm gì? (4 bước)

1. **Không để công việc vi phạm tiếp tục.** Nếu cần thì **tạm dừng có thời hạn** phần việc liên quan, *cho đến khi* điều kiện tuân thủ được **xác minh bằng bằng chứng** (chứng nhận, hồ sơ, biên bản). Lời hứa *"sắp có"* chưa phải là bằng chứng.
2. **Truyền thông và hợp tác với stakeholder.** Giải thích cho sponsor và client vì sao không thể đánh đổi (rủi ro phạt, kiện, bị bác nghiệm thu, rủi ro "đuôi dài"), và **quản lý kỳ vọng** của họ.
3. **Tìm phương án giảm tác động tiến độ** *trong khuôn khổ tuân thủ*: giao trước phần đã đạt chuẩn, bổ sung người có đủ năng lực, lập lại kế hoạch. Thay đổi đụng đến baseline thì đi qua **ICC** (xem `pmp_icc.md`).
4. **Ghi nhận** vào Issue Log / Risk Register và theo dõi đến khi khắc phục xong.

#### Tuân thủ của nhà cung cấp (Supplier Compliance)

- Dự án **chịu trách nhiệm** về tuân thủ của **cả phần việc thuê ngoài**. Nhà cung cấp vi phạm thì sản phẩm của dự án cũng vi phạm.
- Chứng nhận **có thời hạn**: phải kiểm tra **không chỉ lúc chọn nhà cung cấp** mà cả **trong suốt hợp đồng** (chứng nhận hết hạn = *"lacks the required updated certification"*).
- PM phối hợp với **procurement manager** để **thực thi điều khoản hợp đồng**, không tự ý "linh động" cho nhà cung cấp làm tiếp khi chưa đủ điều kiện.

#### Năng lực nhân sự là điều kiện của tuân thủ

- Tuân thủ không tự xảy ra, mà cần **người có đủ năng lực** để thực hiện đúng. Khi **thiếu người có kinh nghiệm** mà vẫn bị ép **đẩy nhanh**, rủi ro sai sót tuân thủ tăng mạnh.
- Cảnh báo của **QA / chuyên gia** (*"cần người có kinh nghiệm mới đạt acceptance criteria"*) là **dữ kiện then chốt**, không phải ý kiến để gạt đi. Sản phẩm giao sớm mà không đạt acceptance criteria thì cũng **không được nghiệm thu**.

### 8. (!) Rủi ro Vendor không tuân thủ: vendor vi phạm, dự án lãnh hậu quả

> **Nguyên tắc cốt lõi:** *"Có thể thuê ngoài công việc, nhưng không thể thuê ngoài trách nhiệm."* Trong mắt khách hàng, cơ quan quản lý và kiểm toán viên, sản phẩm do vendor làm vẫn là **sản phẩm của dự án**. Vendor vi phạm luật thì **dự án và tổ chức của mình cũng bị coi là vi phạm**.

#### Vendor vi phạm ảnh hưởng đến dự án như thế nào?

```
[ Vendor vi phạm luật / quy định ]
        │
        ├──► Pháp lý: tổ chức mình bị phạt, bị kiện, bị đình chỉ (VD: bên kiểm soát dữ liệu chịu trách nhiệm cả khi bên xử lý dữ liệu vi phạm)
        ├──► Tiến độ: phải dừng phần việc của vendor, chờ khắc phục hoặc tìm vendor thay thế
        ├──► Chi phí: làm lại phần việc vi phạm, chi phí chuyển đổi vendor, tiền phạt
        ├──► Phạm vi & Chất lượng: deliverable bị **bác bỏ khi nghiệm thu / kiểm toán**
        └──► Uy tín: khách hàng mất niềm tin vào **tổ chức mình**, không phải vào vendor
```

- **Rủi ro "đuôi dài" còn nặng hơn với vendor:** dự án **khó nhìn thấy** vendor làm việc thế nào bên trong. Vi phạm (VD: lưu dữ liệu sai nơi, dùng lao động trái phép, nguyên liệu không đạt chuẩn) có thể chỉ lộ ra sau khi dự án đã đóng.
- **Vendor của vendor (sub-vendor):** vendor thuê lại bên khác cũng phải tuân thủ cùng yêu cầu. Rủi ro lan theo cả chuỗi cung ứng.

#### Quản lý rủi ro vendor theo vòng đời mua sắm

| Giai đoạn | PM / Procurement làm gì |
|---|---|
| **1. Trước khi chọn vendor** (*Due diligence*) | Kiểm tra **giấy phép, chứng nhận còn hiệu lực, lịch sử vi phạm**; đưa tiêu chí tuân thủ vào **tiêu chí lựa chọn nhà cung cấp** (*source selection criteria*). Vendor không đạt thì loại ngay từ đầu |
| **2. Khi ký hợp đồng** | Ghi rõ **nghĩa vụ tuân thủ** của vendor; **quyền kiểm toán** (*right to audit*) của bên mua; nghĩa vụ **thông báo ngay** khi chứng nhận hết hạn hoặc có vi phạm; **bồi hoàn** (*indemnification*); quyền **chấm dứt hợp đồng** khi vi phạm; buộc vendor áp dụng cùng yêu cầu cho sub-vendor (*flow-down clause*) |
| **3. Trong khi thực hiện** | **Theo dõi hạn chứng nhận**; kiểm tra định kỳ, **yêu cầu bằng chứng** (hồ sơ, log, biên bản), không tin vào lời cam kết. Đưa yêu cầu tuân thủ của vendor vào tiêu chí nghiệm thu từng đợt giao hàng |
| **4. Khi phát hiện vi phạm** | Ghi vào **Issue Log**; **tạm dừng** phần việc bị ảnh hưởng; báo **procurement / pháp chế**; thực thi điều khoản hợp đồng; đánh giá tác động và đi qua **ICC** nếu đụng baseline; **truyền thông** với stakeholder (xem mục 7) |

#### Ghi vào Risk Register và chọn chiến lược ứng phó

- **Viết rủi ro theo cấu trúc Nguyên nhân – Sự kiện – Tác động:** *"Do vendor X lưu trữ dữ liệu tại máy chủ nước ngoài (nguyên nhân), dự án có thể vi phạm quy định lưu trữ dữ liệu trong nước (sự kiện), dẫn đến bị phạt, phải chuyển đổi hạ tầng và trễ phát hành (tác động)"*. Chỉ định **Risk Owner** (thường là PM phối hợp procurement).

| Chiến lược | Ví dụ với rủi ro vendor |
|---|---|
| **Avoid** (Né tránh) | Không chọn vendor không chứng minh được tuân thủ |
| **Transfer** (Chuyển giao) | Điều khoản bồi hoàn, yêu cầu vendor mua bảo hiểm trách nhiệm |
| **Mitigate** (Giảm nhẹ) | Kiểm toán định kỳ, theo dõi hạn chứng nhận, yêu cầu bằng chứng ở mỗi đợt giao |
| **Accept** (Chấp nhận) | Chỉ khi rủi ro rất thấp, kèm **Contingency Reserve** và **vendor dự phòng** |

> ⚠️ **Bẫy "Transfer":** Hợp đồng chỉ chuyển được **thiệt hại tài chính** sang vendor (vendor bồi hoàn tiền). **Trách nhiệm pháp lý trước cơ quan quản lý** và **thiệt hại uy tín** vẫn thuộc về tổ chức mình. Vì vậy với rủi ro tuân thủ, **Transfer không bao giờ đủ một mình**, mà phải đi kèm **Avoid / Mitigate**.

## **Additional**

### **Điều kiện phụ thuộc**

> [Risk](./pmp_risk.md), Risk Appetite & Thresholds (mức độ rủi ro tuân thủ mà tổ chức chấp nhận gần như bằng 0)

Xem thêm: [Quality Assurance vs. Quality Control](./pmp_qa_qc.md), [Risk Register](./pmp_risk-register.md) (rủi ro tuân thủ cần được ghi vào sổ).

### **Ví dụ thực tế: ứng dụng đặt món căng-tin**

Ứng dụng lưu **họ tên, mã sinh viên, lịch sử mua hàng và thông tin thanh toán** của sinh viên.

| Bước | Hành động |
|---|---|
| Xác định quy định | Luật/nghị định về bảo vệ dữ liệu cá nhân của Việt Nam; quy định của cổng thanh toán; chính sách bảo mật của trường |
| Chuyển thành Project Compliance | Mã hóa dữ liệu thanh toán; chỉ nhân viên được cấp quyền mới xem được thông tin cá nhân; xóa dữ liệu khi sinh viên tốt nghiệp |
| Đưa vào DoD | "Done" = đã mã hóa + đã review bảo mật + có log truy cập |
| Audit | Trước khi phát hành, phòng an ninh thông tin của trường (bên thứ ba) kiểm tra hồ sơ và cấu hình |
| Sau dự án | Giao cho người chủ hệ thống (Benefit Owner/BAU) tiếp tục kiểm tra định kỳ |

### **Ví dụ thực tế: Vendor không tuân thủ trong dự án ứng dụng căng-tin**

> *Tiếp nối ví dụ trên. Tình huống và con số là giả định để minh họa.*

#### ❌ Kịch bản KHÔNG quản lý rủi ro vendor

- Đội dự án thuê **Vendor A** cung cấp dịch vụ lưu trữ đám mây vì **giá rẻ nhất**. Không ai kiểm tra máy chủ đặt ở đâu.
- App ra mắt suôn sẻ, sinh viên dùng nhiều, nhà trường hài lòng (**"chưa thấy sự cố"**).
- 6 tháng sau, đợt **kiểm tra của cơ quan quản lý** phát hiện dữ liệu sinh viên được lưu ở **máy chủ nước ngoài**, vi phạm yêu cầu *"dữ liệu sinh viên chỉ lưu trên máy chủ trong nước"*.
- **Hậu quả rơi vào nhà trường và dự án, không phải Vendor A:**
	- Nhà trường bị **phạt** và phải báo cáo giải trình.
	- Phải **chuyển toàn bộ dữ liệu** sang nhà cung cấp mới: tốn thêm tiền, app phải **tạm ngừng** vài ngày.
	- Sinh viên và phụ huynh **mất niềm tin** vào **nhà trường**.
	- Hợp đồng với Vendor A không có điều khoản tuân thủ hay bồi hoàn, nên **không đòi được gì**.

#### ✅ Kịch bản CÓ quản lý rủi ro vendor

| Giai đoạn | Hành động |
|---|---|
| **Risk Register** | Ghi rủi ro *"vendor lưu trữ vi phạm quy định lưu trữ dữ liệu trong nước"*, Risk Owner: PM + phòng mua sắm |
| **Chọn vendor** | Tiêu chí bắt buộc: **máy chủ đặt tại Việt Nam**, có chứng nhận an toàn thông tin (VD: ISO 27001) **còn hiệu lực**. Vendor A không chứng minh được nên bị **loại** (Avoid) |
| **Hợp đồng với Vendor B** | Nghĩa vụ lưu trữ trong nước; **quyền kiểm toán** của nhà trường; thông báo trong 24 giờ nếu có sự cố hoặc chứng nhận hết hạn; **bồi hoàn** thiệt hại; quyền chấm dứt hợp đồng khi vi phạm |
| **Trong khi thực hiện** | Mỗi quý yêu cầu Vendor B gửi **bằng chứng** vị trí máy chủ và chứng nhận còn hạn; lịch nhắc **hạn chứng nhận** trước 60 ngày |
| **Khi chứng nhận của Vendor B sắp hết hạn** | PM phát hiện sớm nhờ lịch nhắc, yêu cầu Vendor B gia hạn **trước** ngày hết hạn, đồng thời chuẩn bị **vendor dự phòng** |

➔ Rủi ro được chặn **từ khâu chọn vendor**, và nếu có vấn đề thì phát hiện **trước khi** thành vi phạm.

#### Liên hệ đề thi (Q55)

- *"Supplier lacks the required updated certification"* chính là tình huống ở bước **"Khi phát hiện vi phạm"**: **tạm dừng** phần việc của vendor cho đến khi **xác minh được chứng nhận**, đồng thời **thực thi điều khoản hợp đồng**.
- Nếu dự án đã làm tốt bước **"Trong khi thực hiện"** (theo dõi hạn chứng nhận), tình huống này đã được phát hiện **trước khi** vendor vi phạm.

### **Câu hỏi để bạn tự ôn**

1. "Cái gì" và "làm như thế nào" trong Regulatory Compliance và Project Compliance khác nhau thế nào? Cho ví dụ.
2. Vì sao Agile đưa tuân thủ vào DoD thay vì kiểm tra một lần ở cuối?
3. Giải thích "đặc tính đuôi dài" của rủi ro tuân thủ bằng một ví dụ.
4. Vì sao audit phải do bên **độc lập** thực hiện?
5. Dự án của bạn vừa tuân thủ GDPR đủ giấy tờ nhưng không có log ghi lại ai đã truy cập dữ liệu. Kiểm toán viên sẽ đánh giá thế nào? Tại sao?


### Nhận diện nhanh trong đề thi

| Dấu hiệu | Ý nghĩa |
|---|---|
| *"mandatory"*, *"regulations"*, *"certified"*, *"contract terms"*, *"to ensure compliance"* | Yêu cầu **bắt buộc** ➔ đáp án đúng phải **giữ tuân thủ** |
| *"to avoid delays"*, *"appease the client"*, *"sponsor urges / supports accelerating"* | **Chi tiết gây nhiễu**: áp lực tiến độ |
| *"QA manager warns..."*, *"procurement manager warns..."* | **Cảnh báo chuyên môn**: thường chỉ đúng hướng của đáp án |

| Dạng đáp án SAI hay gặp | Vì sao sai |
|---|---|
| *"Chấp nhận công việc để giữ tiến độ, dù có rủi ro tuân thủ"* | Tự thừa nhận vi phạm. Đặt tiến độ lên trên yêu cầu bắt buộc |
| *"Cho nhà cung cấp vừa làm tiếp vừa xin chứng nhận"* | Công việc vẫn được làm trong lúc **chưa đủ điều kiện**, chưa có bằng chứng |
| *"Ưu tiên việc cho kịp tiến độ, xếp việc tuân thủ xuống thứ yếu"* | Tuân thủ không bao giờ là "thứ yếu". Đẩy tuân thủ về sau chính là kiểu **gác cổng ở cuối** (mục 3) |
| *"Thuê người tạm thời và thưởng để họ chạy kịp tiến độ"* | Không giải quyết vấn đề **năng lực / kinh nghiệm**, còn khuyến khích làm vội |
| *"Tìm nhà cung cấp mới"* (khi vi phạm đang xảy ra) | Có thể là bước sau, nhưng **không xử lý vi phạm hiện tại** |

### Question

| Câu | Lượt | Ngày | Chọn → Đúng | Task | Nguyên nhân |
| --- | ---: | --- | --- | --- | --- |
| domain-business-Q42 | 1 | 20/11 | A → C | BE2 | R1 |
| domain-business-Q50 | 1 | 20/11 | B → A | BE2 | R2 |
| domain-business-Q78 | 1 | 20/11 | A → B | BE2 | R2 |
| domain-people-Q14 | 2 | 28/11 | A;E → D;E | PE6 | chưa ghi |
| domain-people-Q29 | 1 | 19/11 | C → D | PE5 | R5 |
| domain-people-Q62 | 2 | 28/11 | C → D | PE6 | chưa ghi |
| domain-people-Q74 | 1 | 19/11 | B → C | PE7 | R5 |
| domain-people-Q74 | 2 | 28/11 | B → C | PE7 | chưa ghi |
| domain-process-Q28 | 2 | 29/11 | B → D | PR2 | chưa ghi |
| domain-process-Q55 | 1 | 20/11 | A → C | PR5 | R4 |
| domain-process-Q60 | 1 | 20/11 | D → C | PR4 | R4 |
| domain-process-Q60 | 2 | 29/11 | D → C | PR4 | chưa ghi |
| full-test-01-Q22 | 1 | 24/11 | D → B | BE2 | chưa ghi |
| full-test-01-Q38 | 1 | 24/11 | C → D | BE2 | chưa ghi |
| full-test-01-Q97 | 1 | 24/11 | B → A | BE2 | chưa ghi |
| full-test-01-Q142 | 1 | 24/11 | C → B | BE2 | chưa ghi |
| mock-test-01-Q20 | 1 | 23/11 | B → D | BE2 | R1;R2 |
| mock-test-01-Q20 | 2 | 26/11 | B → D | BE2 | R1;R2 |