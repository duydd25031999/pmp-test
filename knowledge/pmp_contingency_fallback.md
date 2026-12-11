# **Contingency Plan & Fallback Plan (Kế hoạch dự phòng / Plan B & Plan C):** Kế hoạch kích hoạt khi có Trigger rủi ro; Fallback plan khi Contingency không hiệu quả.

## **Main Knowledge**

### 1. Vì sao cần "kế hoạch soạn sẵn"?

- Khi sự cố xảy ra, con người thường **hoảng**, quyết định vội và dễ sai. Nếu đã nghĩ trước *"chuyện X xảy ra thì làm gì"*, team có sẵn **điểm xuất phát**, chỉ cần **đối chiếu với thực tế rồi hành động**, không phải nghĩ lại từ đầu.
- Ví dụ đời thường: trước khi đi phượt, bạn đã biết **nếu thủng lốp thì làm gì** (mang sẵn bộ vá, biết tiệm sửa xe gần nhất). Khi thủng lốp thật, bạn không phải nghĩ lại từ đầu, chỉ cần nhìn nhanh xem vết thủng có vá được không rồi làm.
- Trong PMP, "kế hoạch soạn sẵn" có hai tầng: **Contingency Plan (Plan B)** và **Fallback Plan (Plan C)**.

### 2. Contingency Plan (Kế hoạch dự phòng, Plan B)

- Là kế hoạch hành động **lập sẵn từ trước** cho một **rủi ro đã nhận diện** trong **Risk Register** (rủi ro *known-unknown*: biết là có thể xảy ra, chưa biết có xảy ra không).
- Kế hoạch **"ngủ yên"** cho đến khi xuất hiện **Trigger (chỉ dấu kích hoạt)**, tức là dấu hiệu cho thấy rủi ro **đang xảy ra hoặc sắp xảy ra**.
- **Mục tiêu:** giữ dự án đi đúng hướng với **độ lệch nhỏ nhất**.
- Thường gắn với chiến lược **Accept chủ động** (*Active Acceptance*): chấp nhận rủi ro nhưng chuẩn bị sẵn kế hoạch và tiền.

| Thành phần của một Contingency Plan | Ví dụ (thuê ca sĩ cho Nhạc hội) |
|---|---|
| **Rủi ro** | Ca sĩ chính hủy diễn vào phút chót |
| **Trigger** | Quản lý ca sĩ không xác nhận lịch trước 48 giờ |
| **Hành động** | Gọi ca sĩ dự bị đã đặt cọc giữ lịch |
| **Người phụ trách (Risk Owner)** | Trưởng ban Nội dung |
| **Nguồn tiền** | **Contingency Reserve** (3 triệu đã tính sẵn trong ngân sách) |

### 3. Fallback Plan (Kế hoạch cứu nguy, Plan C)

- Là **tuyến phòng thủ thứ hai**, chỉ dùng **khi Contingency Plan thất bại** hoặc không đủ sức xử lý rủi ro.
- Fallback Plan **chấp nhận thiệt hại lớn hơn** (tốn tiền hơn, trễ hơn, kém đẹp hơn) miễn là **cứu được dự án khỏi đổ vỡ hoàn toàn**.
- Ví dụ: ca sĩ dự bị **cũng** không đến được → Fallback: chuyển tiết mục sang ban nhạc sinh viên của trường, chấp nhận chương trình kém hấp dẫn hơn.

### 4. Workaround (Giải pháp tình thế): không phải là kế hoạch

- **Workaround** là phản ứng **tại chỗ, không có kế hoạch trước**, cho một rủi ro **chưa từng được nhận diện** (*unknown-unknown*), hoặc rủi ro đã **chấp nhận thụ động** mà không chuẩn bị gì.
- Thường được chi bằng **Management Reserve** (quỹ do Sponsor giữ), vì Contingency Reserve chỉ tính cho rủi ro đã biết.
- Sau khi dùng workaround, PM nên **ghi rủi ro đó vào Risk Register** để lần sau có kế hoạch soạn sẵn.

### 5. So sánh nhanh

