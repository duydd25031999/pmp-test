# **Agile Suitability & Project Tailoring (Bộ lọc thích ứng & Cắt may dự án)**

## **Main Knowledge**

### 1. Suitability Filter: Dự án này có hợp với Agile không?

PMBOK khuyến khích dùng **bộ lọc thích ứng** *trước khi* chọn cách tiếp cận. Hai công cụ phổ biến:

#### 1.1. Ma trận Stacey (Stacey Matrix)

Đánh giá hai trục: **độ rõ ràng của yêu cầu** (*Requirements*) và **độ chắc chắn của công nghệ/giải pháp** (*Technology*).

| Yêu cầu | Công nghệ | Loại dự án | Cách tiếp cận phù hợp |
|---|---|---|---|
| Rõ ràng | Đã biết rõ | **Simple** (đơn giản) | Quy trình chuẩn, Predictive |
| Khá rõ | Còn một số điểm chưa chắc | **Complicated** (phức tạp nhưng phân tích được) | Predictive hoặc Hybrid |
| Mơ hồ | Chưa chắc | **Complex** (phức hợp) | **Agile** (thử – học – chỉnh) |
| Rất mơ hồ | Rất chưa chắc | **Chaotic** (hỗn loạn) | Hành động trước để ổn định tình hình, sau đó mới tổ chức |

Quy tắc: **càng mơ hồ và không chắc chắn, càng nghiêng về Adaptive/Agile.**

#### 1.2. Radar Chart (Biểu đồ mạng nhện)

Chấm điểm nhiều tiêu chí rồi vẽ thành hình mạng nhện. Các nhóm tiêu chí thường dùng:

| Nhóm | Câu hỏi gợi ý |
|---|---|
| **Văn hóa tổ chức** | Có tin tưởng và cho phép đội tự quyết không? Dám thử sai không? |
| **Đội ngũ** | Đội nhỏ, có kinh nghiệm, có tự tổ chức được không? Có làm việc cùng nhau không? |
| **Tính chất sản phẩm/dự án** | Có thể giao từng phần không? Yêu cầu thay đổi nhiều không? Mức nghiêm trọng (criticality) thế nào? |
| **Khách hàng** | Khách hàng có thể tham gia thường xuyên, phản hồi nhanh không? |

→ Hình mạng nhện **lệch về phía "hợp"** thì dùng Agile; lệch về phía "không hợp" thì cân nhắc Predictive hoặc Hybrid.

### 2. Quy trình Tailoring 4 bước của PMBOK

```
Bước 1             Bước 2                Bước 3              Bước 4
Chọn approach  →  Cắt may cho        →  Cắt may cho     →  Cải tiến
ban đầu           TỔ CHỨC               DỰ ÁN               LIÊN TỤC
(Predictive /     (khớp quy chế,        (quy mô, mức        (qua
Adaptive /        stage-gate, PMO)      nghiêm trọng,       Retrospective)
Hybrid)                                 địa lý đội)
```

| Bước | Làm gì | Ví dụ |
|---|---|---|
| **1. Chọn approach ban đầu** | Dựa vào Suitability Filter chọn Predictive, Adaptive hay Hybrid | App thử nghiệm → Adaptive |
| **2. Cắt may cho Tổ chức** | Điều chỉnh để **khớp với quy chế, stage-gate, quy trình PMO** chung của tổ chức | Tổ chức yêu cầu duyệt ngân sách theo quý → thêm mốc duyệt vào kế hoạch Agile |
| **3. Cắt may cho Dự án** | Tùy chỉnh theo **quy mô, độ nghiêm trọng (criticality), vị trí địa lý đội** | Đội làm từ xa ở 3 múi giờ → daily họp online bằng văn bản + 1 buổi họp chung |
| **4. Cải tiến liên tục** | Liên tục điều chỉnh quy trình dựa vào kinh nghiệm thực tế | Retrospective: "Sprint 2 tuần quá dài với đội mình, đổi thành 1 tuần" |

### 3. Hai cái bẫy: Over-tailoring và Under-tailoring

