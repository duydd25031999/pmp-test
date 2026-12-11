## Question 2

> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) the number of errors encountered in the software code was steadily increasing
> `why_best`: Examine the quality metrics

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| Dự án còn **một tháng** là xong, tổ chức dạng **matrix** | Áp lực deadline lớn, nhưng chưa có quyết định nào về deadline |
| Số lỗi trong code **tăng đều** | Đây là một **xu hướng**, là tín hiệu cần được kiểm tra |
| Team lead nói "**bình thường** khi chạy theo tiến độ" | Đây chỉ là **ý kiến**, chưa phải dữ liệu |
| PM **lo ngại** | PM cần **bằng chứng** để biết lo ngại có đúng không |

**Câu hỏi thực chất là:** *khi thấy lỗi tăng dần mà team nói "bình thường", PM làm gì đầu tiên để biết có thật sự có vấn đề chất lượng không?*

### Câu trả lời đúng: C. Xem xét các quality metrics để xác định dự án có đang đáp ứng quality requirements đã được ghi trong tài liệu hay không

> C đúng vì nó là bước **kiểm tra bằng số liệu trước khi hành động**.

1. **Lời "bình thường" chỉ là ý kiến.** Team đang muốn đi tiếp để kịp hạn nên họ có động cơ nói vậy. PM không nên chấp nhận hay bác bỏ khi chưa có số liệu.
2. **Quality metrics và quality requirements đã có sẵn.** Chúng nằm trong Quality Management Plan. Đối chiếu số lỗi hiện tại với ngưỡng chấp nhận được là việc của quy trình kiểm soát chất lượng (Control Quality). Kết quả trả lời thẳng câu hỏi "lỗi tăng này có vượt ngưỡng không?".
3. **Kết quả quyết định bước tiếp theo.** Nếu số lỗi vẫn trong ngưỡng, team có thể đi tiếp và PM theo dõi xu hướng. Nếu vượt ngưỡng, PM mới tìm nguyên nhân gốc rồi mới cần đến change request.

### Câu trả lời của tôi: D. Nộp change request qua quy trình kiểm soát thay đổi để kéo dài deadline, cho thêm thời gian phát triển

D hấp dẫn vì nghe có quy trình (change control) và có vẻ giải quyết áp lực deadline. Nhưng D sai vì:

- **Kết luận trước khi có dữ liệu.** PM chưa biết số lỗi có vượt yêu cầu chất lượng hay không, đã xin dời deadline. Nếu số lỗi vẫn trong ngưỡng thì change request này là không cần thiết.
- **Thêm thời gian chưa chắc làm lỗi giảm.** Đề không cho biết lỗi tăng vì thiếu thời gian hay vì lý do khác (quy trình test, kỹ năng, yêu cầu mơ hồ). Chưa tìm nguyên nhân thì thêm thời gian có thể chỉ kéo dài vấn đề.
- **Sai thứ tự.** Change request là bước **sau** khi đã phân tích và có đề xuất. Đề hỏi hành động **đầu tiên**, không phải hành động cuối cùng.

A (sửa WBS và kéo dài tiến độ) sai cùng lý do với D. B (cho team đi tiếp và ghi rủi ro "đã giảm thiểu") sai vì chưa làm gì để giảm thiểu, chỉ gán nhãn.

Điểm khác biệt chính giữa C và D: **C hỏi "có thật sự có vấn đề không?", còn D đã mặc định "có vấn đề" và xin thêm thời gian.**

## Question 8 (Repeated)

> `trap_type`:
> - (R3) Không nắm rõ kiến thức của Tag
> - (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - A) work-in-progress limit
> `why_best`: Create a performance metric

> **Lượt 2:** chọn lại đúng đáp án sai cũ (A). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| Dự án chạy theo **Kanban** | Công cụ có sẵn: **bảng Kanban**, WIP limit, các buổi họp phản hồi định kỳ |
| PM muốn **đánh giá các trở ngại** (*roadblocks*) khiến task không hoàn thành được | Cần biết **việc nào đang kẹt** và **vì sao kẹt** |
| Sắp đến một **milestone lớn** | Cần câu trả lời **nhanh**, dùng ngay được |

**Câu hỏi thực chất là:** *trong Kanban, muốn biết những gì đang cản trở team hoàn thành công việc thì tìm ở đâu, hỏi ai?*

### Câu trả lời đúng: C. Cùng team xem xét các việc đang bị chặn (blocked items) trong buổi họp điều phối hằng ngày

C đúng vì khớp với file kiến thức:

1. **Bảng Kanban đã cho thấy sẵn việc nào đang kẹt.** File kiến thức nêu nguyên tắc *"làm cho công việc vô hình trở nên hữu hình"*. Bảng là một **Information Radiator** giúp *"phát hiện nhanh việc kẹt, việc quá tải, ai đang rảnh"*. Các thẻ bị đánh dấu **blocked** chính là danh sách trở ngại PM đang cần, không phải tạo thêm công cụ gì.
2. **Họp hằng ngày là "vòng phản hồi" của Kanban.** Thực hành cốt lõi số 5 trong file kiến thức là **Implement Feedback Loops**: *"họp, review định kỳ"*. Buổi họp điều phối hằng ngày là nơi tự nhiên để cả team nhìn vào các thẻ bị chặn và nói rõ **vì sao** chúng kẹt.
3. **Team là người hiểu rõ nhất vì sao việc bị kẹt.** Bảng chỉ cho biết **thẻ nào** đang kẹt, còn **nguyên nhân** (đợi phản hồi khách hàng, thiếu môi trường test, phụ thuộc team khác...) thì phải hỏi chính người đang làm. Thực hành số 6 trong file kiến thức là **Improve Collaboratively**: cải tiến **cùng nhau**.
4. **Đúng tinh thần "Manage Flow" và "Stop Starting, Start Finishing".** File kiến thức nói Kanban là **công cụ chẩn đoán** để tìm điểm nghẽn. Trước một milestone lớn, việc quan trọng nhất là **gỡ các thẻ đang kẹt** để chúng chảy sang "Done", không phải mở thêm việc mới. Xem blocked items hằng ngày giúp team gỡ trở ngại ngay khi chúng xuất hiện.

### Câu trả lời của tôi: A. Tạo một chỉ số hiệu suất dựa trên WIP limit

A hấp dẫn vì **WIP limit** là khái niệm đặc trưng của Kanban, và file kiến thức cũng nói WIP limit giúp *"tìm ra điểm nghẽn của hệ thống"*. Nhưng A sai vì:

- **WIP limit là giới hạn, không phải chỉ số đo lường.** Theo file kiến thức, WIP limit là **"chốt chặn"**: số thẻ tối đa của mỗi cột, dùng để buộc team *"dọn việc cũ trước"*. Nó là một **quy tắc điều khiển dòng chảy**, không phải thước đo hiệu suất. Muốn đo dòng chảy thì Kanban dùng các chỉ số khác như **Cycle Time, Lead Time, CFD** (xem file Agile Metrics).
- **Chỉ số cho biết "ở đâu", không cho biết "vì sao".** Kể cả khi cột chạm WIP limit và lộ ra điểm nghẽn, PM vẫn chỉ biết **cột nào** đang tắc. Đề hỏi về **trở ngại** khiến task không xong, tức là **nguyên nhân**. Nguyên nhân chỉ có được khi nói chuyện với team.
- **Tạo công cụ mới trong khi đã có sẵn công cụ phù hợp.** Bảng Kanban đã hiển thị các thẻ bị chặn, và team đã có buổi họp hằng ngày. Ngồi thiết kế một chỉ số mới tốn thời gian, trong khi milestone đang đến gần.
- **PM tự làm một mình, thiếu sự tham gia của team.** A là việc PM tự thiết kế chỉ số. Kanban đề cao việc **đội tự quản lý** và **cải tiến cùng nhau**, nên cách hiệu quả hơn là cùng team nhìn vào bảng.

Điểm khác biệt chính giữa C và A là: **C dùng ngay bảng Kanban và buổi họp hằng ngày để cùng team tìm ra việc nào đang kẹt và vì sao, còn A dùng sai WIP limit như một chỉ số và vẫn không trả lời được vì sao task bị kẹt.**

## Question 16 (Repeated)

> `trap_type`:
> - (R2) Không hiểu câu hỏi
> - (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Question) effective in the very near term
> `why_best`: update the risk register

> **Lượt 2:** chọn lại đúng đáp án sai cũ (C). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| Sản phẩm radar đã sửa xong, **sắp giao** cho khách hàng mới | Thời gian rất gấp, mọi thay đổi phải làm **trước khi giao** |
| Cơ quan quản lý **đã ban hành** quy định chứng nhận mới, **có hiệu lực rất sớm** | Đây là **sự thật đã xảy ra**, không còn là khả năng "có thể xảy ra" |
| Khách hàng yêu cầu thiết bị phải **đáp ứng mọi quy định** và **an toàn** | Yêu cầu tuân thủ **không thương lượng được** |
| Khách hàng đòi **hoàn tiền** nếu thiết bị không tuân thủ | Hậu quả rất rõ ràng nếu giao hàng không đạt chuẩn |

**Câu hỏi thực chất là:** *khi một thay đổi **bắt buộc theo luật** đã chắc chắn xảy ra và sắp đến hạn giao hàng, PM xử lý thế nào?*

### Câu trả lời đúng: B. Nộp một Change Request chính thức để đưa các yêu cầu quy định mới vào kế hoạch dự án đã duyệt trước khi giao hàng

B đúng vì khớp với file kiến thức:

1. **Đây là CR loại "Bắt buộc pháp lý" (Mandatory).** File kiến thức phân loại CR theo trục *Tự chọn ↔ Bắt buộc pháp lý*, trong đó loại bắt buộc là *"các thay đổi do luật pháp, quy định an toàn... hoặc tiêu chuẩn tuân thủ (Compliance) bắt buộc"*. Quy định chứng nhận radar mới đúng là loại này. Giống ví dụ bình chữa cháy CO2 ở Nhạc hội: *"Dù muốn hay không, Hội đồng CCB bắt buộc phải phê duyệt CR này"*.
2. **Thay đổi đến từ bên ngoài, gián tiếp, nhưng vẫn phải đi qua CR.** File kiến thức nhấn mạnh: *"PM giỏi không phân biệt đối xử nguồn gốc CR, mà đưa TẤT CẢ vào quy trình kiểm soát thay đổi tích hợp (ICC)"*. Thay đổi do cơ quan quản lý gây ra vẫn phải được ghi thành CR chính thức bằng văn bản.
3. **Thay đổi này đụng đến kế hoạch đã duyệt.** File kiến thức ghi: *"Tất cả các yêu cầu thay đổi tác động đến baselines... bắt buộc phải đi qua quy trình kiểm soát thay đổi tích hợp (ICC)"*. Đáp ứng chứng nhận mới có thể phải sửa thiết kế, thêm kiểm thử, thêm chi phí, lùi ngày giao. Vì vậy phải dùng CR để **cập nhật** (*Updates*) kế hoạch, phạm vi, tiến độ và chi phí.
4. **Phân tích tác động đã nằm sẵn trong CR.** Theo cấu trúc CR trong file kiến thức, mỗi CR bắt buộc có **Bản Phân tích Tác động Tích hợp** (chi phí, tiến độ, phạm vi và chất lượng, rủi ro). Nên khi chọn B, PM **vẫn phân tích** quy định mới, chỉ là làm ngay trong CR để CCB có đủ con số mà ra quyết định.
5. **"Before delivery" giải quyết đúng nỗi lo của khách hàng.** Khách hàng muốn nhận hàng đã tuân thủ. B đưa yêu cầu mới vào kế hoạch **trước khi giao**, nên tránh được việc giao hàng không đạt chuẩn rồi phải hoàn tiền.

