# **Quantitative Risk Analysis (Phân tích rủi ro định lượng)**

## **Main Knowledge**

### 1. Khi nào làm? Chỉ với rủi ro "đáng làm"

* Phân tích định lượng **tốn công, tốn tiền** (cần dữ liệu, phần mềm, người giỏi thống kê).
* Vì vậy chỉ áp dụng cho **rủi ro có điểm ưu tiên cao nhất** sau bước định tính, và cho những dự án lớn, phức tạp.
* Quy trình: **Nhận diện → Định tính (lọc nhanh) → Định lượng (phân tích sâu các rủi ro quan trọng nhất)**.

### 2. Khác biệt cốt lõi: định tính vs. định lượng

| | **Định tính (Qualitative)** | **Định lượng (Quantitative)** |
|---|---|---|
| Dựa trên | Ý kiến chuyên gia, ma trận P×I | **Mô hình toán học và thống kê** |
| Kết quả | Mức Cao/Trung bình/Thấp, thứ tự ưu tiên | Con số: tiền, ngày, xác suất |
| Chi phí | Thấp, nhanh | Cao, tốn thời gian |
| Dùng để | Lọc, xếp hạng | Quyết định có số liệu, tính quỹ dự phòng |

*Ghi chú:* trong tài liệu hay gặp từ **"stochastic"**: nghĩa là *có yếu tố ngẫu nhiên / xác suất*. "Mô hình stochastic" là mô hình tính toán tính đến việc kết quả không cố định.

### 3. Bốn công cụ chính

#### 3.1. EMV: Expected Monetary Value (Giá trị tiền tệ kỳ vọng)

$$EMV = P \times I$$

*(P = xác suất xảy ra, I = tác động tính bằng tiền)*

* Là công cụ **nền tảng nhất**: đổi bất định thành số tiền.
* Rủi ro tiêu cực (mối đe dọa): I mang dấu **âm**. Cơ hội: I mang dấu **dương**.
* **Tổng EMV** của các rủi ro mà dự án chủ động chấp nhận chính là **cơ sở toán học để lập [Contingency Reserve](./pmp_contingency-reserve.md)**.

**Ví dụ:** Có 30% khả năng server sập, thiệt hại 20 triệu → EMV = 0,30 × (−20) = **−6 triệu**.
Có 10% cơ hội được trường tài trợ miễn phí hosting, tiết kiệm 15 triệu → EMV = 0,10 × (+15) = **+1,5 triệu**.

#### 3.2. Decision Tree Analysis (Cây quyết định)

* Vẽ các **nhánh lựa chọn**, mỗi nhánh có **xác suất** và **chi phí/lợi nhuận**, rồi tính EMV từng nhánh để **so sánh các phương án loại trừ nhau**.
* Cách đọc: ô vuông ▢ = quyết định của ta; hình tròn ○ = sự kiện ngẫu nhiên (ta không điều khiển được).

**Ví dụ:** Nhóm cần một công cụ gửi thông báo. Chọn phương án nào?

```
                          ┌── 75%: Không sao   → chi phí 30 triệu
▢ Tự xây ──────── ○ ─────┤
 (30 triệu)               └── 25%: Phải làm lại → chi phí 30 + 20 = 50 triệu
 
▢ Mua dịch vụ có sẵn ─────────────────────────→ chi phí chắc chắn 40 triệu
```

* EMV chi phí "Tự xây" = 0,75 × 30 + 0,25 × 50 = 22,5 + 12,5 = **35 triệu**
* "Mua dịch vụ" = **40 triệu**
* → Theo kỳ vọng, **tự xây rẻ hơn 5 triệu**. Nhưng nó có nguy cơ tốn tới 50 triệu. PM quyết định có chấp nhận mức rủi ro đó không (xem *Risk Appetite*).

#### 3.3. Monte Carlo Simulation (Mô phỏng Monte Carlo)

* Là kỹ thuật dùng **máy tính chạy hàng chục nghìn "dự án giả"**. Mỗi lần chạy, máy **bốc ngẫu nhiên** giá trị cho từng việc trong khoảng ta cho trước.
* Dữ liệu đầu vào thường là **ước tính 3 điểm**:

| Điểm | Ý nghĩa | Ví dụ (thời gian làm việc X) |
|---|---|---|
| **Optimistic (O)** | Tối ưu: mọi thứ suôn sẻ | 8 ngày |
| **Most likely (M)** | Khả thi nhất | 10 ngày |
| **Pessimistic (P)** | Bi quan: gặp nhiều trục trặc | 16 ngày |