| | **Over-tailoring (cắt may quá tay)** | **Under-tailoring (cắt may quá ít)** |
|---|---|---|
| Biểu hiện | **Bỏ quá nhiều** quy trình, tài liệu, kiểm soát | **Giữ nguyên** nguyên bộ quy trình nặng nề, không chỉnh gì |
| Hậu quả | Hỗn độn, vô kỷ luật, thiếu tài liệu cần thiết, rủi ro tăng | Thủ tục hành chính rườm rà, **bóp nghẹt sáng tạo** và tốc độ |
| Ví dụ | Dự án y tế mà "bỏ luôn tài liệu kiểm thử vì Agile không cần" | Dự án app nhỏ nội bộ mà phải làm 40 trang tài liệu và 5 cấp duyệt |

> **Mục tiêu:** vừa đủ để đạt mục tiêu, **không thừa, không thiếu**.

### 4. Cắt may dựa trên mức nghiêm trọng (Criticality)

| Mức độ nghiêm trọng | Ví dụ | Hướng cắt may |
|---|---|---|
| **Life-critical** (liên quan tính mạng) | Thiết bị y tế, điều khiển bay, phanh ô tô | Nghiêng về **Predictive** với **quy trình đảm bảo chất lượng cực nghiêm**, tài liệu và truy vết đầy đủ |
| **Mức trung bình** | Hệ thống thanh toán, ứng dụng tài chính | **Hybrid**: Agile linh hoạt + kiểm soát chặt phần bảo mật, tuân thủ |
| **Rủi ro thấp** | Công cụ nội bộ, website giới thiệu, app thử nghiệm | **Agile siêu gọn nhẹ** để chạy nhanh |

(Họ phương pháp **Crystal** cũng phân cấp theo quy mô đội và mức nghiêm trọng của dự án.)

### 5. Tailoring là liên tục (Ongoing Tailoring)

* **Không phải việc một lần lúc khởi động dự án.**
* PM phải **thanh tra và thích ứng quy trình** tại:
  * Mỗi **Retrospective** (Agile).
  * Mỗi **Phase Gate / điểm kết thúc giai đoạn** (Predictive/Hybrid).
* Khi đội lớn lên, khách hàng đổi, hoặc rủi ro mới xuất hiện → quy trình cũng phải thay đổi theo.

### 6. Các yếu tố thường dùng để cắt may

* **Quy mô** dự án và đội ngũ.
* **Độ phức tạp** và độ bất định.
* **Mức nghiêm trọng** nếu thất bại.
* **Vị trí địa lý** (cùng văn phòng hay từ xa).
* **Văn hóa** và quy định của tổ chức.
* **Mức độ tham gia** của khách hàng.
* Yêu cầu **tuân thủ** pháp lý.

### 7. Project Matrix: đánh giá dự án qua Quy mô × Bất định × Phức tạp

#### 7.1. Project Matrix là gì?

* **Project Matrix** (ma trận đánh giá dự án) là một công cụ **chấm điểm dự án theo nhiều chiều cùng lúc**, thường là **Quy mô (Size)**, **Độ bất định (Uncertainty)** và **Độ phức tạp (Complexity)**. Kết quả giúp PM quyết định **dự án cần được quản lý ở mức nào và theo cách nào**.
* Đây là **cách làm phổ biến trong thực tế**, không phải một biểu mẫu cố định của PMBOK. Nhiều tổ chức tự xây ma trận riêng để **phân loại dự án** (ví dụ: dự án hạng 1, 2, 3) và lưu thành tài sản quy trình của tổ chức (OPA).
* **Ý tưởng cốt lõi:** Không có một con số duy nhất (như tổng chi phí) nói lên được dự án khó đến đâu. Phải nhìn **nhiều chiều** mới biết dự án cần gì.

#### 7.2. Ba chiều đánh giá

