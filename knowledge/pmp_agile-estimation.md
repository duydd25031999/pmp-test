# **Agile Estimation & Prioritization (Ước lượng & Ưu tiên Agile):** Story Points, Planning Poker, Wideband Delphi, T-Shirt Sizing, Fist of Five, MoSCoW, Kano Model, WSJF (Weighted Shortest Job First), Cost of Delay. 

## **Main Knowledge**

### Agile Estimation (Ước lượng trong Agile)

> Cách truyền thống thường hỏi: "Việc này mất **bao nhiêu giờ**?" 

- Vấn đề là con người rất khó đoán chính xác số giờ cho việc chưa từng làm, và con số đó còn phụ thuộc vào *ai* làm.
0 Agile đổi câu hỏi thành: "Việc này **lớn cỡ nào so với những việc khác**?" Đây là nền tảng của hai kỹ thuật dưới đây.

#### Ước lượng tương đối (Relative Sizing)

- Thay vì nói "mất 6 giờ", đội **so sánh** các công việc với nhau và gán cho mỗi việc một con số gọi là **Story Point**. Story Point **không phải giờ**, mà là thước đo kích thước tương đối của công việc.

#### Story Point đo cái gì?

Ba yếu tố gộp lại:

| Yếu tố | Câu hỏi đặt ra |
|---|---|
| **Độ phức tạp (complexity)** | Việc này khó đến đâu? |
| **Nỗ lực (effort)** | Cần làm nhiều đến đâu? |
| **Rủi ro / độ bất định (risk)** | Có nhiều điều chưa biết không? |

#### Dãy Fibonacci: 1, 2, 3, 5, 8, 13...

- Mỗi số bằng tổng hai số đứng trước. Điểm đáng chú ý là **khoảng cách giữa các số tăng dần**.

- **Vì sao dùng dãy này?** Việc càng lớn thì ước lượng càng kém chính xác. V
	- Với việc nhỏ, phân biệt 2 và 3 là hợp lý.
	- Với việc lớn, phân biệt 12 và 13 là vô nghĩa. 
- Dãy Fibonacci **buộc đội chọn một mức rõ ràng** (8 hay 13) thay vì cãi nhau về chênh lệch nhỏ mà không ai biết đúng hay sai.

#### Cách hoạt động: dùng "việc chuẩn" làm mốc

Đội chọn một công việc quen thuộc làm mốc, rồi so sánh các việc khác với nó.

*Ví dụ (nhóm làm bài tập lớn):*
- Mốc: "Làm trang bìa và mục lục" = **2 điểm**.
- "Viết phần giới thiệu" nhỉnh hơn một chút → **3 điểm**.
- "Khảo sát 30 người rồi phân tích số liệu" khó hơn nhiều, nhiều điều chưa biết → **13 điểm**.

Không ai phải trả lời "mất mấy giờ". Chỉ cần nói "việc này gấp khoảng mấy lần việc mốc".

#### Vì sao cách này hiệu quả?

- **Con người so sánh giỏi hơn đoán tuyệt đối.** Dễ nói "to gấp đôi cái kia" hơn là đoán trọng lượng chính xác.
- **Không phụ thuộc người làm.** Một việc 5 điểm vẫn là 5 điểm dù người giỏi hay người mới làm, chỉ có tốc độ làm khác nhau.
- **Phản ánh cả rủi ro**, thứ mà ước lượng bằng giờ dễ bỏ sót.
- **Dự báo dựa trên thực tế:** sau vài vòng lặp, đội biết mình thường hoàn thành bao nhiêu điểm mỗi vòng (gọi là *velocity*), từ đó dự đoán được tiến độ.

### Planning Poker (Wideband Delphi)

#### Ý nghĩa

Planning Poker là kỹ thuật **ước lượng tập thể để đạt đồng thuận**. Nó là biến thể của phương pháp **Wideband Delphi**: mỗi người ước lượng **độc lập**, sau đó thảo luận để thu hẹp khác biệt.

### Các bước thực hiện

| Bước | Hành động |
|---|---|
| **1** | Product owner trình bày một user story và trả lời câu hỏi làm rõ |
| **2** | Mỗi thành viên **tự chọn một thẻ điểm** (1, 2, 3, 5, 8, 13...) và **úp xuống**, chưa cho ai thấy |
| **3** | Cả đội **cùng lật thẻ một lúc** |
| **4** | Nếu các thẻ giống nhau hoặc gần nhau, chốt điểm |
| **5** | Nếu chênh lệch lớn, **người có điểm cao nhất và thấp nhất giải thích lý do** |
| **6** | Cả đội thảo luận, rồi **ước lượng lại**. Lặp lại đến khi đồng thuận |