### Câu trả lời của tôi: C. Cùng team compliance phân tích quy định mới, cập nhật Risk Register và khởi động quy trình kiểm soát thay đổi

C là đáp án **rất dễ nhầm**, vì nó có vẻ đúng với nguyên tắc trong file kiến thức: *"Có nên tạo change request ngay khi có thay đổi mới? KHÔNG: Đánh giá / thu thập thông tin ➔ rồi mới hành động / nộp CR"*. Nhưng C vẫn kém B vì:

- **Quy định mới không còn là rủi ro, nó đã là sự thật.** Rủi ro là sự kiện **chưa chắc chắn**, có thể xảy ra hoặc không. Ở đây cơ quan quản lý **đã ban hành** quy định và nó **sắp có hiệu lực**. Đưa vào **Risk Register** là xếp sai chỗ. Nếu cần ghi nhận thì đây là một **issue** hoặc một **yêu cầu mới**, và thứ cần làm là thay đổi kế hoạch, không phải theo dõi khả năng xảy ra.
- **Nguyên tắc "đánh giá trước" dùng khi chưa rõ có cần thay đổi hay không.** Nguyên tắc đó nhằm tránh việc vội vàng nộp CR khi thông tin chưa đủ. Nhưng ở đây mọi thứ **đã rõ**: quy định đã ban hành, là **bắt buộc**, khách hàng yêu cầu tuân thủ. Câu hỏi không còn là *"có cần thay đổi không?"* mà là *"thay đổi thế nào, tốn bao nhiêu?"*, và đó chính là phần phân tích tác động nằm **bên trong** CR.
- **C đi vòng, trong khi thời gian rất gấp.** C phân tích riêng, rồi cập nhật Risk Register, rồi mới *"khởi động"* quy trình thay đổi. Sản phẩm thì **sắp giao**, quy định thì **sắp có hiệu lực**. B đi thẳng vào hành động cần thiết là CR chính thức, có kèm phân tích tác động.
- **C không nhắc đến mốc "trước khi giao hàng".** Điều khách hàng quan tâm nhất là hàng nhận được phải tuân thủ. C chỉ nói "initiate the change control process", không cam kết thay đổi phải được đưa vào kế hoạch kịp trước khi giao.

> 💡 **Cách phân biệt nhanh:** Thông tin còn **mơ hồ, chưa chắc** ➔ đánh giá trước, có thể cập nhật Risk Register. Thay đổi **đã chắc chắn và bắt buộc** (luật đã ban hành, khách hàng đã yêu cầu) ➔ nộp CR chính thức ngay, phần phân tích nằm trong CR.

Điểm khác biệt chính giữa B và C là: **C coi quy định mới như một rủi ro cần theo dõi, còn B coi nó là một thay đổi bắt buộc đã chắc chắn, cần đưa vào kế hoạch ngay trước khi giao hàng.**

## Question 22 (Repeated)

> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) work will be delivered every two weeks, so no time sheets are required
> `why_best`: from biweekly to weekly

> **Lượt 2:** chọn lại đúng đáp án sai cũ (D). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| Dự án **hybrid**, hợp đồng **cố định thời gian và cố định giá** (*fixed price*) | Giá đã chốt với khách hàng. Nếu chi phí thực tế vượt, **bên làm dự án tự chịu lỗ** *(Kiến thức PMP chung)* ➔ theo dõi chi phí là việc sống còn |
| Team **không chịu nộp time sheet** | Vấn đề về **hành vi và nhận thức**, không phải về công cụ |
| Team giải thích: *"Cứ 2 tuần là giao sản phẩm, nên không cần time sheet"* | Team **hiểu sai mục đích** của time sheet: họ nghĩ nó dùng để chứng minh tiến độ, trong khi sản phẩm giao định kỳ đã chứng minh điều đó |
| PM cần time sheet để **đánh giá chi phí** | Mục đích thật của time sheet là **đo chi phí**, team chưa được biết điều này |

**Câu hỏi thực chất là:** *team phản đối vì không hiểu lý do. PM không có quyền "ra lệnh" hiệu quả, vậy làm sao để team tự giác hợp tác?*

### Câu trả lời đúng: C. Giải thích tác động của việc không nộp time sheet lên việc đánh giá chi phí của dự án

C đúng vì khớp với file kiến thức:

1. **Gây ảnh hưởng mà không cần quyền lực vị trí.** File kiến thức nêu PM cần *"gây ảnh hưởng mà không cần dùng đến quyền lực vị trí"*. Ép buộc chỉ khiến team nộp cho có. Giải thích để team **hiểu và đồng ý** mới tạo ra sự hợp tác thật sự và lâu dài.
2. **Đào sâu lý do thực sự (Interest-based Negotiation).** File kiến thức hướng dẫn PM *"không sa lầy vào việc bảo vệ lập trường đúng/sai"*, mà *"chủ động đào sâu lý do thực sự bên dưới"*. Lý do thực sự ở đây là: team nghĩ time sheet chỉ để theo dõi tiến độ, nên thấy thừa. Khi PM giải thích time sheet dùng để **đánh giá chi phí**, và với hợp đồng giá cố định, vượt chi phí nghĩa là công ty bị lỗ, lý do phản đối của team sẽ không còn.
3. **Thuyết phục bằng dữ liệu và tác động cụ thể.** Theo công cụ **MVS** trong file kiến thức, nhóm thiên về logic (🟢 Green) được thuyết phục bằng *"con số, bằng chứng thực tế, phân tích rủi ro"*. Team kỹ thuật thường thuộc nhóm này. Giải thích **tác động** (không có time sheet thì không biết dự án đang lời hay lỗ) là cách thuyết phục đúng.
4. **Hiểu "văn hóa đa tầng" trong dự án hybrid.** File kiến thức ghi văn hóa còn là *"văn hóa phòng ban"*. Team làm theo kiểu Agile coi trọng sản phẩm chạy được hơn giấy tờ, còn phần quản lý chi phí lại theo kiểu predictive. PM cần làm **cầu nối** giữa hai văn hóa này bằng cách giải thích, không phải bằng cách áp đặt.

### Câu trả lời của tôi: D. Đổi tần suất nộp time sheet từ 2 tuần một lần sang hằng tuần

D hấp dẫn vì nó **cụ thể, dễ làm**, và nghe như một cách "siết chặt" để team phải nộp thường xuyên hơn. Nhưng D sai vì:

- **D không chạm vào nguyên nhân gốc.** Team không nộp vì **không hiểu tại sao phải nộp**, không phải vì lịch nộp sai. Đổi lịch mà team vẫn không hiểu thì team vẫn không nộp, chỉ là bây giờ "không nộp" thường xuyên hơn.
- **D làm tăng gánh nặng thủ tục, khiến team càng phản đối.** Ví dụ trong file kiến thức mô tả đúng hậu quả này: khi *"kiểm tra quá chặt những thứ không cần thiết"*, các thành viên *"kiệt sức, than phiền và performance giảm sút"*, và sinh ra tâm lý *"làm đúng quy trình chỉ để bảo vệ bản thân"* thay vì hợp tác thật lòng. Với một team đã coi time sheet là thừa, nộp gấp đôi càng làm họ khó chịu hơn.
- **D là dùng quyền lực áp đặt, không phải gây ảnh hưởng.** PM thay đổi quy định một cách đơn phương mà không giải thích. Điều này đi ngược với tinh thần *"đàm phán cùng thắng"* và làm mất **an toàn tâm lý** trong team.
- **D có thể làm dữ liệu kém chính xác hơn.** Team bị ép nộp thường xuyên mà không hiểu mục đích dễ điền đại cho xong. Dữ liệu chi phí sai còn nguy hiểm hơn không có dữ liệu.

Điểm khác biệt chính giữa C và D là: **C giúp team hiểu "vì sao" nên họ tự giác nộp, còn D chỉ thay đổi "khi nào" phải nộp mà không giải quyết việc team không thấy lý do để nộp.**

## Question 23 (Repeated)

> `trap_type`: (R1) Không hiểu các lựa chọn
> `key_phrase`: (Answer - D) redefine MVP scope and adjust the release plan to launch earlier
> `why_best`: defer noncritical features

> **Lượt 2:** chọn lại đúng đáp án sai cũ (B). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

- Team đang làm **MVP** (minimum viable product, sản phẩm khả dụng tối thiểu) cho một sản phẩm mới, đã xong **3 trên 6 vòng lặp** theo kế hoạch.
- Khách hàng báo: đối thủ sẽ tung sản phẩm tương tự **trong quý tới**, tức là có thể ra thị trường trước.

### Câu trả lời đúng: D. Cùng stakeholder định nghĩa lại phạm vi MVP và điều chỉnh kế hoạch phát hành để ra mắt sớm hơn

> D đúng vì nó giải quyết **thẳng vào vấn đề thời gian**: thu nhỏ MVP lại và **đổi ngày phát hành** cho sớm hơn.

1. **Agile cho phép phát hành sớm.**  mỗi chu kỳ đều tạo ra **Usable Increment**: sản phẩm chạy được, đạt Definition of Done, có thể **phát hành ngay** mà không cần đợi cuối dự án. Sau 3 vòng lặp, team đã có một sản phẩm dùng được để làm nền.
2. **Skateboard-to-Car.** mỗi lần giao là một **sản phẩm tối giản nhưng dùng được**. Không cần đợi đủ 6 vòng để có "ô tô". 
	- Có thể tung ra "xe đạp" trước để chiếm thị trường, rồi tiếp tục nâng cấp lên "xe máy", "ô tô" ở các bản sau.
3. **Thu giá trị sớm.** Agile **thu giá trị dần dần từ sớm**. 
	- Ra mắt trước đối thủ giúp có khách hàng, có phản hồi thật và giữ lợi thế cạnh tranh.
4. **Cùng stakeholder quyết định.** Đổi phạm vi MVP và ngày ra mắt là quyết định lớn, ảnh hưởng đến nhiều bên (khách hàng, kinh doanh, marketing...). D làm việc với **stakeholder**, không chỉ một người.

