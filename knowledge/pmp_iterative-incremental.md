# **Iterative & Incremental Delivery (Lặp lại & Tăng dần)**

## **Main Knowledge**

### 1. Phân biệt rạch ròi

|  | **Iterative (Lặp lại)** | **Incremental (Tăng dần)** |
|---|---|---|
| Ý chính | Lặp lại các hoạt động (thiết kế → code → kiểm thử) để **làm rõ và cải thiện** | Chia sản phẩm thành các **phần chức năng hoàn chỉnh** và đắp dần qua từng chu kỳ |
| Mục đích | **Làm đúng dần** (độ chính xác tăng) | **Làm nhiều dần** (phạm vi tăng) |
| Dựa trên | Phản hồi của khách hàng/người dùng | Kế hoạch chia nhỏ sản phẩm |
| Hình dung | Bản phác thảo → bản rõ nét hơn → bản hoàn chỉnh (cùng một thứ, tốt dần) | Mảnh 1 → thêm mảnh 2 → thêm mảnh 3 (to dần) |
| Ví dụ app đặt món | Màn hình "Thanh toán" thiết kế lại 3 lần theo ý kiến người dùng thử | Sprint 1: xem menu. Sprint 2: thêm đặt món. Sprint 3: thêm thanh toán |

> **Mẹo nhớ:** *Iterative = lặp để học, Incremental = tăng để giao.*

### 2. Agile tích hợp cả hai

* Mỗi chu kỳ (Sprint) vừa **thêm chức năng mới** (incremental) vừa **tinh chỉnh những gì đã có** dựa trên phản hồi (iterative).
* Kết quả: dự án liên tục tạo ra các **"stepping stones" (bước đệm)** tiến về mục tiêu cuối.
* Lợi ích:
  * **Dự báo tốt hơn:** làm xong 1 chu kỳ là có số liệu thật về tốc độ của đội.
  * **Kiểm soát rủi ro:** lỗi và hiểu lầm lộ ra sớm, khi còn rẻ để sửa.

### 3. Mỗi Sprint là một "dự án ngắn"

* Mỗi Sprint có **độ dài cố định** (timeboxed), **tối đa một tháng** (thường 1–4 tuần).
* Lý do giới hạn thời gian: nếu hướng đi sai, ta chỉ mất tối đa vài tuần chứ không mất cả năm. Tức là **giảm rủi ro tài chính và công sức** ở mức an toàn.
* Có mục tiêu rõ ràng, có đầu và cuối, có kết quả. Đúng tinh thần của một "dự án thu nhỏ".

### 4. Học thuyết Skateboard-to-Car (Từ ván trượt đến ô tô)

Giả sử khách hàng cần một phương tiện để **đi từ A đến B**.

**Cách sai (chỉ "tăng dần" mà không cho dùng được):**
Giao bánh xe → giao khung xe → giao động cơ → ... → 6 tháng sau mới giao xe hoàn chỉnh. Suốt thời gian đó khách hàng **không đi được đâu cả**.

**Cách đúng (cả tăng dần và dùng được):**

```
Ván trượt  →  Xe scooter  →  Xe đạp  →  Xe máy  →  Ô tô
 (tuần 2)      (tuần 4)      (tuần 6)    (tuần 8)    (tuần 10)
```

Sau mỗi bước, khách hàng **đã có thể đi từ A đến B** (chậm hơn, kém tiện hơn, nhưng đi được). Họ phản hồi: "Ván trượt hơi khó giữ thăng bằng, em cần tay vịn." → Ta thêm tay vịn thành xe scooter.

> **Bài học:** Mỗi lần giao phải là một **sản phẩm tối giản nhưng dùng được**, chứ không phải một **bộ phận rời rạc**.

### 5. Usable Increment (Phần tăng thêm dùng được)

* Mọi công việc tích lũy qua mỗi chu kỳ phải ở trạng thái **chạy được và sử dụng được**, đã qua kiểm thử và đạt **Definition of Done (DoD)**.
* Như vậy tổ chức có thể **phát hành ngay** và bắt đầu thu lợi ích thật mà không cần đợi cuối dự án.