#### Vì sao phải lật thẻ cùng lúc?

Để tránh **hiệu ứng neo (anchoring)**: nếu một người có tiếng nói ước lượng trước, người khác dễ chạy theo mà không nghĩ độc lập. Lật cùng lúc giúp mỗi người thể hiện ý kiến thật.

#### Vì sao hỏi người cao nhất và thấp nhất?

Chênh lệch lớn thường **không phải do ai đó tính sai**, mà do mỗi người **đang hiểu hoặc giả định khác nhau**.

*Ví dụ:* Cả đội ước lượng việc "thêm chức năng đăng nhập".
- Bạn A giơ **3 điểm**: "Chỉ cần form email và mật khẩu."
- Bạn B giơ **13 điểm**: "Còn phải đăng nhập bằng Google, quên mật khẩu, khóa tài khoản sau nhiều lần nhập sai nữa."

Cuộc thảo luận làm lộ ra: *yêu cầu chưa rõ*. Đội hỏi product owner, thống nhất phạm vi, rồi ước lượng lại và dễ dàng hội tụ. Chính **những giả định ẩn** được đưa ra ánh sáng mới là giá trị lớn nhất của kỹ thuật này, hơn cả con số cuối cùng.

#### Kết quả mong đợi

- Con số được **cả đội cùng đồng ý**, nên cam kết cao hơn.
- Hiểu biết chung về công việc **rõ hơn**, phát hiện sớm điểm mơ hồ.
- Tận dụng **kiến thức của nhiều vai trò** (lập trình, kiểm thử, thiết kế) thay vì một người đoán.

### So sánh nhanh hai khái niệm

Mình chỉ nêu vai trò để bạn tự đối chiếu:

| | Relative Sizing | Planning Poker |
|---|---|---|
| **Là gì** | Nguyên tắc / cách đo | Kỹ thuật / cách thực hiện |
| **Trả lời câu hỏi** | "Đo bằng đơn vị nào?" | "Làm sao cả đội cùng đưa ra con số?" |

Hai thứ thường dùng **cùng nhau**: Planning Poker là cách phổ biến để đội gán Story Point theo kiểu ước lượng tương đối.

### Những hiểu lầm thường gặp

1. **"Story Point là số giờ ẩn."** Không phải. Đừng quy đổi cứng 1 điểm = 4 giờ, vì sẽ mất lợi ích của ước lượng tương đối.
2. **"Điểm của đội này so sánh được với đội khác."** Thường không. Mỗi đội có mốc riêng, nên điểm chỉ có nghĩa trong nội bộ đội.
3. **"Planning Poker là cuộc thi bỏ phiếu theo đa số."** Không. Mục tiêu là *đồng thuận sau khi hiểu nhau*, không phải bên đông thắng.
4. **"Phải ước lượng thật chính xác."** Không. Mục đích là đủ tốt để lập kế hoạch, và cải thiện dần qua từng vòng lặp.

### Agile Prioritization (Ưu tiên hóa trong Agile)

- Đội Agile luôn có nhiều việc hơn khả năng làm. Vì vậy họ phải trả lời ba câu hỏi:

| Câu hỏi | Công cụ trong bài |
|---|---|
| **Làm bao nhiêu việc** trong vòng lặp (sprint) này? | Capacity-driven Planning |
| **Làm việc nào trước** để mang lại giá trị kinh tế cao nhất? | WSJF |
| **Làm tính năng nào** để khách hàng hài lòng? | Mô hình Kano |

#### Capacity-driven Planning: Lập kế hoạch dựa trên năng lực thực tế

##### Hai cách quyết định "kéo bao nhiêu việc vào sprint"

| | Velocity-driven | Capacity-driven |
|---|---|---|
| **Dựa vào** | Số Story Point trung bình đội hoàn thành ở các sprint trước | Số giờ làm việc thực tế còn lại của từng người trong sprint này |
| **Giả định ngầm** | Sprint này giống các sprint trước | Mỗi sprint có thể khác nhau |
| **Điểm yếu** | Sai khi có người nghỉ phép, ngày lễ, nhiều cuộc họp bất thường | Tốn công tính toán hơn |