### Câu trả lời của tôi: B. Gặp khách hàng xem lại thứ tự ưu tiên backlog và hoãn các tính năng không quan trọng

> B là cách làm agile rất hợp lý, nhưng chưa phải đáp án tốt nhất vì ba lý do:

- **Chưa đổi ngày ra mắt.** Hoãn tính năng không quan trọng giúp team tập trung, nhưng nếu **kế hoạch phát hành vẫn giữ nguyên** (đủ 6 vòng mới ra mắt) thì sản phẩm vẫn ra thị trường sau đối thủ. Vấn đề của đề là **thời điểm**, không chỉ là thứ tự công việc.
- **Chỉ làm việc với khách hàng.** Định nghĩa lại MVP và lịch ra mắt cần nhiều stakeholder cùng quyết định. B chỉ gặp một bên.
- **Là một phần của D.** Sắp xếp lại backlog và hoãn tính năng phụ là **bước nằm trong** việc định nghĩa lại phạm vi MVP. D bao gồm việc đó và thêm bước quyết định là **điều chỉnh release plan để ra mắt sớm hơn**.

## Question 25 (Repeated)

> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) stakeholders voice concerns about associated project risks and uncertainty
> `why_best`: lowest overall risk exposure

> **Lượt 2:** chọn lại đúng đáp án sai cũ (C). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

- Tổ chức có nhiều ý tưởng đổi mới nhưng **không đủ nguồn lực để làm hết**, nên phải chọn cái nào ưu tiên trong danh mục (portfolio).
- Sponsor muốn chọn theo **giá trị dài hạn**. Các stakeholder thì lo về **rủi ro và sự bất định**.
- PM phải dẫn nhóm đến một quyết định **cân bằng** giữa hai mối quan tâm này.
- Từ khóa của đề: **"long-term value"** và **"balanced decision"**.

### Câu trả lời đúng: D. Tổ chức buổi ý tưởng có cấu trúc với stakeholder để xác định và định nghĩa các thành phần giá trị của từng sáng kiến

> D đúng vì muốn so sánh các sáng kiến một cách cân bằng, trước hết cả nhóm phải **cùng hiểu "giá trị" của từng sáng kiến gồm những gì**.

1. **Giá trị gồm nhiều thành phần.** Business Value gồm cả **hữu hình** (doanh thu, lợi nhuận) và **vô hình** (uy tín, lợi thế cạnh tranh, sự hài lòng khách hàng). Sáng kiến đổi mới thường có nhiều giá trị vô hình mà con số tài chính không bắt được.
2. **Xác định giá trị cùng stakeholder là bước đầu.** Khi mỗi người hiểu "giá trị" một kiểu thì không thể so sánh công bằng. Buổi làm việc có cấu trúc giúp thống nhất **giá trị là gì** và **đo thế nào**.
3. **Giải quyết đúng điều sponsor yêu cầu** (giá trị dài hạn) và **kéo stakeholder vào** nên mối lo về rủi ro cũng được nêu ra ngay trong quá trình, thay vì bị gạt đi.
4. **Là nền cho các bước sau.** Khi đã rõ các thành phần giá trị, mới áp dụng được các chỉ số chọn dự án như NPV, IRR, BCR và đặt chúng cạnh phân tích rủi ro.

- Nguyên tắc **Value** (tập trung lợi ích thực tế), **Stakeholders** (chủ động tương tác với người bị ảnh hưởng), và câu "Portfolio = chọn đúng việc".
- Lưu ý: Cách làm "tổ chức buổi làm việc có cấu trúc để xác định thành phần giá trị" là kiến thức PMP chung, không có trực tiếp trong file.

### Câu trả lời của tôi: C. Phân tích rủi ro danh mục chi tiết rồi đề xuất sáng kiến có mức rủi ro thấp nhất

> Phân tích rủi ro là việc cần làm, nhưng C không phải đáp án tốt nhất vì ba lý do:

- **Chỉ nhìn một mặt.** Đề yêu cầu quyết định **cân bằng** giữa giá trị và rủi ro. C chọn theo "rủi ro thấp nhất", tức là bỏ qua yếu tố sponsor nhấn mạnh là **giá trị dài hạn**.
- **Rủi ro thấp thường đi với giá trị thấp.** Sáng kiến đổi mới tự nhiên có bất định cao. Chọn cái an toàn nhất có thể bỏ lỡ cái giá trị nhất, đó chính là **chi phí cơ hội** (giá trị của phương án tốt nhất tiếp theo bị bỏ qua, xem mục 4.1 trong file business value).
- **Sai thứ tự.** Rủi ro là điều đe dọa **giá trị**. Nếu chưa xác định giá trị là gì thì chưa biết rủi ro nào đáng lo và đáng đánh đổi. C đặt phân tích rủi ro lên trước khi định nghĩa giá trị.
- Ngoài ra C để PM tự phân tích rồi đề xuất, trong khi stakeholder đang cần được lắng nghe. D khiến quyết định có sự đồng thuận hơn.

## Question 26

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - D) Meet with the client and the vendor
> `why_best`: formally verified against all contractual obligations

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| Vendor gửi **hóa đơn cuối** lúc đóng dự án | Đang ở **Close Procurements**: thanh toán cuối chỉ đến sau khi nghiệm thu |
| Client từ chối trả vì còn **lỗi chưa giải quyết** | Có nghi ngờ về chất lượng deliverable |
| Sponsor muốn **trả ngay** để đóng sổ | Áp lực từ cấp trên |
| Procurement nhắc **tuân thủ yêu cầu phải xác minh mọi deliverable** | Quy trình đã nói rõ phải làm gì |
| Vendor dọa **arbitration** nếu trả chậm | Áp lực từ phía vendor, nhưng không đổi quy trình |

**Câu hỏi thực chất là:** *khi nghiệm thu chưa xong mà ai cũng thúc trả tiền, PM dựa vào đâu để quyết định thanh toán?*

### Câu trả lời đúng: A. Giữ lại khoản thanh toán cho đến khi các deliverable được xác minh chính thức theo mọi nghĩa vụ trong hợp đồng

> A đúng vì nó lấy **hợp đồng** làm căn cứ, không lấy áp lực của sponsor, client hay vendor.

1. **Thanh toán gắn với nghiệm thu.** Hợp đồng quy định deliverable phải đạt tiêu chí nghiệm thu thì mới thanh toán. Chưa xác minh thì chưa đủ điều kiện trả.
2. **"Xác minh chính thức" là việc có quy trình.** Kiểm tra, kiểm toán (inspection, audit) deliverable theo điều khoản hợp đồng, ghi lại kết quả. Kết quả này cũng là bằng chứng nếu vendor đưa vụ việc ra arbitration.
3. **Xử lý được cả ba áp lực.** Sponsor thấy có đường đi rõ ràng đến thanh toán. Client được bảo vệ khỏi việc trả tiền cho hàng lỗi. Vendor có căn cứ rõ ràng để biết vì sao chưa được trả và khi nào được trả.

### Câu trả lời của tôi: D. Họp với client và vendor để kiểm tra deliverable xem có lỗi không trước khi đồng ý thanh toán

D gần với A (cũng chưa trả tiền, cũng cần kiểm tra), nên rất dễ chọn. Nhưng D yếu hơn A vì:

- **Thiếu căn cứ hợp đồng.** D nói "kiểm tra lỗi", còn A nói "xác minh theo **mọi nghĩa vụ hợp đồng**". Đề nhấn mạnh yêu cầu tuân thủ (*compliance requires the verification of all deliverables*), nên đáp án phải nói đến chuẩn xác minh, không chỉ "xem có lỗi không".
- **Một cuộc họp ba bên là hình thức không chính thức.** Khi vendor đã dọa arbitration, kết quả xác minh cần được ghi nhận theo quy trình hợp đồng, không chỉ là cuộc trao đổi.
- **Từ khóa "meet" nghe hợp tác.** Hợp tác thường là hướng đúng ở nhiều đề, nhưng ở đề này nó lấn át nội dung chính: **quyết định phải đứng trên hợp đồng**.

Điểm khác biệt chính giữa A và D: **A là bước xác minh theo hợp đồng, D là một cuộc họp để bàn chuyện có lỗi hay không.**

## Question 27 (Repeated)

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - A) reprioritize the scope
> `why_best`: reprioritize the scope, as needed, to address cost concerns

> **Lượt 2:** chọn lại đúng đáp án sai cũ (A;C). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| **Client yêu cầu** xem xét công việc của nhà thầu phụ | Client là stakeholder có quyền lực, đang **quan tâm cao** và **muốn có câu trả lời** |
| PM so sánh chi phí thực tế với kế hoạch và ngân sách ban đầu, phát hiện **chênh lệch** | PM đã có **dữ liệu**: chi phí đang lệch so với baseline |
| Nhà thầu phụ **tính tiền nhiều hơn ước tính đáng kể** | Nguyên nhân **chưa rõ**: có thể do hóa đơn sai, do làm thêm việc ngoài phạm vi, hoặc do ước tính ban đầu thấp |

**Câu hỏi thực chất là:** *khi phát hiện chi phí lệch lớn và client đang theo dõi, PM cần làm 2 việc gì?* Đề yêu cầu chọn 2 đáp án: một việc về **xử lý số liệu**, một việc về **stakeholder**.

### Câu trả lời đúng: B và C: thông báo chênh lệch cho stakeholder để giữ minh bạch tài chính, đồng thời đánh giá tình hình tài chính và điều chỉnh kế hoạch

#### C (tôi đã chọn đúng): Đánh giá tình hình tài chính của dự án và điều chỉnh kế hoạch để phản ánh độ lệch

- Đây là bước **hiểu rõ vấn đề**: chênh lệch bao nhiêu, ảnh hưởng thế nào đến tổng ngân sách, có cần dùng dự phòng không, kế hoạch phía trước phải đổi gì.
- Phải có kết quả đánh giá thì PM mới có **thông tin chính xác** để báo cáo stakeholder (đáp án B) và để họ ra quyết định. Nếu việc điều chỉnh kế hoạch đụng đến baseline thì phải đi qua quy trình kiểm soát thay đổi.

#### B (tôi bỏ sót): Thông báo chênh lệch cho stakeholder để giữ minh bạch tài chính

B đúng vì khớp với file kiến thức:

1. **Client là stakeholder "Definitive" theo Salience Model.** Phân loại stakeholder theo **Quyền lực, Tính cấp thiết, Tính chính đáng**.
	- Client có **quyền lực** (trả tiền, nghiệm thu), có **tính chính đáng** (theo hợp đồng), và đang có **tính cấp thiết** (chính họ yêu cầu xem xét). 
	- Có đủ cả 3 đặc điểm nên client là nhóm *"Definitive, nhóm quan trọng nhất"*. Người này đã hỏi thì PM phải trả lời.