| Chiều | Câu hỏi | Dấu hiệu để chấm điểm |
|---|---|---|
| **Quy mô (Size)** | Dự án **lớn** đến đâu? | Ngân sách, thời gian, số người trong team, số địa điểm thi công, số deliverable, số stakeholder |
| **Độ bất định (Uncertainty)** | Ta **chưa biết** những gì? | Yêu cầu rõ hay mơ hồ, công nghệ quen hay mới, môi trường bên ngoài (luật, thị trường) ổn định hay biến động, có dữ liệu lịch sử không |
| **Độ phức tạp (Complexity)** | Có bao nhiêu thứ **ràng buộc lẫn nhau**? | Số mối phụ thuộc giữa các phần việc, số hệ thống cần tích hợp, số bên liên quan có lợi ích **xung đột**, yếu tố chính trị tổ chức |

* PMBOK 7 nêu các **nguồn gây ra độ phức tạp**: hành vi của **hệ thống** (nhiều phần ràng buộc nhau), hành vi của **con người** (lợi ích, động cơ khác nhau), sự **bất định và mơ hồ**, và **đổi mới công nghệ**.

#### 7.3. Ba chiều KHÁC NHAU, không thay thế được cho nhau

| Ví dụ | Quy mô | Bất định | Phức tạp |
|---|---|---|---|
| Trải nhựa lại 100km đường theo thiết kế có sẵn | **Cao** | Thấp | Thấp |
| Tích hợp 5 hệ thống phần mềm cũ của 5 phòng ban | Thấp | Trung bình | **Cao** |
| App thử nghiệm cho một nhu cầu chưa ai làm | Thấp | **Cao** | Thấp |
| Xây nhà máy điện mới + đường truyền tải qua nhiều tỉnh | **Cao** | **Cao** | **Cao** |

➔ Dự án **lớn** chưa chắc đã **phức tạp**. Dự án **nhỏ** vẫn có thể rất **bất định**. Đó là lý do chỉ nhìn **tổng chi phí** (một phần của quy mô) sẽ cho bức tranh sai.

#### 7.4. Kết quả ma trận dùng để quyết định gì?

| Kết quả đánh giá | Hướng cắt may |
|---|---|
| **Cả 3 chiều đều thấp** | Quản lý **gọn nhẹ**: tài liệu tối thiểu, ít mốc duyệt, PM ít kinh nghiệm hơn vẫn đảm nhận được |
| **Quy mô cao**, bất định thấp | **Predictive** với kiểm soát chặt: baseline chi tiết, phase gate, EVM, quản lý hợp đồng kỹ |
| **Bất định cao** | Đưa vào các yếu tố **thích ứng**: làm theo vòng lặp, làm mẫu thử (prototype), nhận phản hồi sớm. Dành nhiều dự phòng hơn |
| **Phức tạp cao** | Tăng **quản lý tích hợp** và **gắn kết stakeholder**, phân tích phụ thuộc kỹ, cần **PM giàu kinh nghiệm** |
| **Cả 3 chiều đều cao** | Thường cần **Hybrid**, quản trị nhiều tầng (Steering Committee, PMO giám sát), **phân tích rủi ro định lượng** (Monte Carlo), dự phòng lớn hơn, giao tiếp dày hơn |

* Ma trận giúp PM tránh cả hai bẫy: **cắt may quá ít** (dùng quy trình nặng cho dự án nhỏ, đơn giản) và **cắt may quá tay** (quản lý quá nhẹ cho dự án lớn, phức tạp).

#### 7.5. Quan hệ với Ma trận Stacey và Radar Chart

| Công cụ | Tập trung vào | Trả lời câu hỏi |
|---|---|---|
| **Ma trận Stacey** | Độ rõ của **yêu cầu** × độ chắc của **công nghệ** | "Nên làm Predictive hay Agile?" |
| **Radar Chart** | Văn hóa, đội ngũ, sản phẩm, khách hàng | "Tổ chức và dự án này có **hợp với Agile** không?" |
| **Project Matrix** | **Quy mô × Bất định × Phức tạp** | "Dự án này cần **mức độ quản lý** thế nào: bao nhiêu kiểm soát, bao nhiêu tài liệu, PM cỡ nào, phân tích rủi ro sâu đến đâu?" |