- *Velocity* (như bạn đã thấy ở bài Agile Estimation) là con số lịch sử. 
- *Capacity* là khả năng thực tế **của sprint hiện tại**.

##### Cách tính capacity

- Với mỗi người, bắt đầu từ tổng thời gian rồi **trừ đi** những thứ không dành cho việc làm ra sản phẩm:
	- Ngày nghỉ phép, ngày lễ.
	- Các cuộc họp (họp hằng ngày, họp kế hoạch, họp đánh giá, họp nhìn lại).
	- Overhead khác: hỗ trợ khách hàng, sửa lỗi cũ, việc hành chính.
- Cộng kết quả của cả đội để có capacity của sprint, rồi chỉ kéo vào sprint lượng story vừa với capacity đó.

##### Vì sao tránh burnout?

- Nếu cứ kéo việc theo velocity trung bình trong sprint ít người, đội phải làm thêm giờ để bù.
- Làm quá sức lặp lại dẫn đến kiệt sức và chất lượng giảm.
- Tính theo capacity giúp **cam kết thực tế, bền vững**.
- Ước lượng giờ vẫn có sai số => Capacity là cách cân nhắc thực tế hơn, không phải cam kết tuyệt đối.

#### Weighted Shortest Job First (WSJF)

- WSJF là phương pháp ưu tiên của khung **SAFe** (Scaled Agile Framework).
- Nguyên tắc: **việc nào mang lại nhiều giá trị mà tốn ít thời gian làm thì làm trước.**

> **WSJF = Cost of Delay ÷ Job Size** (kích thước hoặc thời gian thực hiện)

- Cost of Delay: **thiệt hại (hoặc giá trị bị mất) mỗi khi trì hoãn việc đó thêm một khoảng thời gian**. 
	- Trong SAFe, nó thường được ước lượng từ ba thành phần cộng lại:

| Thành phần | Câu hỏi |
|---|---|
| **User-Business Value** | Việc này có giá trị bao nhiêu cho người dùng và doanh nghiệp? |
| **Time Criticality** | Trì hoãn thì giá trị giảm nhanh không? Có hạn chót cố định không? |
| **Risk Reduction / Opportunity Enablement** | Việc này có giảm rủi ro hoặc mở ra cơ hội khác không? |

- Các thành phần thường được chấm bằng điểm tương đối (hay dùng dãy Fibonacci như Planning Poker), so sánh giữa các việc với nhau.

##### Vì sao hiệu quả?

- Tránh bẫy **"chọn việc to nhất vì nghe quan trọng nhất"**.
- Đưa **yếu tố thời gian** vào quyết định, thứ mà các cách xếp hạng cảm tính hay bỏ sót.
- Tối ưu **hiệu quả kinh tế** của cả danh sách việc.

##### Lưu ý

- Con số đầu vào là ước lượng tương đối và mang tính chủ quan. 
- Vì vậy cả đội nên cùng chấm (giống Planning Poker) và xem kết quả như cơ sở thảo luận, không phải đáp án tuyệt đối.

#### 3. Mô hình Kano

##### Ý tưởng

- Mô hình Kano phân loại tính năng theo **cảm xúc của người dùng** khi có hoặc không có tính năng đó. 
	- Không phải mọi tính năng làm khách hàng vui theo cùng một cách.

| Nhóm | Ý nghĩa | Khi có | Khi thiếu | Ví dụ (ứng dụng đặt đồ ăn) |
|---|---|---|---|---|
| **Basic / Threshold** (cơ bản) | Bắt buộc phải có, khách coi là hiển nhiên | Không ai khen | **Rất bất mãn** | Đặt được món và thanh toán được |
| **Performance** (hiệu năng) | Càng nhiều, càng tốt | Càng hài lòng | Càng bất mãn | Giao càng nhanh, phí càng thấp thì càng thích |
| **Excitement / Delighters** (gây bất ngờ) | Khách không mong đợi trước | **Rất thích thú** | Không ai phàn nàn | Tặng món tráng miệng bất ngờ kèm đơn |

- **Nhóm Basic:** làm trước hết, vì thiếu thì sản phẩm thất bại. Nhưng làm tốt cũng không tạo lợi thế lớn.
- **Nhóm Performance:** đầu tư theo mức cạnh tranh và nguồn lực.
- **Nhóm Excitement:** thêm vào để tạo khác biệt, sau khi nền tảng đã ổn.