2. **Client thuộc ô "Manage closely" trên lưới Power/Interest.** File kiến thức ghi stakeholder có **quyền lực cao, quan tâm cao** thì phải được **quản lý sát sao**. Client vừa có quyền vừa đang rất quan tâm đến chi phí nhà thầu phụ, nên không thể giữ thông tin này lại.
3. **Nhận thức của stakeholder chính là thực tế PM phải xử lý.** File kiến thức nhấn mạnh *"nhận thức chủ quan của một stakeholder có thể tạo ra lực cản chính trị dữ dội hoặc sự ủng hộ nhiệt tình"*. Nếu client tự phát hiện ra chênh lệch, hoặc biết qua người khác, họ sẽ nghĩ PM **che giấu**, và niềm tin bị mất. Nếu PM chủ động báo, client thấy PM **minh bạch và đáng tin**.
4. **Chủ động tốt hơn đối phó.** File kiến thức ghi: *"hãy hành động sớm, trước khi kỳ vọng phi thực tế hình thành và va chạm. Can thiệp sau khi xung đột nổ ra thường tốn công hơn nhiều"*. Báo sớm khi mới phát hiện chênh lệch dễ hơn nhiều so với giải thích khi chi phí đã vượt quá xa.
5. **Sự hài lòng của stakeholder là thước đo thành công.** File kiến thức coi đây là *"mục tiêu quản trị cốt lõi"*. Minh bạch về tài chính là nền tảng để giữ sự hài lòng đó, kể cả khi tin tức không tốt.

### Câu trả lời của tôi: A và C: đề nghị stakeholder sắp xếp lại ưu tiên phạm vi (A, sai) cùng với đánh giá tình hình tài chính (C, đúng)

#### A (tôi chọn sai): Đề nghị stakeholder sắp xếp lại ưu tiên phạm vi khi cần để giải quyết vấn đề chi phí

A hấp dẫn vì file kiến thức có nói *"Kỳ vọng phi thực tế được điều chỉnh tốt nhất qua việc tự cân nhắc đánh đổi"*. Mời stakeholder cùng quyết định đánh đổi nghe rất đúng tinh thần. Nhưng A sai vì:

- **Nhảy đến giải pháp khi chưa hiểu nguyên nhân.** Vấn đề là **nhà thầu phụ tính tiền nhiều hơn ước tính**. Có thể hóa đơn bị sai, tính trùng, hoặc nhà thầu phụ làm việc không có trong hợp đồng. Nếu vậy thì việc cần làm là **kiểm tra hóa đơn và hợp đồng** với nhà thầu phụ, không phải cắt phạm vi của dự án.
- **Bắt client trả giá cho lỗi của người khác.** Cắt hoặc sắp xếp lại phạm vi nghĩa là client **nhận ít giá trị hơn** để bù cho khoản tính tiền chưa rõ ràng của nhà thầu phụ. Client đang yêu cầu xem xét nhà thầu phụ, không phải muốn bị cắt bớt sản phẩm.
- **Stakeholder chỉ đánh đổi được khi có đủ thông tin.** Đúng là stakeholder nên tham gia quyết định đánh đổi, nhưng chỉ **sau khi** PM đã đánh giá (C) và báo cáo minh bạch (B). Chưa biết chênh lệch bao nhiêu, vì sao, ảnh hưởng thế nào thì stakeholder không có gì để cân nhắc.
- **A là bước sau, không phải bước bây giờ.** Nếu sau khi đánh giá, chi phí tăng là có thật và không thể thu hồi, lúc đó việc cùng stakeholder cân nhắc phạm vi mới hợp lý.

## Question 28

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - B) Develop and implement training programs ... compliance requirements
> `why_best`: Process the requirement through change control with impact analysis

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| Dự án **gần xong** thì cơ quan liên bang công bố **tiêu chuẩn tuân thủ mới** | Đây là thay đổi **bên ngoài** dự án, nằm ngoài baseline hiện tại |
| QA lead: phải cập nhật để tuân thủ | Đúng hướng, nhưng chưa có quyết định chính thức |
| Sponsor: chi phí và tiến độ bị tác động **nặng** | Chưa ai biết tác động thật là bao nhiêu |
| Client **không nghiệm thu** nếu thiếu tuân thủ | Tuân thủ là điều kiện bắt buộc |

**Câu hỏi thực chất là:** *khi có yêu cầu tuân thủ mới làm đổi baseline, bước tiếp theo của PM là gì?*

### Câu trả lời đúng: D. Đưa yêu cầu qua kiểm soát thay đổi, kèm phân tích tác động về chi phí, tiến độ và tuân thủ

> D đúng vì yêu cầu mới làm đổi phạm vi, nên phải đi qua **quy trình thay đổi**, và phân tích tác động là thứ mọi bên đang cần.

1. **Đây là thay đổi, nên xử lý bằng change control.** Mọi thay đổi baseline đều phải được đánh giá, duyệt hoặc từ chối chính thức, kể cả khi lý do là tuân thủ luật.
2. **Phân tích tác động trả lời tranh cãi giữa QA và sponsor.** QA nói "phải làm", sponsor nói "quá tốn". Số liệu về chi phí, tiến độ, mức độ tuân thủ giúp ra quyết định dựa trên dữ liệu thay vì tranh luận.
3. **Chỉ sau khi duyệt mới thay đổi kế hoạch và triển khai.** Client chỉ nghiệm thu khi đạt tuân thủ, nên kết quả cuối cùng sẽ phải là một baseline mới được duyệt.

### Câu trả lời của tôi: B. Xây dựng và triển khai chương trình đào tạo để nhân viên hiểu yêu cầu và thực hành tốt về tuân thủ

B hấp dẫn vì đề xoay quanh "tuân thủ" (*compliance*) và đào tạo nghe có trách nhiệm. Nhưng B sai vì:

- **Đào tạo không làm sản phẩm đạt tiêu chuẩn mới.** Vấn đề là sản phẩm hiện tại có thể không đạt tiêu chuẩn. Dạy nhân viên về tiêu chuẩn không sửa được thiết kế hay sản phẩm.
- **Bỏ qua kiểm soát thay đổi.** Đề cần quyết định về phạm vi, chi phí, tiến độ. Đào tạo không đụng đến ba thứ này.
- **Quá rộng và quá sớm.** Một chương trình đào tạo toàn diện là cam kết lớn khi chưa biết yêu cầu mới tác động cụ thể ra sao.

A (tự động hóa quy trình tuân thủ) sai cùng lý do với B: nó là giải pháp cho quản lý tuân thủ nói chung, không giải quyết yêu cầu cụ thể này. C (workaround tạm thời cho "iteration tiếp theo") sai vì đề không nói dự án chạy theo iteration, và workaround không phải đường tuân thủ chính thức.

Điểm khác biệt chính giữa B và D: **B làm cho người hiểu tiêu chuẩn, còn D đưa tiêu chuẩn vào kế hoạch dự án qua quy trình chính thức.**

## Question 30 (Repeated)

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - B) root cause analysis
> `why_best`: assign responsibility for the failure and reallocate resources

> **Lượt 2:** chọn lại đúng đáp án sai cũ (B). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| Stakeholder chính kết luận dự án phức tạp **không đạt mục tiêu** | Dự án đã kết thúc (hoặc gần kết thúc) và **thất bại** |
| PM phải **tìm ra lý do** thất bại | Mục tiêu là **hiểu vì sao**, để rút kinh nghiệm |
| Đề hỏi PM **làm gì tiếp theo** | Cần chọn cách tìm lý do **đúng tinh thần**, không chỉ đúng kỹ thuật |

**Câu hỏi thực chất là:** *khi dự án thất bại, PM nhìn lại theo cách nào để tìm ra sự thật và giúp các dự án sau tốt hơn?*

### Câu trả lời đúng: A. Thực hiện phân tích postmortem và ghi lại kết quả để giúp cải thiện các dự án sau

**Postmortem** là buổi nhìn lại **toàn bộ dự án** sau khi kết thúc, giống một buổi Retrospective nhưng ở quy mô cả dự án thay vì một Sprint. Kết quả được ghi vào **Lessons Learned** và lưu thành tài sản tri thức của tổ chức.

A đúng vì khớp với file kiến thức:

1. **Postmortem trả lời đúng 4 câu hỏi của After Action Review.** File kiến thức nêu 4 câu hỏi kinh điển khi nhìn lại một sự kiện: *Ta kỳ vọng điều gì? Thực tế điều gì đã xảy ra? Vì sao có khác biệt? Ta học được gì, lần sau sẽ làm gì khác?* Dự án "không đạt mục tiêu" chính là khoảng cách giữa **kỳ vọng** và **thực tế**, và postmortem đi tìm **vì sao** có khoảng cách đó.
2. **Tìm lỗi của hệ thống, không đổ lỗi cho cá nhân.** Theo **Prime Directive** trong file kiến thức, cả đội tin rằng *"mọi người đã làm hết sức tốt trong khả năng của họ"*. Mục tiêu là chuyển từ *"Tại ai?"* sang *"Vì sao quy trình để điều đó xảy ra?"*. Dự án phức tạp thất bại thường do nhiều yếu tố hệ thống (ước tính sai, phạm vi mơ hồ, rủi ro không được nhận diện...), không phải do một người.
3. **Có đầu ra cụ thể, không chỉ than vãn.** File kiến thức nhấn mạnh việc nhìn lại *"không phải nơi than vãn"* mà phải có **hành động cụ thể**. Cụm *"document the findings"* trong A chính là việc biến bài học thành **tài liệu** mà các dự án sau dùng được.
4. **Hướng về tương lai, đúng tinh thần Kaizen.** Cụm *"to inform and improve future projects"* khớp với triết lý **Kaizen**: *"thay đổi để tốt hơn"*. Dự án này đã thất bại, nhưng bài học từ nó giúp các dự án sau không lặp lại sai lầm.

### Câu trả lời của tôi: B. Thực hiện phân tích nguyên nhân gốc (root cause analysis) để quy trách nhiệm cho thất bại và phân bổ lại nguồn lực cho các dự án tương tự

B hấp dẫn vì **root cause analysis** là một kỹ thuật chuẩn, và file kiến thức cũng có bước *"Tạo hiểu biết: vì sao điều đó xảy ra? Nguyên nhân gốc là gì?"*. Nhưng B sai vì:

- **Kỹ thuật đúng, nhưng mục đích sai.** Phân tích nguyên nhân gốc không có gì sai. Cái sai nằm ở mục đích *"to assign responsibility"*, tức là **tìm người để quy lỗi**. Điều này đi ngược trực tiếp với **Prime Directive**: *"Triệt tiêu bản năng đổ lỗi cá nhân"*.
- **Đổ lỗi khiến không ai dám nói thật.** File kiến thức cảnh báo: *"Không có an toàn tâm lý → mọi người im lặng, che giấu lỗi"*. Nếu mọi người biết buổi phân tích nhằm tìm người chịu trách nhiệm, họ sẽ tự bảo vệ mình thay vì chia sẻ những gì thực sự đã xảy ra. Kết quả là PM **không tìm được lý do thật** của thất bại, trong khi đó chính là việc đề yêu cầu.
- **Biến buổi nhìn lại thành "đấu tố".** Bảng "Lỗi thường gặp" trong file kiến thức ghi rõ: *"Biến buổi họp thành đấu tố cá nhân ➔ Mất an toàn tâm lý, mọi người im lặng"*.
- **Vế sau không liên quan đến yêu cầu.** *"Reallocate resources to similar projects"* (phân bổ lại nguồn lực) là một quyết định quản lý, không giúp **tìm ra lý do** thất bại. Chưa hiểu vì sao thất bại mà đã chuyển nguồn lực sang dự án tương tự thì rất dễ lặp lại sai lầm cũ.

Điểm khác biệt chính giữa A và B là: **A nhìn lại để học (tìm lỗi của hệ thống và ghi lại cho dự án sau), còn B nhìn lại để quy lỗi (tìm người chịu trách nhiệm), khiến mọi người im lặng và sự thật bị che giấu.**

## Question 37 (Repeated)

> `trap_type`:
> - (R3) Không nắm rõ kiến thức của Tag
> - (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - B) frequent quality audits and product defect tracking
> `why_best`: frequent quality audits and product defect tracking

> **Lượt 2:** chọn lại đúng đáp án sai cũ (B). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| Ngành **bị quản lý chặt** (*heavily regulated*) | Phải chứng minh được sản phẩm **tuân thủ tiêu chuẩn**, nên cần con số đo được, không thể chỉ nói "chất lượng tốt" |
| *"Must prioritize quality management practices"* | Đề hỏi về **cách quản lý chất lượng**, không phải cách sửa một lỗi cụ thể |
| *"Managing quality improvements"* | Muốn **cải tiến** thì phải có **thước đo** để biết đang ở đâu và đã tiến bộ bao nhiêu |

Câu hỏi thực chất là: **nền tảng nào giúp PM quản lý và cải tiến chất lượng một cách chủ động?** Theo file kiến thức, đó là **Plan Quality Management**: đặt ra **Quality Metrics**, tức "thước đo" mà cả QA và QC đều dùng.

```
[ Plan Quality Management ] ──► [ Manage Quality (QA) ] ──► [ Control Quality (QC) ]
   Đặt ra "chuẩn" ◄── D            Làm đúng quy trình          Kiểm tra sản phẩm ◄── B (defect tracking)
```

### Câu trả lời đúng: D. Thiết lập Quality Metrics và mục tiêu rõ ràng cho từng giai đoạn để tuân thủ tiêu chuẩn

> D đúng vì khớp với file kiến thức:

1. **Quality Metrics là "thước đo" cho mọi hoạt động chất lượng.** Plan Quality Management xác định tiêu chuẩn và Quality Metrics, rồi ghi vào Quality Management Plan. QA dựa vào đó để biết quy trình có hiệu quả không, QC dựa vào đó để biết sản phẩm có đạt chuẩn không. **Không có thước đo thì không thể đo được "cải tiến"**.
2. **Chủ động, đúng nguyên lý "Phòng ngừa hơn Kiểm tra".** Đặt mục tiêu chất lượng **cho từng giai đoạn** nghĩa là chất lượng được **"xây vào" (built-in)** sản phẩm ngay từ đầu, không chờ đến cuối mới "kiểm tra vào".
3. **Đáp ứng yêu cầu tuân thủ.** Trong ngành bị quản lý chặt, chất lượng là **đáp ứng ĐÚNG yêu cầu**, ở đây là yêu cầu của cơ quan quản lý. D gắn metrics trực tiếp với **regulatory quality standards**.
4. **Phát hiện lệch sớm theo từng giai đoạn.** Mỗi giai đoạn có mục tiêu riêng, nên lệch chuẩn được phát hiện ngay tại giai đoạn đó. Theo quy tắc "1 - 10 - 100 - 1000", lỗi phát hiện càng sớm thì chi phí sửa càng rẻ, tránh **External Failure Costs** (phạt vi phạm, thu hồi sản phẩm, mất giấy phép).

### Câu trả lời của tôi: B. Audit chất lượng thường xuyên và theo dõi lỗi sản phẩm để phát hiện và xử lý vấn đề

B hấp dẫn vì **Quality Audit** đúng là công cụ của **Manage Quality (QA)**. Nhưng B không phải đáp án tốt nhất vì:

- **Trọng tâm là "tìm và sửa lỗi" (reactive).** Cụm *"product defect tracking to identify and address any quality issues"* là **hướng sản phẩm, phát hiện lỗi**, tức bản chất của **QC**. Đề hỏi về **quản lý cải tiến chất lượng**, cần tư duy **chủ động, phòng ngừa**.
- **Audit mà không có thước đo thì không biết so với cái gì.** Audit và theo dõi lỗi chỉ có ý nghĩa khi đã có **Quality Metrics và mục tiêu** để đối chiếu. D là **nền tảng**, B chỉ là **hoạt động chạy trên nền tảng đó**. D phải có trước thì B mới làm được.
- **Chữa triệu chứng, chưa chữa gốc.** Theo dõi rồi sửa từng lỗi giống như liên tục vá chỗ thủng. Cải tiến chất lượng thật sự cần mục tiêu đo được để **cải thiện quy trình**, giúp lỗi không xuất hiện ngay từ đầu.
- **"Frequent" không đồng nghĩa với hiệu quả.** Audit dày đặc làm tăng **Appraisal Costs** nhưng không tự tạo ra cải tiến nếu không biết mục tiêu cần đạt là gì.

## Question 38

> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) ignoring the holiday could potentially breach labor laws
> `why_best`: integrated change control and impact analysis

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| Dự án ở **nước mới**, đã chạy **một tháng** | PM chưa quen văn hóa và luật địa phương |
| Có **kỳ nghỉ lễ một tuần** chưa nằm trong tiến độ | Một thay đổi **ngoài kế hoạch** tác động đến schedule |
| **HR xác nhận** nguồn lực sẽ nghỉ tuần đó | Đây là sự thật, không phải rủi ro cần bàn |
| PM lo **vi phạm luật lao động** nếu bỏ qua kỳ nghỉ | Nghĩa là không được ép người làm trong tuần nghỉ |

**Câu hỏi thực chất là:** *khi tiến độ thiếu một kỳ nghỉ bắt buộc, PM xử lý thay đổi này theo cách nào?*

### Câu trả lời đúng: D. Thực hiện integrated change control và phân tích tác động để xác định hướng đi

> D đúng vì nó xử lý một thay đổi baseline bằng đúng quy trình: **phân tích tác động rồi mới chọn cách xử lý**.

1. **Đây là thay đổi của tiến độ.** Tuần nghỉ làm lệch schedule baseline, nên phải được xử lý qua Perform Integrated Change Control.
2. **Phân tích tác động trước, chọn giải pháp sau.** PM cần biết kỳ nghỉ đẩy các milestone đi bao xa, đường găng bị ảnh hưởng ra sao, có thể điều chỉnh bằng cách nào (dời việc, nén tiến độ, đổi thứ tự).
3. **Tôn trọng luật và văn hóa từ đầu.** Quy trình này cho phép đưa cả yếu tố luật lao động và văn hóa vào phân tích, thay vì chọn một giải pháp né tránh.

### Câu trả lời của tôi: B. Xin quỹ dự phòng để trả tiền làm thêm giờ cho những người sẵn sàng làm trong kỳ nghỉ

B hấp dẫn vì nghe thực tế: tiền để làm bù. Nhưng B sai vì:

- **Đi thẳng vào giải pháp, bỏ qua phân tích.** Chưa biết tác động thật là bao nhiêu, chưa đánh giá phương án khác, đã chọn trả tiền.
- **Đụng đúng mối lo trong đề.** Đề lo vi phạm luật lao động, mà chính kỳ nghỉ này là kỳ nghỉ quốc gia. Làm việc trong kỳ nghỉ, dù trả tiền, vẫn có thể chạm luật hoặc văn hóa địa phương.
- **Dùng dự phòng sai mục đích.** Contingency reserve dành cho rủi ro đã nhận diện. Kỳ nghỉ này là một sự kiện đã chắc chắn, không phải rủi ro, và việc dùng quỹ cần qua quy trình duyệt.

A (tuyển người không ăn lễ) vừa phân biệt đối xử vừa sai cách. C (thuê chuyên gia văn hóa làm nghiên cứu khả thi) tốn kém và chậm, trong khi vấn đề đã rõ và HR đã xác nhận.

Điểm khác biệt chính giữa B và D: **B trả tiền để giữ nguyên kế hoạch, còn D xem kế hoạch phải đổi và phân tích trước khi quyết.**

## Question 45

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) reserves are part of the project baseline and cannot be diverted
> `why_best`: reserves are allocated for identified project risks only

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| IT team lead xin dùng **project reserves** để cập nhật hệ thống | Đây là một **nhu cầu mới**, không phải việc đã nằm trong dự án |
| Sponsor muốn duyệt để **lấy lòng** lãnh đạo | Lý do chính trị, không phải lý do dự án |
| Finance: reserves **thuộc baseline**, không được chuyển dùng | Quy tắc quản lý tài chính |
| Risk manager: duyệt sẽ làm dự án **hở trước các mối đe dọa đã biết** | Reserves đang bảo vệ các rủi ro đã nhận diện |

**Câu hỏi thực chất là:** *reserves của dự án được dùng cho việc gì, và PM xử lý yêu cầu dùng chúng cho việc khác như thế nào?*

### Câu trả lời đúng: B. Từ chối yêu cầu và giải thích rằng reserves chỉ dành cho các rủi ro đã được nhận diện của dự án

> B đúng vì reserves có **mục đích cố định**, và yêu cầu này nằm ngoài mục đích đó.

1. **Contingency reserve dành cho rủi ro đã nhận diện** (Known-Unknowns) và nằm trong Cost Baseline. Ba người trong đề (finance, risk manager, và chính cách nói của đề) đều chỉ về điều này.
2. **Việc cập nhật IT không phải là phản ứng với rủi ro.** Đó là một nhu cầu mới, nên cần được xin ngân sách hoặc đưa vào dự án riêng thông qua kênh phù hợp.
3. **PM bảo vệ baseline và nói rõ lý do.** Từ chối kèm giải thích giúp IT team lead biết cần làm gì tiếp theo, và không để áp lực chính trị của sponsor đổi quy tắc.

### Câu trả lời của tôi: C. Tạm thời chuyển reserves rồi hoàn lại sau nếu có rủi ro xảy ra

C hấp dẫn vì nghe vừa đáp ứng IT vừa "an toàn" nhờ cam kết hoàn lại. Nhưng C sai vì:

- **Reserves không phải quỹ để mượn.** Chúng nằm trong baseline và chỉ được dùng cho rủi ro đã nhận diện. Chuyển đi là thay đổi baseline, phải qua change control.
- **"Hoàn lại sau" không có căn cứ.** Đề không nói tiền từ đâu sẽ về. Nếu rủi ro xảy ra trước khi hoàn lại thì dự án không còn dự phòng.
- **Bỏ qua cảnh báo của risk manager.** Risk manager đã nói rõ dự án sẽ hở trước các mối đe dọa đã biết. C chấp nhận rủi ro đó mà không có phân tích.

A (duyệt vì "rủi ro dự án thấp") bỏ qua việc risk manager vừa cảnh báo ngược lại. D (mở dự án mới cập nhật IT) quá lớn so với nhu cầu và không giải quyết yêu cầu hiện tại.

Điểm khác biệt chính giữa B và C: **B giữ reserves đúng mục đích, còn C cho mượn reserves với lời hứa chưa có gì đảm bảo.**

## Question 50 (Repeated)

> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) What should the project manager have done to prevent this situation
> `why_best`: thorough review of the project folder before sharing it

> **Lượt 2:** chọn lại đúng đáp án sai cũ (C). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| Lãnh đạo hỏi cập nhật tình hình **đột xuất** (*ad-hoc*) về iteration hiện tại | Yêu cầu có thể đến **bất cứ lúc nào**, không báo trước |
| PM chỉ lãnh đạo vào **thư mục chung** của dự án | Thư mục đóng vai trò **nguồn thông tin tự phục vụ**: ai cần thì tự vào xem |
| Lãnh đạo thấy **thiếu thông tin quan trọng**, không nắm được tình hình **thời gian thực** | Thư mục **không được cập nhật thường xuyên** |
| Đề hỏi PM **lẽ ra nên làm gì để phòng ngừa** | Cần một giải pháp **lâu dài, có hệ thống**, không chỉ sửa cho lần này |

**Câu hỏi thực chất là:** *làm sao để nguồn thông tin chung của dự án lúc nào cũng đúng và mới, để ai hỏi bất cứ lúc nào cũng có câu trả lời?*

### Câu trả lời đúng: D. Thiết lập quy trình cập nhật thư mục dự án thường xuyên để các tài liệu luôn chính xác và mới nhất

D đúng vì khớp với file kiến thức:

1. **Thư mục chung chính là một "Information Radiator".** File kiến thức định nghĩa Information Radiator là nơi *"thông tin tự chảy tới mọi người, giảm họp báo cáo"*. PM chỉ lãnh đạo vào thư mục thay vì ngồi soạn báo cáo riêng, tức là đang dùng thư mục như một nguồn thông tin tự phục vụ. Cách làm này đúng, nhưng chỉ hiệu quả khi thư mục **đạt chuẩn** của một radiator tốt.
2. **Radiator tốt phải "luôn cập nhật".** File kiến thức nêu 3 đặc điểm của một radiator tốt: **dễ thấy, dễ hiểu, luôn cập nhật**, và nhấn mạnh: *"số liệu cũ còn tệ hơn không có số liệu"*. Thư mục trong đề **dễ thấy** (lãnh đạo vào được) nhưng **không luôn cập nhật**, nên lãnh đạo nhận được bức tranh sai về dự án. D sửa đúng điểm yếu này.
3. **"Thường xuyên" đáp ứng được yêu cầu "đột xuất".** Lãnh đạo có thể hỏi **bất cứ lúc nào**. Chỉ khi thư mục được cập nhật **theo một quy trình đều đặn** (ví dụ: cập nhật Burndown cuối mỗi ngày, cập nhật trạng thái sau mỗi Daily Stand-up), nó mới phản ánh đúng tình hình **thời gian thực** vào bất kỳ thời điểm nào.
4. **D là giải pháp phòng ngừa, có tính hệ thống.** Đề hỏi *"lẽ ra nên làm gì để ngăn chặn"*. Một **quy trình** thì chạy mãi, không phụ thuộc vào việc PM có nhớ kiểm tra hay không. Nó ngăn được cả lần này lẫn những lần sau.

### Câu trả lời của tôi: C. Rà soát kỹ thư mục dự án trước khi chia sẻ để đảm bảo đã đủ thông tin

C hấp dẫn vì nó **cẩn thận** và đúng là sẽ giúp lãnh đạo nhận được thông tin đầy đủ **trong lần này**. Nhưng C sai vì:

- **C chỉ sửa cho một lần, không phòng ngừa được lâu dài.** Rà soát trước khi chia sẻ chỉ đảm bảo thư mục đúng **vào đúng lúc đó**. Lần sau lãnh đạo tự vào xem (mà không hỏi PM trước), thư mục vẫn có thể đã cũ. Vấn đề gốc là **thư mục không được cập nhật thường xuyên** vẫn còn nguyên.
- **C không hợp với yêu cầu "đột xuất".** Yêu cầu ad-hoc có thể đến bất cứ lúc nào. Nếu mỗi lần có người hỏi PM đều phải rà soát và bổ sung trước khi chia sẻ, thông tin sẽ đến **chậm**, và không còn là tình hình *"thời gian thực"* như lãnh đạo cần.
- **C làm mất mục đích của Information Radiator.** Theo file kiến thức, radiator giúp thông tin **tự chảy** tới mọi người mà không cần ai đứng giữa. Nếu lần nào cũng phải có PM kiểm tra rồi mới chia sẻ, PM trở thành **"nút thắt cổ chai"** của luồng thông tin.
- **Rà soát chỉ phát hiện chỗ thiếu, không tạo ra thông tin mới.** Rà soát xong mà thông tin vẫn cũ thì PM vẫn phải tự cập nhật gấp. Trong khi đó D đặt ra quy trình để **người phụ trách** cập nhật đều đặn, ngay từ đầu.

## Question 51

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) implement two of the five modules committed ... in a few weeks
> `why_best`: Conduct a release plan meeting

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| Đang ở **sprint review** | Dự án agile, đã có release plan và backlog |
| Client cần **hai trong năm module** triển khai **trong vài tuần** | Thứ tự và thời điểm **bàn giao** thay đổi |
| Không nói gì về lỗi hay thiết kế | Vấn đề là **thứ tự giao hàng**, không phải thiết kế sản phẩm |

**Câu hỏi thực chất là:** *khi client đổi thứ tự ưu tiên và thời điểm nhận sản phẩm, PM làm gì để kế hoạch giao hàng phản ánh nhu cầu mới?*

### Câu trả lời đúng: C. Tổ chức họp release plan

> C đúng vì thứ cần đổi là **kế hoạch phát hành**: module nào giao khi nào.

1. **Release plan là nơi quyết định giao gì, khi nào.** Client muốn hai module sớm nghĩa là release đầu tiên phải gồm hai module này.
2. **Họp release plan sắp xếp lại backlog và các sprint.** Team, product owner và client cùng xem lại ưu tiên, độ lớn công việc và năng lực để biết hai module có kịp "vài tuần" không.
3. **Đây là cách agile xử lý thay đổi ưu tiên.** Agile đón nhận thay đổi bằng cách lập lại kế hoạch phát hành, không cần làm lại toàn bộ dự án.

### Câu trả lời của tôi: D. Dùng prototype để tinh chỉnh thiết kế

D hấp dẫn vì prototype là kỹ thuật agile quen thuộc và nghe như cách giảm rủi ro khi giao nhanh. Nhưng D sai vì:

- **Đề không có vấn đề về thiết kế.** Client không nói thiết kế sai hay chưa rõ. Họ nói cần giao **sớm**.
- **Prototype không đổi lịch giao hàng.** Nó giúp xác nhận yêu cầu, không quyết định module nào đi trước.
- **Chưa trả lời câu hỏi "có kịp không".** Chỉ họp lại release plan mới trả lời được.

A (brainstorming) và B (nominal group technique) là kỹ thuật thu thập ý tưởng hoặc xếp hạng ý kiến, trong khi đề cần quyết định kế hoạch giao hàng.

Điểm khác biệt chính giữa C và D: **C sửa kế hoạch giao hàng, còn D tinh chỉnh sản phẩm khi sản phẩm chưa phải là vấn đề.**

## Question 52 (Repeated)

> `trap_type`:
> - (R2) Không hiểu câu hỏi
> - (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) weigh the expected value of the deliverables against the performance indices
> `why_best`: detailed descriptions of all scope components

> **Lượt 2:** chọn lại đúng đáp án sai cũ (B). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

Đề có **hai vế**, và vế thứ hai mới là trọng tâm:

| Vế | Nội dung | Ý nghĩa |
|---|---|---|
| 1 | *"Define the project scope statement"* | Đang ở giai đoạn **lập kế hoạch**, viết phạm vi |
| 2 | *"Weigh the expected value of the deliverables against the performance indices"* | Phạm vi phải được viết sao cho **đo được giá trị** bằng các chỉ số hiệu suất (CPI, SPI) của **EVM** |

**Câu hỏi thực chất là:** *viết scope statement thế nào để sau này đo được "đã làm được bao nhiêu giá trị" bằng EVM?*

### Câu trả lời đúng: D. Ghi các hạng mục phạm vi theo tỷ lệ phần trăm để đo được giá trị đạt được

D đúng vì khớp với file kiến thức:

1. **EV là "giá trị khối lượng công việc đã làm xong".** File kiến thức định nghĩa **EV (Earned Value)** là *giá trị khối lượng công việc* đã hoàn thành. Muốn tính EV, mỗi hạng mục phạm vi phải có **giá trị tính được**, ví dụ chiếm bao nhiêu phần trăm tổng giá trị. Khi hạng mục đó xong 50%, ta biết ngay đã "kiếm được" bao nhiêu giá trị.
2. **Cost Baseline được xây từ phạm vi.** Theo **Tháp cộng dồn Bottom-Up**, chi phí đi từ Activity → Work Package → Control Account → Cost Baseline. Mỗi phần phạm vi trong WBS đều gắn với một phần của ngân sách. Ghi phạm vi theo tỷ lệ là cách nối **phạm vi** với **thước đo tài chính**.
3. **Có EV thì mới có "performance indices".** File kiến thức ghi **CPI = EV / AC**. Không có EV thì không tính được CPI (và SPI), nên không thể *"weigh the expected value against the performance indices"* như đề yêu cầu.


### Câu trả lời của tôi: B. Mô tả chi tiết mọi thành phần phạm vi để biết rõ những gì được bao gồm

B là một **việc tốt** khi viết scope statement, nhưng không phải đáp án tốt nhất vì:

- **Chỉ trả lời vế 1, bỏ qua vế 2.** Mô tả chi tiết giúp biết rõ **làm cái gì**, nhưng không cho biết **mỗi phần đáng bao nhiêu giá trị**. Đề yêu cầu so giá trị với chỉ số hiệu suất, và một bản mô tả bằng chữ dù chi tiết đến đâu cũng không đưa vào công thức EV hay CPI được.
- **Chi tiết không có nghĩa là đo được.** *"Sân khấu 100m², khung thép, 4 cột đèn"* là mô tả rõ ràng. Nhưng giữa chừng dự án, nó không trả lời được *"sân khấu đã đạt bao nhiêu % giá trị?"*.
- **"Exactly what is being included"** là mục tiêu của việc **xác định ranh giới phạm vi** (tránh Scope Creep), không phải mục tiêu của việc **đo giá trị**.