➔ Ba công cụ **bổ sung cho nhau**. Project Matrix cho bức tranh **rộng nhất** về độ "nặng" của dự án, còn Stacey và Radar giúp chọn **cách tiếp cận** cụ thể.

#### 7.6. Khi nào dùng?

* **Đầu dự án** (khởi tạo và đầu giai đoạn lập kế hoạch): để chọn cách tiếp cận và mức độ quản lý ban đầu (bước 1 của quy trình Tailoring).
* **Tại mỗi Phase Gate** hoặc khi có thay đổi lớn: chấm điểm lại, vì quy mô, bất định và phức tạp **thay đổi theo thời gian** (đúng tinh thần *Ongoing Tailoring*).

#### 7.7. Bài học từ đề thi

> *Công ty điện lực cần xây thêm hạ tầng phát điện và truyền tải. PM cần đánh giá dự án để xác định cần gì để thực hiện thành công. Sponsor muốn chỉ dùng tổng chi phí để xác định yêu cầu. Khách hàng nhấn mạnh quy mô dự án đòi hỏi xem xét kỹ hơn. PM nên làm gì?*

* **Đáp án đúng:** *Lập một ma trận thể hiện quy mô, độ bất định và độ phức tạp của dự án.* Ma trận đánh giá dự án **nhiều chiều**, có cả chi phí (trong quy mô) để đáp ứng sponsor, và xem xét kỹ hơn như khách hàng yêu cầu.

| Đáp án sai | Vì sao sai |
|---|---|
| Xác định các **biến số phức tạp** và đưa vào **Project Charter** | Chỉ nhìn **một chiều** (phức tạp), bỏ qua quy mô mà khách hàng nhấn mạnh. Ghi vào Charter là ghi chép, không phải đánh giá để ra quyết định |
| Đánh giá **số lượng stakeholder** và mức hiểu biết của họ về mục tiêu tổ chức | Chỉ là **một phần nhỏ** của độ phức tạp, không cho bức tranh toàn diện về dự án |
| Ước tính **công sức cho từng deliverable** và ghi vào **WBS** | Là việc của **lập kế hoạch chi tiết**, đến sau bước đánh giá. Chưa biết dự án cần quản lý thế nào thì chưa nên đi vào chi tiết |

* **Từ khóa nhận diện:** *"evaluate the project to determine what is required"*, *"magnitude"*, *"more closely examined approach"*, sponsor chỉ muốn dùng **một tiêu chí** ➔ chọn đáp án đánh giá **nhiều chiều** (size, uncertainty, complexity).

### 8. Hiểu đúng từ "Tailor" trong đề thi

#### 8.1. "Tailor" nghĩa là gì?

> **Tailor = "may đo"**: điều chỉnh cách làm cho **vừa với thực tế** (con người, tình huống, vấn đề cụ thể), thay vì áp **nguyên khuôn một chuẩn cố định** cho mọi trường hợp.

* Hình ảnh dễ nhớ: thợ may **đo người trước rồi mới cắt vải**. Áo may sẵn theo size chuẩn (S, M, L) thì ai mặc cũng "tạm được", nhưng hiếm khi vừa khít.
* Trong PMP, **tailor không chỉ dành cho phương pháp luận** (Predictive/Agile). Bất kỳ **chiến lược, kế hoạch, cách làm** nào cũng có thể được tailor:
	* **Chiến lược gắn kết stakeholder** (*stakeholder engagement strategies*): mỗi nhóm stakeholder được gắn kết theo cách khác nhau, tùy **chuyên môn, quyền lực, mối quan tâm** của họ.
	* **Cách truyền thông** (*communication*): sponsor cần báo cáo tóm tắt 1 trang, team kỹ thuật cần chi tiết.
	* **Cách lãnh đạo** (*leadership style*): người mới cần chỉ dẫn, người giàu kinh nghiệm cần được trao quyền.
	* **Quy trình** (*processes*): thêm, bớt, gộp bước cho phù hợp dự án.