### 6. So sánh với cách làm một lần (Predictive/Waterfall)

| Tiêu chí | Làm một lần (Waterfall) | Lặp lại & Tăng dần (Agile) |
|---|---|---|
| Khách hàng thấy sản phẩm khi nào | Cuối dự án | Sau mỗi chu kỳ |
| Phát hiện hiểu lầm | Muộn (khi giao hàng) | Sớm (sau 1–4 tuần) |
| Chi phí sửa lỗi | Cao | Thấp |
| Thu giá trị | Một lần ở cuối | Dần dần từ sớm |
| Phù hợp khi | Yêu cầu **rõ ràng, ổn định** từ đầu | Yêu cầu **chưa rõ**, cần phản hồi để học dần |

### 7. Chọn cách tiếp cận khi thông tin về khách hàng còn ít

- **Dấu hiệu nên chọn iterative/adaptive:** đề nói **"limited information"**, **"uncertain requirements"**, thị trường mới, chưa biết khách hàng thích gì, và cần dựa vào **phản hồi**.
- **Vì sao:** iterative là "lặp để học" (mục 1). Làm một phần nhỏ, đưa cho người dùng, nhận phản hồi rồi chỉnh. Hiểu lầm lộ ra sau 1–4 tuần, khi còn rẻ để sửa (mục 2, 6).
- **Backlog là nơi đón phản hồi:** phản hồi mới được đưa vào backlog và sắp xếp lại thứ tự ưu tiên, nên được **xử lý thật** chứ không chỉ ghi nhận. *(Việc tinh chỉnh backlog thường xuyên gọi là backlog refinement, kiến thức Agile chung.)*
- **So sánh ba cách:**

| Cách tiếp cận | Phù hợp khi | Không phù hợp khi |
|---|---|---|
| **Predictive** | Phạm vi rõ, ít thay đổi | Chưa biết khách hàng muốn gì |
| **Hybrid** | **Một phần đã rõ** (có thể chốt baseline), một phần chưa rõ | Gần như **mọi thứ** về khách hàng đều chưa rõ |
| **Iterative/Adaptive** | Yêu cầu chưa rõ, cần học qua phản hồi | Yêu cầu cố định do luật hoặc hợp đồng, không được đổi |

- **Bẫy hay gặp:**
	- *Hybrid có baseline phạm vi rõ ràng:* nghe như "lấy cái tốt của cả hai", nhưng chưa biết khách hàng muốn gì thì **không thể chốt phạm vi**. Baseline cố định còn buộc mỗi phản hồi làm đổi phạm vi phải qua thủ tục thay đổi, khiến phản hồi bị "kẹt". *(Kiến thức PMP chung)*
	- *Dùng change request để thu phản hồi:* nặng thủ tục, chậm, không phải cách để học về khách hàng.
	- *Kiểm soát đầu tư / ROI:* lo về tiền, không giải quyết việc thiếu thông tin.

### 8. MVP và phát hành sớm khi có áp lực thị trường

- **MVP (Minimum Viable Product – Sản phẩm khả dụng tối thiểu)** là phiên bản **nhỏ nhất nhưng dùng được** để đưa ra thị trường và học từ người dùng thật. Chính là "ván trượt" hoặc "xe đạp" trong Skateboard-to-Car (mục 4). *(Thuật ngữ MVP là kiến thức Agile chung)*
- Nhờ **Usable Increment** (mục 5), sau mỗi chu kỳ đã có sản phẩm chạy được, nên **không cần đợi hết các chu kỳ đã lên kế hoạch** mới phát hành.
- **Khi đối thủ sắp ra mắt trước** (hoặc có cơ hội thị trường cần nắm sớm):
	1. Cùng **stakeholder** định nghĩa lại **phạm vi MVP**: giữ tính năng cốt lõi, hoãn tính năng phụ.
	2. **Điều chỉnh kế hoạch phát hành (release plan)** để ra mắt sớm hơn.
	3. Tiếp tục nâng cấp ở các bản phát hành sau.