## Question 53 (Repeated)

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) confirmation that work is being delivered as originally planned
> `why_best`: performance index

> **Lượt 2:** chọn lại đúng đáp án sai cũ (A). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| *"Actual costs are in line with the budget"* | Phía **chi phí** trông ổn |
| Steering committee lo **"behind schedule"** | Mối lo nằm ở **tiến độ**, không phải chi phí |
| *"Confirmation that work is being delivered as originally planned"* | Cần so **khối lượng đã làm được** với **khối lượng theo kế hoạch** |

**Câu hỏi thực chất là:** *chỉ số nào so sánh "đã làm được bao nhiêu" với "lẽ ra phải làm được bao nhiêu" theo kế hoạch?*

> 🪤 **Loại bẫy:** Bẫy từ khóa. Đề nhắc "costs" và "budget" ngay câu đầu để kéo về các chỉ số chi phí (CPI). Nhưng mối lo thật sự nằm ở câu sau: **"behind schedule"**.

### Câu trả lời đúng: B. Schedule Variance (SV)

B đúng vì:

1. **SV so sánh đúng hai thứ mà steering committee cần.** *(Kiến thức PMP chung)*
	```
	SV = EV − PV
	```
	- **EV**: giá trị công việc **đã làm xong** (file kiến thức).
	- **PV**: giá trị công việc **lẽ ra phải xong** theo kế hoạch, chính là đường **S-Curve** của Cost Baseline (file kiến thức ghi: *"Đường S-curve này chính là đường Planned Value (PV)"*).
	- **SV < 0** ➔ chậm tiến độ; **SV > 0** ➔ vượt tiến độ.
2. **"As originally planned" = so với PV.** Kế hoạch ban đầu chính là Cost Baseline phân bổ theo thời gian (S-Curve). SV trả lời trực tiếp: *"so với kế hoạch, ta đang nhanh hay chậm?"*.
3. **Tiêu đúng ngân sách KHÔNG có nghĩa là làm đúng tiến độ.** Đây là ý quan trọng nhất của câu này:

➔ Nhìn CPI thì tưởng mọi thứ ổn, nhưng SV cho thấy dự án đang **chậm**. Đây đúng là mối lo của steering committee.

### Câu trả lời của tôi: A. Cost Performance Index (CPI)

A hấp dẫn vì đề mở đầu bằng chuyện chi phí, và CPI là chỉ số EVM quen thuộc nhất trong file kiến thức. Nhưng A sai vì:

- **CPI đo hiệu quả chi phí, không đo tiến độ.** **CPI = EV / AC** so giá trị đã làm với **tiền đã tiêu**. Nó trả lời *"tiêu tiền có hiệu quả không?"*, không trả lời *"có đúng tiến độ không?"*.
- **CPI không có PV, nên không biết "kế hoạch ban đầu".** Muốn biết *"work is being delivered as originally planned"* thì phải so với **PV** (kế hoạch). Công thức CPI không có PV.
- **Chi phí vốn đã ổn, nên CPI không thêm thông tin mới.** Đề đã nói *"costs are in line with the budget"*. Xem lại CPI chỉ xác nhận điều đã biết, không giải tỏa được lo ngại về tiến độ. Ví dụ trên cho thấy CPI = 1,0 vẫn có thể đi cùng với dự án đang chậm.

> 💡 **Cách nhớ nhanh:** chữ **C** (Cost) đi với **AC** (tiền đã tiêu), chữ **S** (Schedule) đi với **PV** (kế hoạch). Đề hỏi về **tiến độ / kế hoạch** ➔ chọn chỉ số có chữ **S** (SV, SPI). *(Kiến thức PMP chung)*

Điểm khác biệt chính giữa A và B là: **A trả lời "tiền tiêu có hiệu quả không?", còn B trả lời "việc có đúng kế hoạch không?".** Steering committee hỏi câu thứ hai.

## Question 58 (Repeated)

> `trap_type`:
> - (R2) Không hiểu câu hỏi
> - (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) The client notes that benefits should be evaluated only after feedback is obtained
> `why_best`: before requesting additional budget

> **Lượt 2:** chọn lại đúng đáp án sai cũ (C). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

- Dự án nâng cấp một mẫu điện thoại đang ở giai đoạn thực hiện. Có thể phải **sửa thiết kế** để đáp ứng một **tiêu chuẩn ngành mới**.
- Các bên có ý kiến khác nhau:
	- **Khách hàng:** lợi ích chỉ nên được đánh giá **sau khi có phản hồi**.
	- **Stakeholder chính:** thay đổi có thể mang lại **lợi ích dài hạn**, nhưng lo **vượt chi phí và trễ tiến độ** nếu làm ngay.
	- **Nếu trì hoãn:** có **rủi ro không tuân thủ**.

### Câu trả lời đúng: B. Xác định các lợi ích đo được (tiết kiệm chi phí, hiệu quả, doanh thu, sự hài lòng) và đảm bảo có tiêu chí đánh giá nhất quán

> B đúng vì mọi bên đều đang nói về "lợi ích" nhưng **chưa ai định nghĩa lợi ích là gì và đo thế nào**. B làm đúng việc đó trước.

1. **Lợi ích phải cụ thể và đo được.** Benefits Management Plan phải có **lợi ích mục tiêu** (tăng bao nhiêu, giảm bao nhiêu) và **chỉ số đo lường** (metrics). 
	- Câu "có thể mang lại lợi ích dài hạn" của stakeholder còn quá mơ hồ để ra quyết định.
2. **Đáp ứng yêu cầu của khách hàng.** Khách hàng muốn đánh giá lợi ích **sau khi có phản hồi**. Muốn vậy thì phải đặt tiêu chí **từ trước**, để khi có phản hồi, mọi người đo theo **cùng một thước**. 
	- Không có tiêu chí chung thì mỗi bên sẽ đọc phản hồi theo cách của mình.
3. **Giúp cân lợi ích với cái giá phải trả.** Mục 1 phân biệt: Benefit là "được bao nhiêu", Value là "có đáng không". 
	- Phải biết lợi ích đo được là bao nhiêu thì mới cân được với nỗi lo vượt chi phí, trễ tiến độ và rủi ro không tuân thủ.
4. **Bao quát nhiều loại lợi ích.** B liệt kê cả lợi ích tài chính (tiết kiệm chi phí, doanh thu) lẫn phi tài chính (hiệu quả, sự hài lòng), nên không bỏ sót phần khó quy ra tiền.

- Lưu ý: nếu sau đó quyết định sửa thiết kế, thay đổi vẫn phải đi qua quy trình kiểm soát thay đổi. Đây là kiến thức PMP chung, không có trong file. Đề hỏi bước nên làm **trước**, là làm rõ tiêu chí lợi ích.

### Câu trả lời của tôi: C. Xem lại kế hoạch quản lý chi phí trước khi xin thêm ngân sách cho việc tuân thủ

> C xử lý nỗi lo về chi phí, nhưng không phải đáp án tốt nhất vì ba lý do:

- **Nhảy đến giải pháp quá sớm.** "Xin thêm ngân sách" nghĩa là đã coi như sẽ sửa thiết kế. Trong khi đó, các bên **chưa thống nhất** thay đổi này có đáng làm không.
- **Chỉ nhìn một mặt là chi phí.** Đề có nhiều yếu tố: lợi ích dài hạn, tiến độ, rủi ro tuân thủ, yêu cầu của khách hàng. C chỉ chạm tới tiền.
- **Bỏ qua câu hỏi về lợi ích.** Khách hàng và stakeholder đều đang nói về **lợi ích**. Chi phí chỉ có ý nghĩa khi đặt cạnh lợi ích. Chưa biết lợi ích đo được là bao nhiêu thì không thể biết chi phí thêm có xứng đáng không (mục 1: Benefit và Value).

Nói gọn: C trả lời "**cần bao nhiêu tiền**", còn đề cần trả lời trước "**lợi ích là gì và đo bằng gì**".

## Question 60 (Repeated)

> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) The client is pushing for early product delivery
> `why_best`: rank the tasks related to regulatory compliance secondary

> **Lượt 2:** chọn lại đúng đáp án sai cũ (D). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
|---|---|
| Sản phẩm y tế chịu **quy định bảo vệ thông tin bệnh nhân** | **Regulatory Compliance** bắt buộc (giống ví dụ **HIPAA** trong file kiến thức) |
| Client **ép giao sớm**, sponsor **ủng hộ đẩy nhanh** | Áp lực tiến độ từ **hai** stakeholder có quyền lực lớn, đây là chi tiết gây nhiễu |
| Tổ chức **thiếu người bất ngờ** | Năng lực thực hiện đang **giảm**, không phải tăng |
| QA manager cảnh báo: **cần người có kinh nghiệm** mới đạt **acceptance criteria** | Đây là **dữ kiện then chốt**: đẩy nhanh với ít người hơn sẽ đe dọa cả chất lượng lẫn tuân thủ |

**Câu hỏi thực chất là:** *thiếu người mà vẫn bị ép làm nhanh hơn, trong khi sản phẩm phải tuân thủ quy định bắt buộc, PM nên giữ cái gì và xử lý áp lực thế nào?*

### Câu trả lời đúng: C. Giữ tiến độ gốc, truyền thông và hợp tác với stakeholder để giảm rủi ro, tuân thủ yêu cầu quy định

C đúng vì khớp với file kiến thức:

1. **Quy định bảo vệ thông tin bệnh nhân là bắt buộc.** File kiến thức xếp nhóm này vào **Pháp luật / Tiêu chuẩn dữ liệu** (VD: **HIPAA** về bảo mật thông tin sức khỏe). Vi phạm có thể bị **phạt, kiện, đình chỉ**. Không có áp lực tiến độ nào đủ lớn để đánh đổi điều này.
2. **Mức chấp nhận rủi ro tuân thủ gần như bằng 0.** Đẩy nhanh tiến độ khi đang thiếu người có kinh nghiệm làm **tăng mạnh** khả năng sai sót tuân thủ. Giữ tiến độ gốc là giữ điều kiện để làm đúng.
3. **Tránh rủi ro "đuôi dài".** Làm vội với người thiếu kinh nghiệm, sản phẩm vẫn có thể *chạy được* và client *hài lòng* lúc giao. Nhưng một lỗi bảo mật dữ liệu bệnh nhân có thể bùng nổ vài năm sau, khi **dự án đã đóng**. *"Chưa thấy sự cố không có nghĩa là đã tuân thủ."*
4. **Không chỉ "nói không", mà còn hợp tác.** C không đơn giản là từ chối client. C yêu cầu **truyền thông và hợp tác với stakeholder để giảm rủi ro**: giải thích rủi ro, tìm phương án (VD: giao trước một phần đã đạt chuẩn, bổ sung người có kinh nghiệm), quản lý kỳ vọng của client và sponsor.
5. **Nghe cảnh báo chuyên môn.** QA manager cảnh báo đúng chỗ: thiếu người có kinh nghiệm thì **không đạt acceptance criteria**. Sản phẩm giao sớm mà không đạt tiêu chí nghiệm thu thì cũng **không được chấp nhận**, nên đẩy nhanh là vô ích.