#### 8.2. "Tailor" khác gì "áp dụng chuẩn" hay "cập nhật phương pháp luận"?

| | **Tailor (may đo)** | **Fixed theo chuẩn / Cập nhật phương pháp luận chung** |
|---|---|---|
| **Xuất phát từ** | **Thực tế**: vấn đề cụ thể, con người cụ thể | **Chuẩn chung**: quy trình, template, phương pháp luận của tổ chức |
| **Phạm vi** | **Nhắm đúng chỗ** đánh giá đã chỉ ra | **Chung chung**, áp cho mọi dự án |
| **Ai làm** | PM, trong phạm vi dự án của mình | Thường là **PMO / lãnh đạo** (cấp tổ chức) |
| **Câu hỏi** | *"Tình huống này cần điều chỉnh gì, cùng ai?"* | *"Chuẩn nói phải làm gì?"* |

* **Lưu ý:** Tailor **không có nghĩa là bỏ chuẩn**. PM vẫn **bắt đầu từ chuẩn** của tổ chức (bước 2 trong quy trình 4 bước), rồi **điều chỉnh** cho vừa với dự án (bước 3).

#### 8.3. Mẹo làm bài

* Khi đề đã chỉ ra **một vấn đề cụ thể** (ví dụ: *"resource management process needs refinement"*), đáp án tốt thường **tailor** cách làm để nhắm đúng vấn đề đó và **đúng người** có chuyên môn.
* Đáp án chứa động từ **"Tailor... to match..."** thường mạnh hơn đáp án **chung chung** kiểu *"update methodologies"*, *"ensure they remain relevant"*, *"follow the standard process"*.
* Câu hỏi tự kiểm tra: *"Đáp án này có **khớp với tình huống cụ thể** trong đề không, hay đem vào đề nào cũng đúng?"* Đáp án đem vào đề nào cũng "đúng" thường là đáp án quá chung chung.

#### 8.4. Bài học từ đề thi

> *PM theo dõi mức độ dự án đóng góp vào mục tiêu chiến lược của tổ chức. KPI cho thấy dự án trễ mốc và có nhiều vấn đề phân bổ nguồn lực hơn dự kiến. Đánh giá chỉ ra quy trình quản lý nguồn lực hiện tại cần được tinh chỉnh. PM nên làm gì?* (Question 29, LMS Domain Business)

* **Đáp án đúng:** *Tailor (điều chỉnh) chiến lược gắn kết stakeholder cho phù hợp với chuyên môn của họ về quản lý nguồn lực.*
	* Người nắm nguồn lực (trưởng phòng chức năng, quản lý nguồn lực, PMO) có **chuyên môn và quyền** về nguồn lực. PM **may đo** cách gắn kết: tập trung vào những người này, mời họ góp ý và cùng tinh chỉnh quy trình.
	* Giải pháp vừa **đúng chuyên môn**, vừa được **người nắm nguồn lực ủng hộ**, và nhắm **đúng chỗ** đánh giá đã chỉ ra.

| Đáp án sai | Vì sao sai |
|---|---|
| **Cập nhật phương pháp luận** khi cần để cải thiện thực hành của tổ chức và giữ chúng phù hợp | **Quá chung chung**: không nói cập nhật cái gì, cùng ai. Ở **cấp tổ chức**, thường là việc của PMO. Không có người nắm nguồn lực tham gia thì sửa giấy tờ khó đổi được thực tế |
| Thúc đẩy hợp tác và niềm tin để tăng tinh thần đồng đội | Tốt nhưng **không nhắm vào** quy trình nguồn lực |
| Truyền thông cởi mở, minh bạch về tiến độ | Chỉ **thông báo**, không **sửa** được quy trình nguồn lực |

* **Từ khóa nhận diện:** *"resource management process needs refinement"* (vấn đề **cụ thể**) + *"Tailor... to match their expertise"* (điều chỉnh **theo thực tế, đúng người**) ➔ chọn đáp án **tailor**, không chọn đáp án cập nhật chuẩn chung.