* Mỗi việc mô tả bằng một *phân phối xác suất* (ví dụ **phân phối tam giác** dựa trên 3 điểm này).
* **Kết quả:** biểu đồ **S-curve tích lũy**, cho biết **độ tin cậy** (confidence level):
  * "Xác suất xong **trước 15/10** là **85%**."
  * "Muốn chắc **95%** thì cần ngân sách **1,2 tỷ**."
* Hình dung: Xúc xắc. Tung một lần thì không đoán được. Tung 10.000 lần thì thấy được *quy luật*.

> **Lý do mạnh:** Nó cho thấy dự án **không có một ngày hoàn thành duy nhất**, mà là một dải khả năng với xác suất khác nhau.

#### 3.4. Sensitivity Analysis & Tornado Diagram (Phân tích độ nhạy)

* Kỹ thuật **thay đổi từng biến số một**, giữ nguyên các biến khác, để xem **biến nào làm kết quả dự án dao động nhiều nhất**.
* Kết quả vẽ thành **biểu đồ Tornado** (hình lốc xoáy/phễu): các **thanh ngang dài nhất nằm trên cùng** là các yếu tố **nhạy cảm nhất**.

```
Giá thuê server        ████████████████████  (±40 triệu)
Đổi yêu cầu giữa chừng █████████████████     (±34 triệu)
Lương freelancer       ████████████          (±24 triệu)
Giá in ấn              ████                  (±8 triệu)
```

→ PM biết cần tập trung quản lý **hai thanh trên cùng**, đừng mất thời gian lo giá in ấn.

### 4. Cách nhớ 4 công cụ

| Công cụ | Trả lời câu hỏi |
|---|---|
| **EMV** | "Rủi ro này tính ra bằng bao nhiêu tiền?" |
| **Decision Tree** | "Trong hai phương án, phương án nào lợi hơn xét về kỳ vọng?" |
| **Monte Carlo** | "Xác suất ta hoàn thành đúng hạn/ngân sách là bao nhiêu?" |
| **Tornado** | "Yếu tố nào làm dự án dao động nhiều nhất?" |

### 5. Kết quả được dùng vào đâu?

* Tính **Contingency Reserve** (quỹ dự phòng cho rủi ro đã biết).
* Chọn **phương án tối ưu** (qua Decision Tree).
* Đặt **mục tiêu thực tế** cho tiến độ/ngân sách với mức tin cậy xác định.
* Quyết định **ưu tiên nguồn lực** cho các biến số nhạy nhất.

### 6. Lessons Learned: nguồn dữ liệu đầu vào quý nhất

#### 6.1. Vì sao định lượng cần Lessons Learned?

* Mọi công cụ định lượng đều cần **con số đầu vào**: xác suất, tác động, ước tính 3 điểm. Nếu những con số này do PM **đoán**, kết quả chỉ là "đoán có công thức" (*garbage in, garbage out*).
* **Lessons Learned** và **dữ liệu lịch sử** từ các dự án **tương tự** cho PM những con số **đã xảy ra thật**: task nào bị ước tính thiếu bao nhiêu, sự cố nào đã xảy ra, tốn bao nhiêu tiền, ứng phó nào hiệu quả.
* Trong PMBOK, đây là một phần của **Organizational Process Assets (OPA)**: kho bài học (*lessons learned repository*) và thông tin lịch sử của tổ chức. Chúng là đầu vào của các quy trình nhận diện rủi ro, phân tích rủi ro và ước tính chi phí, thời gian.
* **Nguyên tắc:** Dự án mới **giống** một dự án cũ ➔ việc **đầu tiên** khi lập kế hoạch rủi ro là xem lại Lessons Learned của dự án cũ. Không ai muốn trả học phí hai lần cho cùng một bài học.

#### 6.2. Lấy gì từ Lessons Learned để dùng cho định lượng?