- **Bẫy hay gặp:**
	- *Chỉ sắp lại backlog và hoãn tính năng phụ:* đúng nhưng **chưa đủ**. Nếu ngày phát hành giữ nguyên thì vẫn ra sau đối thủ. Vấn đề là **thời điểm**.
	- *Thêm người để làm nhanh hơn:* thêm người giữa chừng tốn thời gian làm quen, dễ ảnh hưởng chất lượng, và không tận dụng điểm mạnh là giao sớm một phần dùng được. *(Kiến thức PMP chung)*
	- *Chỉ bàn trong team:* đổi phạm vi và ngày ra mắt là quyết định cần stakeholder.

## **Additional**

### **Điều kiện phụ thuộc**

- [Predictive vs. Adaptive Delivery](./pmp_predictive-adaptive.md)
- [Sprint Retrospective & Kaizen](./pmp_retrospective.md)
- [Agile Metrics](./pmp_agile-metrics.md).

### **Ví dụ thực tế: ứng dụng đặt món căng-tin**

| Sprint | Việc làm | Kết quả "dùng được" |
|---|---|---|
| 1 | Hiển thị menu và giá | Sinh viên *xem* được menu (ván trượt) |
| 2 | Thêm giỏ hàng và đặt món (tiền mặt khi nhận) | Đặt trước được (scooter) |
| 3 | Thêm thanh toán online | Thanh toán không cần xếp hàng (xe đạp) |
| 4 | Thêm thông báo "món đã sẵn sàng" | Trải nghiệm trọn vẹn (ô tô) |

Sau Sprint 1, sinh viên nói: "Menu khó tìm món chay". Đội **chỉnh lại** giao diện lọc món ở Sprint 2 → đó là **iterative**. Mỗi sprint thêm chức năng mới → đó là **incremental**.

### **Ví dụ chọn cách tiếp cận: Chatbot AI quản lý công trình trên app chat**

> Tiếp nối ví dụ trong [Business Value](./pmp_business_value.md). *Các con số là giả định để minh họa.*

#### Bối cảnh

- Anh Danh đã có Business Case cho dự án chatbot AI gắn vào app chat phổ biến, ngân sách **150 triệu**.
- Nhưng có một vấn đề lớn: **rất ít thông tin về cách người dùng muốn làm việc với bot**, và **chưa định nghĩa được thế nào là "phù hợp"**:
	- Chỉ huy công trường sẽ nhắn kiểu gì? Viết tắt ra sao ("xm" là xi măng, "cp" là cốt pha...)?
	- Anh Danh muốn báo cáo trình bày thế nào? Gửi lúc nào?
	- Công nhân lớn tuổi có chịu trả lời bot không?
	- Tin nào cần bot nhắc, tin nào chỉ cần lưu lại?
- Đây đúng là tình huống **"limited information about user preferences"** ở mục 7.

#### So sánh ba cách tiếp cận

| Cách | Anh Danh sẽ làm gì | Rủi ro |
|---|---|---|
| **Predictive** | Mất khoảng 1 tháng viết đặc tả đầy đủ cho bot dựa trên **phỏng đoán**, rồi làm 3 tháng, cuối cùng mới đưa cho mọi người dùng | Đến tháng thứ 4 mới biết đoán sai: công nhân không trả lời bot, báo cáo không đúng ý. Có output nhưng **outcome bằng 0**, phần lớn 150 triệu trở thành **chi phí chìm** |
| **Hybrid có baseline phạm vi** | Chốt trước danh sách tính năng và lịch, team làm linh hoạt bên trong | Danh sách tính năng chốt khi **chưa hiểu người dùng**. Mỗi lần phản hồi đòi đổi tính năng lại phải xin duyệt thay đổi, nên chậm |
| **Iterative & Incremental** ✅ | Làm phiên bản nhỏ, đưa cho **1 công trình** dùng thử sau 2 tuần, lấy phản hồi, chỉnh và mở rộng dần | Nếu hướng đi sai, chỉ mất 1–2 sprint (khoảng 20–30 triệu) chứ không mất cả 150 triệu (mục 3) |

