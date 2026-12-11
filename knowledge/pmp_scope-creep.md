# **Scope Creep (Phình to phạm vi): Hậu quả khi không kiểm soát tốt yêu cầu của Stakeholder.**

## **Main Knowledge**

### 1. Scope Creep là gì?

> **Scope Creep** là việc phạm vi sản phẩm hoặc dự án **phình to dần dần, âm thầm, không được kiểm soát**, và quan trọng nhất là **CHƯA ĐƯỢC PHÊ DUYỆT CHÍNH THỨC**.

- Stakeholder liên tục xin thêm tính năng, thêm việc "tiện tay làm giúp", nhưng **không hề** điều chỉnh tương ứng:
  - ⏳ **Thời gian** (không cho thêm ngày).
  - 💰 **Ngân sách** (không cấp thêm tiền).
  - 👨‍💻 **Nguồn lực** (không thêm người).
- **Hậu quả:** phá vỡ cân bằng giữa các ràng buộc → vượt chi phí, trễ hạn, chất lượng giảm vì team bị phân tán, team kiệt sức.

> Ví dụ đời thường: nhóm bạn nhờ bạn "làm slide giúp", rồi "tiện thêm video", rồi "tiện in luôn tài liệu". Không ai cho bạn thêm thời gian, và cuối cùng bài chính của bạn bị trễ hạn.

### 2. Scope Creep và Gold Plating

| | **Scope Creep** | **Gold Plating** |
|---|---|---|
| **Ai gây ra** | **Stakeholder bên ngoài team** (khách hàng, sponsor, người dùng) xin thêm | **Chính team** tự làm thêm |
| **Lý do** | "Tiện thì làm giúp luôn" | "Làm thế cho đẹp", "chắc khách sẽ thích" |
| **Có được duyệt không?** | Không | Không |
| **Ví dụ** | Thầy cố vấn nhờ in thêm 100 thiệp mời ép kim | Đội mỹ thuật tự làm thêm khung Photo Booth 3D vì nghĩ sẽ đẹp |

- **Cả hai đều sai**, vì công việc được làm **ngoài phạm vi đã duyệt**, tốn tiền và thời gian mà không ai cân nhắc.
- **Gold Plating cũng nguy hiểm:** thứ team nghĩ là "đẹp" chưa chắc khách hàng cần; nó còn tạo thêm lỗi và thêm việc bảo trì.

### 3. Nguyên nhân gốc rễ

#### 3.1. Yêu cầu ban đầu mập mờ

- Khi yêu cầu mơ hồ, ranh giới giữa **Scope In** (sẽ làm) và **Scope Out** (không làm) cũng mơ hồ. Đây là **nguyên nhân hàng đầu** gây Scope Creep và tranh cãi khi nghiệm thu.

**Cách xử lý:**
1. **Chốt danh sách Scope Out (Exclusions) trước:** khi Scope In còn mơ hồ, cách nhanh nhất khoanh vùng là ngồi với Sponsor và stakeholder chính để chốt **những gì dứt khoát KHÔNG làm**.
2. **Dùng Prototype / Mock-up:** đừng bắt stakeholder đọc tài liệu dài khi họ chưa hình dung được sản phẩm. Cho họ **thao tác trên mẫu thử**, ý tưởng mơ hồ sẽ nhanh chóng thành yêu cầu cụ thể.
3. **Tiêu chí nghiệm thu đo được (Acceptance Criteria):** thay *"giao diện đẹp"*, *"chạy nhanh"* bằng *"tải trang dưới 2 giây"*, *"thanh toán trong 3 bước"*.
4. **Thống nhất quy trình thay đổi:** nói rõ với stakeholder rằng mọi yêu cầu mới ngoài khung đã thỏa thuận sẽ được ghi nhận, đánh giá tác động, rồi mới quyết định (mục 5).

**Nếu dự án theo Agile / Hybrid:**
- **Chi tiết hóa lũy tiến (Progressive Elaboration):** chấp nhận yêu cầu được làm rõ dần; việc còn xa giữ ở mức Epic.
- **Spike:** đưa việc nghiên cứu ngắn có timebox vào Sprint để khám phá trước khi làm thật.
- **Definition of Ready (DoR):** story phải đạt chuẩn **INVEST** và có Acceptance Criteria mới được kéo vào Sprint. Story còn mập mờ thì DoR **chặn lại**.
- **Họp "Three Amigos" (PO + Dev + QA):** cùng làm rõ story bằng cú pháp **Given – When – Then** để loại bỏ sự mơ hồ của ngôn ngữ tự nhiên.