#### 8.5. Ví dụ ở Nhạc hội

* **Tình huống:** Sau buổi tổng duyệt, PM thấy Ban Hậu cần liên tục **thiếu người** khuân vác thiết bị, trong khi Ban Truyền thông lại **dư người**.
* **Cách "fixed theo chuẩn":** PM viết lại *"Quy trình phân công nhân sự chuẩn của Đoàn trường"* rồi gửi cho tất cả các ban đọc. Văn bản mới, nhưng không ai đổi cách làm.
* **Cách "tailor":** PM ngồi riêng với **Trưởng Ban Hậu cần** (người biết rõ cần bao nhiêu người, lúc nào) và **Trưởng Ban Truyền thông** (người biết ai đang rảnh). PM cùng hai người này điều chỉnh lịch điều động: Truyền thông hỗ trợ Hậu cần trong 2 tiếng dựng sân khấu. Cách gắn kết được **may đo** theo đúng người có chuyên môn và quyền điều phối nhân sự.

### 9. Làm việc với bên không dùng Agile: kết nối, không ép buộc

> **Agile là cách team của mình làm việc, không phải luật áp lên mọi người.** Khi phòng ban hoặc đối tác không dùng Agile, PM **không ép họ đổi theo**. PM thống nhất với họ **cách phối hợp**, rồi **điều chỉnh phía dự án** để hai bên làm việc được với nhau.

* Đây chính là **bước 2 của quy trình Tailoring** (cắt may cho tổ chức, mục 2): dự án Agile phải khớp với môi trường xung quanh.
* Hình ảnh dễ nhớ: hai nước dùng **ổ cắm điện khác nhau**. Bạn mang theo **bộ chuyển đổi**, chứ không bắt cả nước kia đổi ổ cắm.

#### Vì sao không nên ép?

| Lý do | Giải thích |
|---|---|
| **Vượt thẩm quyền** | PM không có quyền quyết định cách làm việc của phòng ban khác hay của công ty đối tác |
| **Không giải quyết việc trước mắt** | Chuyển đổi cả tổ chức có thể mất rất lâu, trong khi dự án cần phối hợp ngay bây giờ |
| **Không phải ai cũng cần Agile** | Cách làm của họ có thể có lý do chính đáng, như duyệt pháp lý để đảm bảo tuân thủ |
| **Có thể vướng hợp đồng** | Cách làm việc và mốc giao của nhà cung cấp thường đã ghi trong [hợp đồng](./pmp_contract.md). Muốn đổi thì phải thương lượng và sửa hợp đồng theo đúng quy trình |

#### PM nên làm gì?

1. **Hiểu cách làm của họ:** họ cần gì, vì sao cần, mất bao lâu.
2. **Thống nhất điểm phối hợp:** khi nào bàn giao, bàn giao gì, họ phản hồi trong bao lâu.
3. **Điều chỉnh phía dự án:** đưa yêu cầu và thời gian chờ của họ vào kế hoạch, Product Backlog hoặc Definition of Done.
4. **Xem lại định kỳ:** nếu vẫn bị nghẽn, đem ra Retrospective để chỉnh tiếp cùng bên liên quan.

| Tình huống | Cách ép (sai) | Cách kết nối (đúng) |
|---|---|---|
| **Phòng pháp chế** duyệt mọi bản phát hành | Bắt họ họp Daily và làm theo Sprint, hoặc bỏ luôn khâu duyệt | Thống nhất trước tiêu chí pháp lý, đưa vào Definition of Done, mời họ dự Sprint Review, hoặc duyệt theo lô |
| **Phòng tài chính** duyệt ngân sách theo quý | Đòi họ duyệt theo từng Sprint | Thêm mốc duyệt theo quý vào kế hoạch Agile |
| **Nhà cung cấp** giao hàng theo mốc cố định trong hợp đồng | Bắt họ chia việc theo Sprint và giao mỗi 2 tuần | Đưa các mốc giao vào roadmap, sắp xếp Sprint xoay quanh các mốc đó, và dành thời gian đệm |