- Theo thời gian, tính năng gây bất ngờ **dần trở thành kỳ vọng cơ bản**. Ví dụ, theo dõi đơn hàng thời gian thực từng là điều mới lạ và nay nhiều người coi là bình thường.
- Phân loại phụ thuộc vào **nhóm khách hàng**, và thường được xác định qua khảo sát. Trong mô hình Kano gốc còn có các nhóm khác (như indifferent, reverse), nhưng bài này chỉ nêu ba nhóm chính.

#### Bảng tổng hợp vai trò

| Kỹ thuật | Trả lời câu hỏi | Đầu vào chính | Đầu ra |
|---|---|---|---|
| **Capacity-driven** | Sprint này làm được bao nhiêu? | Giờ làm thực tế của từng người | Lượng story phù hợp với sprint |
| **WSJF** | Làm việc nào trước? | Cost of Delay và kích thước việc | Thứ tự ưu tiên theo hiệu quả kinh tế |
| **Kano** | Tính năng nào tạo giá trị cho người dùng? | Cảm xúc và kỳ vọng của khách hàng | Phân loại tính năng thành 3 nhóm |

## Additional

### Khi nào PM chỉ làm việc với PO, khi nào cần thêm Stakeholder?
 
#### Nguyên tắc nền
 
- **PO là đầu mối duy nhất về backlog.** PO đại diện tiếng nói của khách hàng và các stakeholder, và chịu trách nhiệm về thứ tự ưu tiên.
- **Stakeholder tham gia khi PO không thể hoặc không nên quyết một mình**, tức là khi quyết định vượt quá thẩm quyền của PO hoặc ảnh hưởng đến nhiều bên.
Đây là nguyên tắc để chọn đáp án thi và hình dung thực tế. Cách phân vai cụ thể còn tùy tổ chức và giáo trình.
 
#### 1. Estimation (ước lượng): Chỉ có PO và Development Team (Stakeholder gần như không tham gia)
 
| Hoạt động | Ai làm | Vai trò của PO | Vai trò của PM |
|---|---|---|---|
| **Planning Poker, Story Point** | **Đội phát triển** (người trực tiếp làm việc) | Trình bày story, trả lời câu hỏi làm rõ | Điều phối, giữ buổi họp đúng hướng |
| **Capacity-driven planning** | Đội tự tính giờ làm thực tế | Biết capacity để xếp việc vừa sức | Hỗ trợ tổng hợp ngày nghỉ, họp, overhead |
 
Lý do: ước lượng cần người **hiểu rõ việc làm**, nên không phải stakeholder hay PO ước lượng thay đội. Stakeholder chỉ liên quan gián tiếp qua yêu cầu, không qua con số.
 
#### 2. Prioritization (ưu tiên hóa)
 
##### PM chỉ cần làm việc với PO khi
 
- Cần **sắp xếp lại thứ tự** trong phạm vi mục tiêu đã thống nhất (như câu website vừa rồi).
- Ưu tiên đã có cơ sở rõ ràng (backlog đã phân loại 40% / 60%).
- Thay đổi **nằm trong thẩm quyền của PO** và không đổi ngân sách, mục tiêu hay cam kết với bên thứ ba.
- **Thời gian gấp**, cần quyết nhanh.
- Việc điều chỉnh thường ngày giữa các sprint, như chỉnh backlog sau buổi đánh giá.
##### Cần thêm stakeholder khi: Có mâu thuẫn, có thay đổi lớn về Baseline
 
| Tình huống | Vì sao PO không quyết một mình |
|---|---|
| **Các bên có ưu tiên mâu thuẫn** (sponsor muốn tiết kiệm, bộ phận vận hành muốn chất lượng) | PO không nên chọn phe, cần các bên cùng tìm giải pháp |
| **Thay đổi ảnh hưởng ngân sách, mục tiêu hoặc cam kết lớn** | Vượt thẩm quyền của PO, cần sponsor hoặc khách hàng đồng ý |
| **Cắt phạm vi có thể gây phản ứng mạnh** | Cần sự đồng thuận để tránh khiếu nại về sau |
| **Không rõ tính năng nào là cốt lõi** | Cần dữ liệu từ người dùng thật, ví dụ khảo sát để phân loại theo **mô hình Kano** |
| **Chấm Cost of Delay trong WSJF** | Giá trị kinh doanh, tính cấp bách, giảm rủi ro thường cần thông tin từ phía kinh doanh |
| **PO và client không thống nhất được** | Cần một diễn đàn rộng hơn để quyết, ví dụ workshop như đáp án C |