#### 3.2. Gold Plating (team tự làm thêm)

- Team hoặc tình nguyện viên tự thêm tính năng "cho đẹp" mà không báo PM (xem mục 2).

#### 3.3. Không có hoặc bỏ qua quy trình kiểm soát thay đổi

- Khi stakeholder đưa ra yêu cầu mới, PM chuyên nghiệp **tránh hai thái độ sai**:
  1. ❌ **Gật đầu đồng ý ngay** → Scope Creep, vỡ tiến độ và ngân sách.
  2. ❌ **Im lặng phân tích quá lâu** → stakeholder nghĩ PM chậm chạp, bối rối, và tiếp tục hối thúc.

**Cách phản hồi chuyên nghiệp theo 3 pha:**

| Pha | Khi nào | Làm gì |
|---|---|---|
| **1. Xác nhận + hẹn thời gian** | Trong **15–30 phút** sau khi nhận yêu cầu | Nhắn/email ngắn: *"Em đã nhận yêu cầu (đã ghi vào Change Log). Em đang cùng team phân tích tác động lên tiến độ, chi phí, chất lượng, rủi ro. Em sẽ gửi phân tích kèm 2 phương án vào [thời điểm cụ thể]."* |
| **2. Phân tích tác động** | Trong khoảng thời gian đã hẹn | Đánh giá tác động lên **Scope, Schedule, Cost Baseline**, rủi ro, chất lượng; dựa vào **Ma trận đánh đổi** đã thống nhất (yếu tố nào cố định, yếu tố nào được co giãn); xây **2–3 phương án** |
| **3. Trình bày đúng hẹn** | Đúng thời điểm đã hẹn | Họp trực tiếp, trình bày phân tích ngắn gọn, khách quan; đưa ra phương án và **khuyến nghị**; đưa yêu cầu vào quy trình **ICC** để duyệt chính thức |

- **Ví dụ phương án đánh đổi:**
  - *Kiểu Agile:* giữ nguyên deadline và ngân sách → bỏ bớt tính năng cũ có ưu tiên thấp tương ứng.
  - *Kiểu Predictive:* làm thêm phạm vi mới → xin thêm ngân sách và thời gian.
- **Vũ khí giúp phản hồi nhanh:** thống nhất **Ma trận đánh đổi** với Sponsor ngay từ lúc lập kế hoạch; duy trì **Change Log trực tuyến** mà mọi người cùng xem được.

### 4. Ba lá chắn phòng ngừa Scope Creep

1. **Project Scope Statement chi tiết:** ghi rõ danh sách **những gì KHÔNG làm** (*Exclusions*).
2. **WBS và WBS Dictionary:** việc không có trong WBS thì **không làm**.
3. **Integrated Change Control (ICC):** mọi thay đổi đều phải qua quy trình (mục 5).

### 5. Không phải từ chối mọi thay đổi

#### 5.1. Bẫy "Scope Kill"

- Nếu PM **từ chối mọi thay đổi**, sản phẩm có thể làm ra đúng 100% kế hoạch cũ nhưng **lỗi thời, không ai muốn dùng**, vì thị trường đã thay đổi.
- Thay đổi mang lại **giá trị tốt hơn** đều đáng được xem xét. Điều kiện là **không được đưa thẳng vào làm**, mà phải qua ICC.

#### 5.2. Luồng xử lý một yêu cầu thay đổi

```
[Yêu cầu mới] ➔ [1. Ghi nhận bằng văn bản] ➔ [2. Đánh giá tác động cùng team] ➔ [3. Lập CR hoàn chỉnh] ➔ [4. CCB/Sponsor quyết định] ➔ [5. Cập nhật baseline & thực hiện]
```

1. **Ghi nhận:** yêu cầu nói miệng cũng phải được ghi lại (Change Log). Nếu khách hàng nói thẳng với một thành viên team, thành viên đó **chuyển cho PM**, không tự làm.
2. **Đánh giá tác động:** PM cùng team xem thêm tính năng này tốn bao nhiêu tiền, bao nhiêu giờ, có nằm trên đường găng không, có phát sinh rủi ro mới không.
3. **Lập Change Request:** đóng gói phân tích + phương án + khuyến nghị (thay đổi nhỏ, trong quyền PM và không đụng baseline thì có thể không cần lên CCB, tùy Change Management Plan).
4. **Quyết định:** CCB hoặc Sponsor duyệt, bác, hay hoãn.
5. **Nếu duyệt:** cập nhật Scope, Schedule, Cost Baseline → thông báo → **bây giờ mới làm**. **Nếu bác:** ghi Change Log, giải thích cho người đề xuất, tiếp tục theo kế hoạch cũ.