#### "Không ép" không có nghĩa là "đành chịu"

* **Không phải giữ nguyên mọi thứ:** nếu chỉ làm theo quy trình cũ mà không xem lại thì vấn đề vẫn còn. PM vẫn phải **chủ động tìm cách phối hợp** tốt hơn.
* **Không được bỏ qua kiểm soát cần thiết:** muốn nhanh hơn thì tìm cách làm khâu duyệt gọn hơn, không phải bỏ khâu duyệt.
* **Vẫn được chia sẻ và đề xuất:** PM có thể giới thiệu lợi ích của Agile, hoặc đưa dữ liệu cho lãnh đạo khi thấy cần thay đổi lớn hơn. Nhưng chuyển đổi cả tổ chức là **quyết định của lãnh đạo**, không phải cách xử lý vấn đề của một dự án.

#### Bài học từ đề thi

> *Tổ chức đang chuyển sang Agile. Khi lập kế hoạch, Product Owner đề xuất mọi bản phát hành cho khách hàng phải được phòng pháp chế duyệt trước khi giao. Các phòng ban khác không dùng Agile. Dự án nên làm gì?* (Question 11, LMS Domain Business)

* **Đáp án đúng:** *Phối hợp với phòng pháp chế và các phòng liên quan để xem xét lại các quy trình hỗ trợ việc giao hàng của dự án.* Đáp án này giữ được kiểm soát pháp lý, tìm cách để nó không làm nghẽn nhịp phát hành, và nằm trong phạm vi của dự án.

| Đáp án sai | Vì sao sai |
|---|---|
| Đề xuất lãnh đạo **áp dụng Agile cho mọi phòng ban** | **Thay đổi cả tổ chức** để hợp với một dự án: vượt phạm vi và thẩm quyền, lại không giải quyết được việc phát hành trước mắt |
| **Tiếp tục làm theo quy trình chuẩn** của tổ chức | Đúng về tuân thủ nhưng **thụ động**: không tìm cách để Agile và quy trình duyệt phối hợp được với nhau |
| **Báo khách hàng** về quy trình và để họ tự trao đổi với lãnh đạo | Đẩy vấn đề nội bộ sang khách hàng, trong khi việc phối hợp giữa các phòng ban là trách nhiệm của phía dự án |

* **Từ khóa nhận diện:** *"other departments do not use agile"* ➔ chọn đáp án **collaborate / review processes**. Đáp án kiểu *"introduce agile across all departments"* nghe có tầm nhìn, nhưng thường là bẫy.

#### Ví dụ ở Nhạc hội

* **Tình huống:** BTC chia việc theo vòng 1 tuần và đặt thiết bị liên tục. Trong khi đó, **Phòng Tài chính của trường** chỉ xử lý hồ sơ thanh toán vào **thứ Sáu**, và **công ty âm thanh** chỉ nhận thay đổi trước đêm diễn **5 ngày** theo hợp đồng.
* **Cách ép (sai):** Trưởng ban yêu cầu Phòng Tài chính duyệt qua nhóm chat mỗi ngày, và đòi công ty âm thanh đổi cấu hình bất cứ lúc nào vì *"BTC đang làm Agile"*.
* **Cách kết nối (đúng):**
	1. Gom hồ sơ thanh toán trong tuần, nộp trước **thứ Sáu**.
	2. Đặt hạn chốt cấu hình âm thanh của BTC **trước 7 ngày**, để còn 2 ngày dự phòng trước hạn của công ty âm thanh.
	3. Đưa hai mốc này vào lịch làm việc hằng tuần của BTC.

## **Ví dụ thực tế: 3 dự án, 3 cách may**