| | **Contingency Plan (Plan B)** | **Fallback Plan (Plan C)** | **Workaround** |
|---|---|---|---|
| Lập khi nào | **Trước**, lúc lập kế hoạch ứng phó rủi ro | **Trước**, cùng lúc với Plan B | **Sau**, ngay khi sự cố xảy ra |
| Dùng cho | Rủi ro **đã nhận diện** | Rủi ro đã nhận diện, khi **Plan B thất bại** | Rủi ro **chưa nhận diện** |
| Kích hoạt bởi | **Trigger** | **Plan B không hiệu quả** | Sự cố bất ngờ |
| Mức thiệt hại chấp nhận | Nhỏ | Lớn hơn | Tùy tình huống |
| Nguồn tiền | **Contingency Reserve** | Contingency Reserve | **Management Reserve** |

### 6. Khi rủi ro đã biết xảy ra thật: PM làm gì đầu tiên?

> **Quy tắc:** rủi ro **đã có trong Risk Register** vừa xảy ra → **mở Risk Register, đối chiếu phương án đã lập với tình hình hiện tại, cập nhật nếu cần, rồi mới thực hiện**. Không ngồi nghĩ lại từ đầu, không chạy đi hỏi khắp nơi, cũng không làm theo nguyên văn mà chưa kiểm tra.

```
[Trigger xuất hiện] ➔ [Mở Risk Register: rủi ro này đã có kế hoạch chưa?]
        │
        ├── Có ➔ [Xem kế hoạch còn khớp thực tế không?] ➔ [Cập nhật nếu cần] ➔ [Thực hiện Plan B] ➔ [Theo dõi kết quả]
        │                                                                              │
        │                                                     Plan B không hiệu quả ➔ [Thực hiện Plan C / phương án mới]
        │
        └── Chưa ➔ [Workaround] ➔ [Ghi rủi ro vào Risk Register cho lần sau]
```

- **Kế hoạch soạn sẵn có thể đã cũ.** Thực tế có thể khác giả định lúc lập kế hoạch (mức thiệt hại lớn hơn, điều kiện đã thay đổi). Vì vậy trước khi làm, PM **xem lại và cập nhật** kế hoạch theo tình hình mới nhất (xem mục 7).
- **Plan B thất bại thì không cố bám.** Nếu team đã có phương án tốt hơn, PM **cập nhật kế hoạch quản lý rủi ro / Risk Register** rồi triển khai phương án mới, và **thông báo minh bạch** cho stakeholder. Không làm trước rồi báo sau.
- **Sau khi xử lý xong:** cập nhật **Risk Register**, **Issue Log** (rủi ro đã xảy ra trở thành issue), **Lessons Learned**, và kiểm tra quỹ **Contingency Reserve** còn bao nhiêu.

### 7. Kế hoạch dự phòng là để tham khảo, không phải mệnh lệnh

> **Có Trigger không có nghĩa là thực hiện ngay.** Kế hoạch dự phòng được viết theo **giả định lúc lập kế hoạch**, còn PM phải xử lý **tình hình thực tế hôm nay**. Trình tự đúng là **Xem lại ➔ Cập nhật ➔ Thực hiện**, không phải **Trigger ➔ Làm nguyên văn**.

- Kế hoạch dự phòng giống **bản đồ vẽ từ trước**: rất hữu ích để biết đi hướng nào, nhưng nếu con đường trên bản đồ đang bị ngập thì phải đổi lối. PM **dùng kế hoạch làm điểm xuất phát** và **được phép sửa** cho khớp thực tế.

#### Xem lại những gì?

| Câu hỏi | Vì sao cần hỏi |
|---|---|
| Sự cố thực tế có **giống giả định** không? | Mức thiệt hại có thể lớn hơn hoặc khác loại so với dự tính |
| Hành động trong kế hoạch **còn làm được** không? | Người phụ trách, vật tư, nhà cung cấp có thể không còn sẵn sàng |
| **Tiền và thời gian** dự trù còn đủ không? | Giá có thể đã tăng, Contingency Reserve có thể đã dùng một phần |
| Làm theo kế hoạch có gây ra **rủi ro mới** không? | Bối cảnh đã đổi, nên phương án cũ có thể sinh ra **rủi ro thứ cấp** (*secondary risk*) |

#### Ví dụ: ca sĩ chính của Nhạc hội hủy diễn

| | **Lúc lập kế hoạch** | **Lúc sự cố xảy ra** | **Cập nhật** |
|---|---|---|---|
| **Thời lượng** | Ca sĩ dự bị hát 45 phút | Ca sĩ dự bị chỉ hát được 30 phút | Thêm tiết mục ban nhạc sinh viên 15 phút |
| **Chi phí** | 3 triệu | Ca sĩ dự bị báo giá 4 triệu | Trình đúng cấp duyệt khoản chênh lệch 1 triệu, cập nhật Risk Register |