### Câu trả lời của tôi: D. Ưu tiên các việc quan trọng cho tiến độ đẩy nhanh, xếp các việc tuân thủ quy định xuống thứ yếu

D hấp dẫn vì **sắp xếp ưu tiên** là kỹ năng tốt của PM, và D giúp làm hài lòng cả client lẫn sponsor. Nhưng D sai vì:

- **Hạ tuân thủ xuống "thứ yếu" là vi phạm trực tiếp.** Tuân thủ quy định bắt buộc **không phải là việc có thể xếp sau**. Đây là điều kiện để sản phẩm được phép tồn tại. File kiến thức ghi: vi phạm có thể bị **phạt, kiện, đình chỉ**.
- **Quay lại cách "gác cổng ở cuối" mà file kiến thức đã phê phán.** Đẩy việc tuân thủ về sau nghĩa là làm xong rồi mới lo tuân thủ. File kiến thức chỉ ra: nếu phát hiện lỗi lúc đó thì *"phải sửa lại cả khối, rất tốn kém"*. Cách đúng là đưa tuân thủ **vào ngay Definition of Done**: *"không có tính năng nào được coi là hoàn thành nếu chưa vượt qua kiểm định tuân thủ"*.
- **Bỏ qua cảnh báo của QA manager.** D giải quyết bài toán "làm nhanh hơn" nhưng không giải quyết "thiếu người có kinh nghiệm để đạt acceptance criteria". Kết quả là sản phẩm vừa thiếu tuân thủ, vừa có thể không qua được nghiệm thu.
- **Tăng rủi ro "đuôi dài".** Phần tuân thủ bị làm vội hoặc làm sau thường là phần **không biểu hiện lỗi ngay**, và sẽ để lại hậu quả lớn nhất về sau.

## Question 72

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Question) objective evidence of performance
> `why_best`: Compare current performance against previous forecasts

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| Sponsor **lo về giá trị** đang được tạo ra | Cần biết dự án có đúng hướng không |
| Muốn biết dự án có **đúng tiến độ** và **đúng lợi ích kỳ vọng** | Hai câu hỏi cần trả lời bằng **số liệu** |
| PM cần cung cấp **bằng chứng khách quan** về hiệu suất | Khách quan nghĩa là **đo được và so được**, không phải kể lại |

**Câu hỏi thực chất là:** *loại bằng chứng nào cho sponsor thấy hiệu suất thật sự đang tốt hay xấu?*

### Câu trả lời đúng: C. So sánh hiệu suất hiện tại với các dự báo trước đó

> C đúng vì so với dự báo là cách **biến hiệu suất thành con số có thể kiểm chứng**.

1. **Bằng chứng khách quan là số liệu đo được so với mốc tham chiếu.** Dự báo trước đó là mốc để biết dự án đang tốt hơn hay tệ hơn kỳ vọng, và lệch bao nhiêu.
2. **Xu hướng cho thấy hướng đi.** So sánh qua nhiều kỳ cho sponsor thấy dự án đang gần hay xa mục tiêu (tiến độ và lợi ích), thay vì chỉ một lát cắt.
3. **Sponsor tự kiểm tra được.** Số liệu và phép so sánh rõ ràng khiến sponsor không phải tin lời PM.

### Câu trả lời của tôi: B. Tăng tần suất các báo cáo trạng thái chi tiết

B hấp dẫn vì nghe minh bạch: báo cáo nhiều hơn, chi tiết hơn. Nhưng B sai vì:

- **Số lượng báo cáo không làm bằng chứng khách quan hơn.** Báo cáo chi tiết vẫn có thể chỉ là mô tả. Điều đề cần là **loại bằng chứng**, không phải **tần suất**.
- **Tạo thêm công việc, không trả lời câu hỏi.** Sponsor hỏi "đang đúng hướng không". Nhiều báo cáo hơn không so được với kỳ vọng nếu không có phép so sánh.
- **Dễ làm sponsor ngập thông tin.** Họ cần đọc được kết luận nhanh.

A (nêu kết quả tại các phase gate) là bằng chứng quá khứ, rời rạc. D (mời sponsor dự họp hằng ngày) cho thông tin chi tiết nhưng không phải bằng chứng đo lường khách quan.

Điểm khác biệt chính giữa B và C: **B làm nhiều báo cáo hơn, còn C làm cho một báo cáo có số liệu so với kỳ vọng.**

## Question 77

> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) The requirements were validated and confirmed by the business
> `why_best`: Measured and demonstrated business value throughout the project lifecycle

### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| Dự án chuyển đổi nhiều năm, **đúng yêu cầu, đúng ngân sách, đúng tiến độ** | Mọi thứ về **delivery** đều ổn |
| Yêu cầu đã được **business xác nhận** | Phần **requirements** đã làm tốt |
| Sau bàn giao, phân tích cho thấy **không đem lại lợi ích kỳ vọng** | Lỗi nằm ở **giá trị**, không nằm ở delivery |

**Câu hỏi thực chất là:** *khi dự án giao đủ mà không có lợi ích, PM đã bỏ sót việc gì trong suốt vòng đời dự án?*

### Câu trả lời đúng: D. Đo lường và chứng minh giá trị kinh doanh trong suốt vòng đời dự án

> D đúng vì nó nhắm vào đúng chỗ hỏng: **không ai theo dõi xem giá trị có thực sự hình thành không**.

1. **Giao đúng yêu cầu chưa chắc tạo ra giá trị.** Yêu cầu có thể đúng với kế hoạch nhưng không đạt lợi ích mà tổ chức cần.
2. **Đo giá trị trong suốt dự án giúp phát hiện sớm.** Nếu các chỉ số lợi ích hiện ra là không tăng, PM và sponsor có thể điều chỉnh khi còn kịp, thay vì phát hiện sau bàn giao.
3. **Đây là vai trò của PM trong dự án có giá trị kinh doanh.** PM không chỉ giao output, mà cùng sponsor bảo đảm output dẫn đến outcome và benefit.

### Câu trả lời của tôi: A. Bảo đảm yêu cầu được ghi nhận đúng trong product backlog

A hấp dẫn vì nhiều dự án thất bại do yêu cầu sai, nên "ghi yêu cầu đúng" nghe hợp lý. Nhưng A sai vì:

- **Đề đã nói yêu cầu được business xác nhận.** Phần việc này đã xong và đã tốt. A lặp lại một việc đã làm đúng.
- **Ghi yêu cầu không đo được lợi ích.** Một backlog hoàn hảo vẫn có thể cho ra sản phẩm không tạo giá trị.
- **Sai cấp độ.** Đề hỏi về lợi ích của cả chương trình sau nhiều năm, còn A là việc quản lý yêu cầu ở mức sản phẩm.

B (chiến lược kinh doanh cho change management) và C (cải thiện quy trình báo cáo trạng thái) liên quan đến việc chấp nhận và hiển thị thông tin, nhưng không đo được giá trị. Chỉ D theo dõi bản thân giá trị.

Điểm khác biệt chính giữa A và D: **A bảo đảm làm đúng thứ được yêu cầu, còn D bảo đảm thứ được làm thật sự có giá trị.**

## Question 78 (Repeated)

> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) they have limited information about customer preferences
> `why_best`: clear scope and schedule baseline

> **Lượt 2:** chọn lại đúng đáp án sai cũ (A). Đọc kỹ phần "Câu trả lời của tôi" bên dưới.

### Tình huống nói gì?

- Team làm app di động cho một **thị trường mới** và có **rất ít thông tin về sở thích khách hàng**.
- Team lo không đạt được **value proposition** (giá trị đã hứa) vì chưa biết khách hàng thực sự muốn gì.
- PM dựa vào **phản hồi của stakeholder** để đánh giá tiến độ, và phải đảm bảo phản hồi đó được **xử lý đầy đủ**.

### Câu trả lời đúng: C. Cách làm lặp lại (iterative), công việc nằm trong backlog được tinh chỉnh liên tục theo phản hồi của stakeholder

> C đúng vì **iterative sinh ra để giải quyết tình huống "chưa biết rõ, phải học dần"**.

1. **Iterative = lặp để học:** iterative lặp lại các hoạt động để **làm rõ và cải thiện**, và nó **dựa trên phản hồi của khách hàng/người dùng**. 
	- Đây đúng là thứ team cần khi thiếu thông tin về khách hàng.
2. **Phát hiện hiểu lầm sớm, sửa rẻ.** Mục 2 và mục 6: lỗi và hiểu lầm lộ ra **sau 1–4 tuần** thay vì đến cuối dự án, khi còn rẻ để sửa.
	- Team đoán sai sở thích khách hàng cũng không mất nhiều.
3. **Backlog là nơi đón phản hồi.** Phản hồi mới được đưa vào backlog và sắp xếp lại thứ tự. 
	- Nhờ vậy phản hồi được **xử lý thật**, không chỉ ghi nhận rồi để đó.

### Câu trả lời của tôi: A. Hybrid, có baseline phạm vi và tiến độ rõ ràng, nhưng team làm theo kiểu thích ứng để phản hồi

> A nghe như "lấy cái tốt của cả hai", nhưng không phải đáp án tốt nhất vì ba lý do:

- **Mâu thuẫn với tình huống.** Team **thiếu thông tin về khách hàng**, nên chưa thể có **phạm vi rõ ràng** để làm baseline. Đặt baseline lúc này nghĩa là chốt một thứ mình còn chưa hiểu.
- **Baseline cố định làm chậm việc xử lý phản hồi.** Khi phạm vi đã chốt thành baseline, mỗi phản hồi làm đổi phạm vi đều phải qua thủ tục thay đổi *(kiến thức PMP chung)*. Phản hồi sẽ bị "kẹt" thay vì được xử lý nhanh như đề yêu cầu.
- **Thích ứng chỉ ở tầng team.** A cho team làm linh hoạt, nhưng phạm vi và lịch ở trên vẫn cố định, nên sự linh hoạt đó bị giới hạn. Mục 6 cho thấy cách làm một lần (predictive) phát hiện hiểu lầm **muộn** và sửa **tốn kém**, mà phần baseline của A chính là kiểu predictive.

- Nói gọn: Hybrid phù hợp khi **một phần đã rõ** (có thể chốt) và **một phần chưa rõ**. 
- Ở đây gần như **mọi thứ về khách hàng đều chưa rõ**, nên cần cách làm iterative.