Chi tiết từng bước xem [ICC](./pmp_icc.md) và [Change Request](./pmp_cr.md).

### 6. Progressive Elaboration KHÁC Scope Creep

| | **Progressive Elaboration** (Chi tiết hóa lũy tiến) | **Scope Creep** (Phình to phạm vi) |
|---|---|---|
| **Bản chất** | **Làm rõ dần chi tiết** của việc **đã có trong phạm vi** | **Thêm việc mới** một cách âm thầm |
| **Phê duyệt** | Đã nằm trong Scope Baseline, chỉ là lúc đầu chưa đủ chi tiết | **Chưa được phê duyệt**, không có thêm tiền/thời gian |
| **Ví dụ (Nhạc hội)** | Kế hoạch ghi *"thuê hệ thống chiếu sáng"*; 2 tuần sau chốt chi tiết *"8 đèn PAR LED và 2 đèn Moving Head"* | Kế hoạch chỉ có đêm nhạc; Trưởng ban Hậu cần tự hứa làm thêm *"khu ẩm thực 10 quầy"* mà không báo PM |

## **Bài học từ đề thi**

> **LMS Business Q67:** *PM nhận phàn nàn rằng team không phản hồi đúng yêu cầu của khách hàng. Nhưng PM biết team đang nhận nhiều yêu cầu ngoài phạm vi từ khách hàng.*

- **Đáp án đúng:** *Cùng khách hàng xem lại phạm vi, và đảm bảo mọi yêu cầu được ghi nhận, xử lý như change request.*
- **Sai:** *"Đề nghị khách hàng giải thích rõ hơn yêu cầu"* (vấn đề là **ngoài phạm vi**, không phải không rõ); *"Yêu cầu được dự mọi buổi trao đổi giữa team và khách hàng"* (kiểm soát vi mô, không sửa gốc); *"Khuyến khích team hỏi 5 Whys với khách hàng"* (không liên quan).

> **LMS Business Q38:** *Dự án đã xong 70%. Trong buổi review, stakeholder muốn thêm tính năng mới ngoài phạm vi nhưng gấp. Việc tiếp theo?*

- **Đáp án đúng:** *Cùng team xem xét yêu cầu, rồi khởi động quy trình kiểm soát thay đổi chính thức nếu cần.*
- **Sai:** *"Nộp CR lên CCB và báo Sponsor"* (CR chưa có phân tích); *"Cập nhật kế hoạch để đưa thay đổi vào"* (làm chui); *"Hứa sẽ làm ở bản sau"* (tự quyết thay quy trình).

## **Additional**

### **Điều kiện phụ thuộc**

> [Stakeholder](./pmp_stakeholder.md), [Baseline](./pmp_baseline.md) (Scope Creep là sự phình to vô tổ chức so với baseline do tác động từ stakeholder)

Xem thêm: [Integrated Change Control](./pmp_icc.md), [Change Request](./pmp_cr.md), [WBS](./pmp_wbs.md), [Product Backlog & Scrum Artifacts](./pmp_scrum-artifact.md).

### **Ví dụ: Scope Creep "rút ruột" Đại nhạc hội**

- **Phạm vi đã duyệt:** sân khấu ngoài trời 100m², căng bạt backdrop chính, phát 500 vé.
- **Các yêu cầu âm thầm xuất hiện:**
  1. *Thầy cố vấn:* "Em ơi, tiện in thêm cho thầy 100 thiệp mời ép kim gửi các Trưởng khoa nhé!"
  2. *Trưởng ban Truyền thông:* "Đội mỹ thuật làm thêm khung Photo Booth 3D cho tân sinh viên check-in đi, nhanh mà!"
  3. *Ca sĩ sinh viên:* "Ban tổ chức chuẩn bị thêm cho anh 2 pháo hoa điện và 4 bạn múa minh họa nhé!"