➔ Nếu gọi ca sĩ dự bị theo đúng kế hoạch cũ mà không kiểm tra, đêm nhạc sẽ **hụt 15 phút** và **vượt khoản 3 triệu** đã dự trù.

#### Ba cách hiểu sai

| Cách hiểu sai | Vì sao sai | Hiểu đúng |
|---|---|---|
| *"Có Trigger thì kích hoạt ngay nguyên văn"* | Kế hoạch có thể không còn khớp, làm theo sẽ kém hiệu quả | **Đối chiếu với thực tế** trước khi làm |
| *"Chỉ là tham khảo nên khỏi cần dùng, nghĩ lại từ đầu"* | Lãng phí công chuẩn bị và mất thời gian lúc gấp | **Bắt đầu từ kế hoạch có sẵn**, chỉ sửa phần không còn khớp |
| *"Xem lại nghĩa là dừng việc, chờ phân tích đầy đủ"* | Dự án càng dừng lâu, thiệt hại càng lớn | Xem lại **nhanh, đủ để hành động**, rồi khắc phục ngay |

#### Giới hạn khi sửa kế hoạch

- **Sửa xong phải ghi lại:** cập nhật **Risk Register** và báo cho những người liên quan, để ai cũng làm theo cùng một phiên bản.
- **Sửa vượt quyền thì phải xin duyệt:** nếu phương án mới cần nhiều tiền hơn Contingency Reserve hoặc phải đổi baseline, PM **lập Change Request** theo [ICC](./pmp_icc.md), không tự quyết.
- **An toàn con người luôn đi trước:** nếu sự cố đang đe dọa tính mạng, PM thực hiện ngay các biện pháp an toàn bắt buộc rồi mới xem lại phần còn lại của kế hoạch.

## **Additional**

### **Điều kiện phụ thuộc**

> [Risk Register & Prompt Lists](./pmp_risk-register.md) (Plan B gắn với từng rủi ro trong sổ), [Risk Response - Threats](./pmp_threat.md) (đặc biệt chiến lược Mitigate và Active Acceptance), [Contingency Reserve](./pmp_contingency-reserve.md) (nguồn tiền cho Plan B/C), [Management Reserve](./pmp_management-reserve.md) (nguồn tiền cho Workaround)

### **Ví dụ: ứng dụng đặt món căng-tin trong tuần khai trương**

| Rủi ro | Trigger | Contingency Plan (Plan B) | Fallback Plan (Plan C) |
|---|---|---|---|
| Máy chủ quá tải giờ cao điểm trưa | CPU máy chủ > 80% trong 5 phút | Bật thêm máy chủ dự phòng (đã cấu hình sẵn) | Tạm tắt tính năng đặt trước, chỉ giữ đặt món tại chỗ |
| Cổng thanh toán online lỗi | Hơn 10% giao dịch thất bại trong 15 phút | Chuyển sang cổng thanh toán thứ hai đã ký hợp đồng | Cho phép đặt món, trả tiền mặt tại quầy |
| Nhân viên căng-tin không biết dùng app | Hơn 20 đơn bị bỏ sót trong ngày đầu | Cử 2 thành viên team trực tại quầy hướng dẫn | Quay về ghi đơn bằng giấy song song với app trong 1 tuần |

- **Workaround:** Ngày thứ 3, mất điện toàn khu căng-tin (chưa ai nghĩ tới). Team mượn bộ phát Wi-Fi 4G và sạc dự phòng để quầy vẫn nhận đơn. Sau đó team **thêm rủi ro "mất điện" vào Risk Register** kèm Plan B: thuê UPS cho máy tính quầy.

### **Lỗi thường gặp**