→ Anh Danh chọn **iterative & incremental**, vì phần chưa rõ nhất (cách người dùng tương tác với bot) lại là phần **quyết định dự án có giá trị hay không**.

- Lưu ý: những thứ như **ngân sách tối đa 150 triệu** và **yêu cầu bảo mật dữ liệu** vẫn là ràng buộc cố định. Có ràng buộc không có nghĩa là phải chốt baseline phạm vi. Phạm vi (bot làm gì, làm thế nào) vẫn được học và điều chỉnh qua từng sprint.

#### Kế hoạch theo Skateboard-to-Car (mục 4)

| Sprint (2 tuần) | Việc làm | Kết quả "dùng được" | Phản hồi nhận được |
|---|---|---|---|
| 1 | Bot đọc tin nhắn trong nhóm chat của **1 công trình**, gửi tóm tắt cuối ngày cho anh Danh | Anh Danh **đọc tóm tắt** thay vì lướt hàng trăm tin (ván trượt) | "Tóm tắt dài quá, tôi muốn tách riêng tiến độ, vật tư, sự cố." Bot hiểu sai "xm", "cp" |
| 2 | Phân loại thành 3 mục; thêm từ điển viết tắt của công trường | Báo cáo **gọn, đúng ý** (scooter) | "Tốt rồi, nhưng thiếu vật tư thì tôi muốn biết ngay, không đợi cuối ngày" |
| 3 | Cảnh báo tức thì khi có tin thiếu vật tư; đặt vật tư cần người xác nhận | Không còn sót tin quan trọng (xe đạp) | Chỉ huy công trường: "Bot hỏi lại nhiều quá, phiền" → giảm câu hỏi xác nhận |
| 4 | Mở rộng ra **cả 3 công trình**, báo cáo tổng hợp | Anh Danh nắm 3 công trình trong 15 phút (xe máy) | Chủ đầu tư muốn nhận báo cáo tuần |
| 5 | Báo cáo tuần cho chủ đầu tư; hỏi đáp "Công trình B hôm nay thế nào?" | Trải nghiệm trọn vẹn (ô tô) | |

- **Iterative:** sprint 2 sửa cách tóm tắt và hiểu viết tắt, sprint 3 giảm câu hỏi xác nhận. Đây là **chỉnh lại thứ đã có** dựa trên phản hồi.
- **Incremental:** mỗi sprint **thêm chức năng mới** (phân loại → cảnh báo → nhiều công trình → báo cáo tuần).
- **MVP (mục 8):** sau sprint 2, bot đã đủ dùng cho 1 công trình. Anh Danh có thể **bắt đầu dùng thật và thu lợi ích** (bớt giờ tổng hợp) từ tuần thứ 4, thay vì đợi đến cuối dự án.
- **Backlog đón phản hồi (mục 7):** mọi phản hồi ("tóm tắt dài quá", "muốn biết ngay khi thiếu vật tư"...) được đưa vào backlog. Anh Danh, người hiểu rõ nhu cầu nhất, cùng team sắp xếp lại thứ tự ưu tiên trước mỗi sprint.

### **Câu hỏi để bạn tự ôn**

1. Dùng ví dụ của riêng bạn để phân biệt "iterative" và "incremental".
2. Vì sao giao "chiếc bánh xe" sau 2 tuần không phải là một Increment tốt?
3. Vì sao Sprint bị giới hạn dưới một tháng?
4. Khách hàng muốn thay đổi giao diện sau Sprint 2. Trong Waterfall chuyện này khó thế nào, còn trong Agile thì sao?
5. "Usable Increment" cần thỏa điều kiện gì?