- **Hậu quả:** tình nguyện viên vì nể nên tự làm mà không báo PM. Đêm trước sự kiện: quỹ hết tiền, đội mỹ thuật thức trắng 3 đêm, backdrop chính chưa căng xong, chương trình trễ.
- **Nếu có phòng ngừa:**
  - Scope Statement ghi: *"Dự án chỉ phụ trách âm thanh, ánh sáng, sân khấu; **không bao gồm** in ấn thiệp mời, quà tặng, hiệu ứng pháo hoa."*
  - Khi có yêu cầu Photo Booth, PM phân tích: *"Thêm Photo Booth tốn 2 triệu và lùi việc dựng backdrop 1 ngày. Phương án: (A) bỏ khu banner phụ để bù tiền, hoặc (B) xin thêm 2 triệu."* → trình Thầy Bí thư quyết định.

### **Khi dự báo Sponsor sẽ đổi 30–50% phạm vi**

**Chuẩn bị từ lúc lập kế hoạch:**

| Việc | Cách làm |
|---|---|
| **Chọn cách tiếp cận phù hợp** | Không dùng Waterfall cố định phạm vi; dùng **Hybrid/Agile** (cố định thời gian, chi phí; phạm vi linh hoạt) hoặc **Rolling Wave Planning** (chỉ chi tiết phần sắp làm) |
| **Lập quy trình thay đổi và CCB** | Ghi rõ trong Change Management Plan: ai duyệt, nộp CR thế nào |
| **Ghi rủi ro vào Risk Register** | *"Do định hướng của Sponsor chưa ổn định (nguyên nhân), Sponsor có thể đổi 30–50% phạm vi (sự kiện), dẫn đến vượt ngân sách, trễ hạn, team kiệt sức (tác động)"*; có Trigger và Risk Owner |
| **Thống nhất Ma trận đánh đổi** | "Nếu thêm 10% phạm vi mới, Sponsor đồng ý bỏ 10% phạm vi cũ ưu tiên thấp", hoặc "cấp thêm tiền và thời gian" |
| **Dự phòng và giao theo giá trị** | Có **Contingency Reserve**; chia sản phẩm thành các khối giá trị nhỏ chạy độc lập (MVP/MBI), để dù đổi hướng, phần đã làm vẫn dùng được |

**Khi Sponsor đổi phạm vi thật:** ghi nhận → phân tích tác động (chi phí, tiến độ, phần đã làm phải bỏ, rủi ro kiệt sức) → trình các phương án (A: đổi phạm vi giữ deadline; B: thêm tiền và thời gian; C: nếu Business Case không còn hợp lý thì cân nhắc dừng dự án) → CCB/Sponsor quyết → cập nhật baseline (dữ liệu quá khứ giữ nguyên, baseline mới áp dụng từ lúc duyệt) → thông báo cho team.

### **User Story theo tiêu chuẩn INVEST**

Story rõ ràng giúp giảm mơ hồ, từ đó giảm Scope Creep. Một story tốt đạt 6 tiêu chí của Bill Wake:

| Chữ | Ý nghĩa | Ví dụ (giỏ hàng app căng-tin) |
|---|---|---|
| **I**ndependent | Làm, test, giao **độc lập**, không phụ thuộc cứng vào story khác | Làm tính năng "chặn giỏ hàng trống" trước khi có cổng thanh toán |
| **N**egotiable | Có thể **thương lượng** chi tiết khi trao đổi | Hiện popup hay làm mờ nút bấm: PO và Dev bàn với nhau |
| **V**aluable | Mang **giá trị** rõ ràng cho người dùng | Tránh cho sinh viên bấm thanh toán khi chưa chọn món |
| **E**stimable | Đủ rõ để team **ước lượng** được | Team ước lượng 3 điểm |
| **S**mall | Đủ nhỏ để làm xong **trong một Sprint** | Làm xong trong 2 ngày |
| **T**estable | Có điều kiện để **kiểm thử** được | Giỏ trống → nút "Thanh toán" bị vô hiệu hóa |

### **Câu hỏi để bạn tự ôn**

1. Scope Creep và Gold Plating khác nhau thế nào? Cả hai có điểm chung gì?
2. Vì sao yêu cầu mập mờ là nguyên nhân hàng đầu gây Scope Creep? Kể 3 cách xử lý.
3. Progressive Elaboration có phải Scope Creep không? Vì sao?
4. Vì sao PM không nên từ chối mọi thay đổi?
5. Khách hàng nhắn thẳng cho một lập trình viên nhờ "sửa nhanh" một tính năng ngoài phạm vi. Lập trình viên nên làm gì?
6. Khi nhận yêu cầu thay đổi, vì sao PM nên phản hồi xác nhận trong 15–30 phút thay vì im lặng phân tích?