| Sai | Hậu quả | Đúng |
|---|---|---|
| Có Risk Register nhưng không ghi Trigger | Không ai biết khi nào phải kích hoạt Plan B | Mỗi rủi ro quan trọng có **Trigger đo được** |
| Rủi ro xảy ra, PM họp bàn từ đầu | Mất thời gian, trong khi kế hoạch đã có sẵn | **Mở Risk Register** trước |
| Làm theo Plan B cũ dù thực tế đã khác | Kế hoạch không còn hiệu quả | **Xem lại và cập nhật** trước khi làm |
| Dừng việc để chờ phân tích đầy đủ rồi mới xem kế hoạch | Thiệt hại kéo dài, trong khi kế hoạch đã có sẵn | **Xem lại nhanh**, cập nhật rồi khắc phục ngay |
| Plan B thất bại vẫn cố làm tiếp | Thiệt hại tăng thêm | Chuyển sang **Plan C** hoặc phương án mới đã cập nhật |
| Dùng Contingency Reserve cho rủi ro chưa nhận diện | Sai nguồn tiền | Rủi ro chưa nhận diện dùng **Management Reserve** (cần Sponsor duyệt) |
| Xử lý xong rồi thôi | Lần sau lại bất ngờ | Cập nhật **Risk Register, Issue Log, Lessons Learned** |

### **Câu hỏi để bạn tự ôn**

1. Contingency Plan và Fallback Plan khác nhau ở điểm nào? Khi nào dùng Fallback?
2. Trigger là gì? Hãy viết một Trigger đo được cho rủi ro "mưa lớn trong đêm nhạc hội".
3. Workaround khác Contingency Plan thế nào? Tiền cho mỗi loại lấy từ quỹ nào?
4. Một rủi ro đã có trong Risk Register vừa xảy ra. Việc đầu tiên PM nên làm là gì?
5. Vì sao PM cần xem lại kế hoạch dự phòng trước khi thực hiện, thay vì làm theo ngay?
6. "Kế hoạch dự phòng chỉ để tham khảo" có nghĩa là PM được bỏ qua nó không? Khi nào sửa kế hoạch phải xin duyệt?

### **Bài học từ đề thi**

> **LMS Business Q73:** *Vật liệu nhập khẩu bị chậm thông quan, ảnh hưởng đường găng. PM nên làm gì đầu tiên?*

- **Đáp án đúng:** *Xem lại Risk Register và thực hiện phương án ứng phó tương ứng.* Chậm thông quan hàng nhập khẩu là rủi ro **rất dễ đoán trước**, nên gần như chắc chắn đã có kế hoạch.
- **Sai:** *"Tìm nguyên nhân và đưa vào hồ sơ mời thầu"* (dành cho lần mua sau, không cứu dự án hiện tại); *"Hỏi đội logistics cách làm nhanh hơn"* (có thể phương án đã có sẵn trong Risk Register).

> **LMS Business Q15:** *Công trường ở vùng nổi tiếng thời tiết khắc nghiệt bị hư hại một phần, công việc tạm dừng. PM nên làm gì đầu tiên?*

- **Đáp án đúng:** *Xem lại kế hoạch ứng phó khẩn cấp, cập nhật theo tình hình mới nhất, rồi thực hiện biện pháp khắc phục.* Đủ 3 bước: **xem kế hoạch có sẵn → chỉnh cho khớp thực tế → khắc phục**.
- **Bài học:** kế hoạch ứng phó là **tài liệu để tham khảo và điều chỉnh**, không phải quy trình phải làm nguyên văn ngay khi sự cố xảy ra.
- **Sai:** *"Kích hoạt quy trình khẩn cấp và ghi lại sự cố để xem sau"*: dùng kế hoạch cũ mà không kiểm tra, và không có hành động khắc phục để dự án chạy lại.
- **Sai:** *"Dừng việc đến khi team rủi ro đánh giá đầy đủ tác động"*: công việc đã dừng, chờ phân tích đầy đủ chỉ kéo dài thiệt hại trong khi kế hoạch đã có sẵn.
- **Sai:** *"Báo ngay lãnh đạo và đề nghị đánh giá lại tính khả thi của dự án"*: hư hại mới là **một phần** và tạm thời, leo thang như vậy là quá sớm khi PM chưa xem kế hoạch đã có.

> **LMS Business Q37:** *Rủi ro xảy ra với tác động lớn hơn dự kiến, kế hoạch giảm thiểu ban đầu sẽ không hiệu quả. Team đã nghĩ ra phương án mới tốt hơn, cần làm gấp.*

- **Đáp án đúng:** *Cập nhật kế hoạch quản lý rủi ro và triển khai phương án mới.*
- **Sai:** *"Thực hiện contingency response rồi báo stakeholder sau"*: contingency response chính là kế hoạch cũ đã biết là không hiệu quả, và "báo sau" là thiếu minh bạch.