| Dự án | Đánh giá nhanh | Cắt may |
|---|---|---|
| **A. Phần mềm điều khiển máy thở** | Life-critical, yêu cầu rõ, bị quản lý nghiêm | **Predictive + QA/QC nghiêm ngặt**; có thể dùng vòng lặp ngắn bên trong nhưng tài liệu và kiểm chứng đầy đủ |
| **B. App đặt món căng-tin (đội 5 sinh viên)** | Yêu cầu chưa rõ, rủi ro thấp, đội nhỏ | **Agile gọn**: Sprint 1 tuần, backlog đơn giản, Retrospective hằng tuần |
| **C. Hệ thống thanh toán học phí cho trường** | Tiền thật, yêu cầu pháp lý, nhưng giao diện cần thử nghiệm | **Hybrid**: lập kế hoạch và tuân thủ kiểu Predictive; phát triển giao diện kiểu Agile; DoD gồm kiểm tra bảo mật |

### Ví dụ chấm điểm bằng Project Matrix (thang 1–5)

| Tiêu chí | **Đại nhạc hội Chào tân sinh viên** | **Hạ tầng phát điện & truyền tải** |
|---|---|---|
| **Quy mô** | **2**: ngân sách 20 triệu, 30 người, 1 tháng, 1 địa điểm | **5**: ngân sách hàng nghìn tỷ, hàng trăm người, nhiều năm, đi qua nhiều địa phương |
| **Bất định** | **3**: thời tiết, lịch ca sĩ, số người đến | **4**: giấy phép môi trường, giải phóng mặt bằng, giá vật tư, nhu cầu điện tương lai |
| **Phức tạp** | **2**: vài ban phối hợp, ít hệ thống kỹ thuật | **5**: tích hợp với lưới điện hiện có, nhiều cơ quan quản lý, người dân, nhà thầu phụ |
| **Kết luận cắt may** | Quản lý **gọn nhẹ**: một bảng Kanban, họp ngắn hằng ngày, checklist an toàn | **Hybrid** với quản trị chặt: phase gate, Steering Committee, phân tích rủi ro định lượng, quản lý hợp đồng và stakeholder chuyên sâu, PM giàu kinh nghiệm |

➔ Nếu chỉ nhìn **chi phí**, ta biết dự án điện "đắt hơn". Nhưng chính độ **bất định** (giấy phép, mặt bằng) và độ **phức tạp** (tích hợp lưới điện, nhiều bên liên quan) mới cho biết dự án cần **những năng lực quản lý gì**.

## **Câu hỏi để bạn tự ôn**

1. Suitability Filter được dùng *khi nào* và để làm gì?
2. Một dự án có yêu cầu rất mơ hồ và công nghệ mới. Theo ma trận Stacey, bạn nghiêng về cách tiếp cận nào?
3. Phân biệt over-tailoring và under-tailoring. Cho mỗi loại một ví dụ.
4. Vì sao dự án life-critical không nên "Agile siêu gọn nhẹ"?
5. Vì sao tailoring không được làm một lần rồi thôi? Công cụ nào giúp điều chỉnh liên tục?
6. Cho một ví dụ dự án **quy mô lớn nhưng đơn giản**, và một dự án **nhỏ nhưng rất bất định**. Hai dự án này nên được quản lý khác nhau thế nào?
7. Vì sao chỉ dùng **tổng chi phí** để đánh giá dự án có thể dẫn đến chọn sai cách quản lý?
8. "Tailor" khác gì "áp dụng chuẩn" hay "cập nhật phương pháp luận"? Ngoài phương pháp luận, PM còn có thể tailor những gì?
9. Team dùng Agile nhưng phòng pháp chế và nhà cung cấp thì không. Vì sao PM không nên ép họ theo Agile, và nên làm gì thay thế?

## **Additional**

### **Điều kiện phụ thuộc**

> [Predictive vs. Adaptive Delivery](./pmp_predictive-adaptive.md) (hiểu các approach trước khi chọn và may), Agile Manifesto & Principles

Xem thêm: [Hybrid Framework](./pmp_hybrid_framework.md), [Sprint Retrospective & Kaizen](./pmp_retrospective.md) (nơi cải tiến quy trình liên tục), [Compliance & Compliance Audit](./pmp_compliance.md) (yêu cầu tuân thủ ảnh hưởng đến cắt may).