| Thông tin trong Lessons Learned | Dùng cho công cụ nào | Cách dùng |
|---|---|---|
| Danh sách **sự cố đã xảy ra** | Nhận diện rủi ro, **EMV** | Đưa vào Risk Register. Sự cố xảy ra ở nhiều dự án tương tự ➔ **xác suất (P)** cao |
| **Chi phí thực tế** mỗi sự cố gây ra | **EMV** | Làm cơ sở cho **tác động (I)** |
| **Ước tính so với thực tế** của từng task | **Ước tính 3 điểm, Monte Carlo** | Task từng bị vượt 40% ➔ điểm **bi quan (P)** phải phản ánh mức vượt đó. Thấy được team hay ước tính lạc quan quá mức |
| Yếu tố nào làm chi phí/tiến độ **dao động nhiều nhất** | **Tornado** | Ưu tiên đưa các yếu tố đó vào phân tích độ nhạy |
| Dự phòng **đã dùng** so với dự phòng **đã lập** | **Contingency Reserve** | Lần trước lập 5% nhưng dùng hết 12% ➔ lần này cần tính lại cho sát |
| Cách ứng phó nào **hiệu quả / không hiệu quả** | Lập kế hoạch ứng phó | Giữ lại cách hiệu quả, bỏ cách đã thất bại |

#### 6.3. Quy trình áp dụng Lessons Learned vào định lượng rủi ro

```
[1. Tìm dự án tương tự] ➔ [2. Rút ra CON SỐ] ➔ [3. Điều chỉnh theo khác biệt] ➔ [4. Đưa vào EMV / Monte Carlo] ➔ [5. Ghi rõ giả định] ➔ [6. Cập nhật Lessons Learned khi dự án này kết thúc]
```

1. **Tìm dự án tương tự** về phạm vi, độ phức tạp, công nghệ, quy mô.
2. **Rút ra con số, không chỉ câu chuyện.** *"Dự án trước ước tính kém"* không dùng được. *"8/10 task phần backend bị vượt trung bình 30%"* thì dùng được.
3. **Điều chỉnh theo khác biệt:** quy mô lớn hơn, giá cả đã tăng, team có kinh nghiệm hơn... Không sao chép máy móc.
4. **Đưa vào công cụ định lượng:** dùng làm P và I cho EMV, làm ước tính 3 điểm cho Monte Carlo.
5. **Ghi rõ giả định** vào Assumption Log: *"Giả định tỷ lệ vượt chi tương tự dự án X, đã điều chỉnh +5% do lạm phát"*.
6. **Khép vòng:** Khi dự án này kết thúc, cập nhật Lessons Learned (ước tính có sát không? dự phòng có đủ không?) để dự án sau dùng (xem *Postmortem* trong [Retrospective](./pmp_retrospective.md)).

#### 6.4. Ví dụ: từ Lessons Learned đến Contingency Reserve

> Nhóm chuẩn bị làm app đặt món **phiên bản 2**, giống dự án app đặt món phiên bản 1 năm ngoái. Lessons Learned của phiên bản 1 ghi:

| Sự cố ở dự án trước | Đã xảy ra? | Chi phí thực tế |
|---|---|---|
| Cổng thanh toán đổi API, phải sửa lại | Có | 12 triệu |
| Freelancer bỏ ngang, phải thuê người mới | Có | 8 triệu |
| Server quá tải ngày ra mắt | Không (nhưng suýt xảy ra) | 0 |

> Ngoài ra, phần backend được ước tính 10 ngày nhưng thực tế mất 14 ngày (vượt 40%).

**PM áp dụng cho phiên bản 2:**

* **Ước tính 3 điểm cho backend:** O = 9 ngày, M = 12 ngày, **P = 17 ngày** (điểm bi quan dựa trên mức vượt 40% lần trước, thay vì đoán).
* **EMV cho các rủi ro:**

| Rủi ro | P (từ dữ liệu cũ + điều chỉnh) | I | EMV |
|---|---|---|---|
| Cổng thanh toán đổi API | 40% (đối tác vẫn hay cập nhật) | −12 triệu | −4,8 triệu |
| Freelancer bỏ ngang | 30% (lần này ký hợp đồng chặt hơn) | −8 triệu | −2,4 triệu |
| Server quá tải ngày ra mắt | 20% (lần trước suýt xảy ra) | −15 triệu | −3 triệu |
| **Tổng** | | | **−10,2 triệu** ➔ **Contingency Reserve ≈ 10,2 triệu** |

➔ Con số dự phòng có **căn cứ rõ ràng**, giải thích được với Sponsor, thay vì *"cứ thêm 10% cho chắc"*.

#### 6.5. Lưu ý khi dùng Lessons Learned

* **Lessons Learned phải có số liệu mới dùng được cho định lượng.** Bài học chỉ ghi chung chung (*"cần cẩn thận hơn"*) thì không giúp tính được EMV. Đây là lý do khi ghi Lessons Learned, nên ghi cả **con số** (ước tính, thực tế, chi phí sự cố).
* **Dữ liệu ít thì độ tin cậy thấp.** Một dự án cũ chỉ là một mẫu. Có nhiều dự án tương tự thì xác suất tính ra đáng tin hơn.
* **Không chỉ học từ thất bại.** Rủi ro "suýt xảy ra" (*near miss*) và những cách ứng phó thành công cũng là dữ liệu quý.

#### 6.6. Bài học từ đề thi

> *Dự án mới giống dự án trước. Dự án trước bị ước tính thiếu chi phí và gặp nhiều sự cố bất ngờ làm vỡ ngân sách. Lãnh đạo yêu cầu: định lượng mức độ rủi ro, áp dụng bài học đã có, đảm bảo đủ dự phòng. PM làm gì đầu tiên?*

* **Đáp án đúng:** *Phân tích Lessons Learned của dự án trước để định lượng tác động và xác định cách ứng phó.* Đáp án này đáp ứng đủ 3 yêu cầu và là **bước nền tảng** cho các bước sau.

| Đáp án sai | Vì sao sai |
|---|---|
| Xếp các hoạt động rủi ro cao, chi phí cao **lên làm trước** | Là một **cách ứng phó**, phải đến sau phân tích. Không định lượng, không dùng bài học, không tính dự phòng |
| Giao **người giàu kinh nghiệm nhất** và tăng gắn kết stakeholder cho các task rủi ro | Là việc tốt nhưng không định lượng được rủi ro, cũng không áp dụng dữ liệu từ dự án trước |
| Xác định các lần ước tính thiếu trong quá khứ, **ghi lại nguyên nhân gốc**, đặt chiến lược dự phòng | Tập trung **ghi chép lại** bài học của dự án cũ (việc lẽ ra đã làm ở postmortem) thay vì **phân tích để áp dụng** cho dự án này. "Chiến lược" chưa phải là định lượng tác động |

* **Từ khóa nhận diện:** *"similar to a previous project"*, *"applying knowledge gained"*, *"historical"* ➔ nghĩ ngay đến **Lessons Learned / dữ liệu lịch sử (OPA)** làm bước đầu tiên.

## **Additional**

### **Điều kiện phụ thuộc**

> Qualitative Risk Analysis (phân tích định tính để lọc ra rủi ro ưu tiên), [Risk](./pmp_risk.md)
> Lessons Learned & dữ liệu lịch sử (OPA) (nguồn số liệu đầu vào cho EMV, Monte Carlo; xem Postmortem trong [Retrospective](./pmp_retrospective.md))

Xem thêm: [Risk Register](./pmp_risk-register.md), [Contingency Reserve](./pmp_contingency-reserve.md), [Management Reserve](./pmp_management-reserve.md), [Agile Metrics](./pmp_agile-metrics.md) (Monte Carlo cũng dùng để dự báo tiến độ Agile).

### **Lưu ý quan trọng**

* **Con số chỉ tốt khi dữ liệu đầu vào tốt** ("garbage in, garbage out"): đầu vào sai thì kết quả đẹp đến mấy cũng sai.
* EMV là **giá trị trung bình dài hạn**, không phải điều sẽ xảy ra trong lần này. Rủi ro 10% × 100 triệu có EMV 10 triệu, nhưng thực tế bạn hoặc mất 0 hoặc mất 100 triệu, chứ không mất 10 triệu.
* Mô hình không thay thế phán đoán của PM, chỉ **hỗ trợ ra quyết định**.

### **Câu hỏi để bạn tự ôn**

1. Vì sao phân tích định lượng chỉ làm với rủi ro có điểm ưu tiên cao nhất?
2. Tính EMV: xác suất 40%, thiệt hại 25 triệu.
3. Trong ví dụ cây quyết định, nếu xác suất làm lại là 50% thay vì 25%, "Tự xây" có còn rẻ hơn "Mua" không?
4. Biểu đồ S-curve của Monte Carlo cho PM biết điều gì mà một con số ước tính đơn lẻ không cho biết?
5. Biểu đồ Tornado có thanh dài nhất nằm trên cùng, điều đó nói lên điều gì?
6. Dự án trước ước tính một task 20 ngày nhưng thực tế mất 26 ngày. Khi ước tính 3 điểm cho task tương tự ở dự án mới, bạn dùng thông tin này thế nào?
7. Vì sao bài học *"lần sau cần ước tính cẩn thận hơn"* không giúp được gì cho phân tích định lượng? Hãy viết lại cho hữu ích hơn.