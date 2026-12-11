## Question 1 (Repeated)

### Câu hỏi thực chất là gì?
Rủi ro "thiếu kỹ sư cho việc trên critical path" **đã được nhận diện từ lúc lập kế hoạch**, và giờ nó **đã xảy ra** (kỹ sư nghỉ đột xuất): việc **tiếp theo** là mở risk register lấy phương án ứng phó đã chuẩn bị sẵn và thực hiện, chưa phải sửa kế hoạch.

### Loại bẫy
Bẫy **bỏ qua quyết định đã có** (đã có risk response được lập từ trước nhưng lại nhảy sang giải pháp mới) và bẫy **nhảy cóc** (đổi kế hoạch trước khi dùng công cụ sẵn có). Cụm "identified a risk" trong đề là tín hiệu báo rằng phương án ứng phó đã tồn tại. Gợi ý mã `error`: R4, giữ như lượt 2.

### Câu trả lời của tôi: B. Sửa project management plan và dời task sang lúc kỹ sư có mặt
- **Chọn lại đúng đáp án sai cũ ở lượt 2 và lượt 3.** B hấp dẫn vì nghe rất "việc của PM": thấy người vắng thì dời việc. Cái kéo anh là phản xạ giải quyết vấn đề ngay, trước khi hỏi "ta đã chuẩn bị gì cho tình huống này chưa?".
- Ví dụ đời thường: sự kiện đã có kế hoạch dự phòng "nếu mưa thì chuyển vào hội trường B". Trời mưa thật thì việc đầu tiên là mở kế hoạch dự phòng ra làm, không phải dời cả sự kiện sang tuần khác.
- Task nằm trên **critical path**: dời task là dời cả dự án. Nếu risk register đã có phương án khác (người thay thế, thuê ngoài, đào tạo người dự phòng), dời task làm mất thời gian không cần thiết.
- Sửa kế hoạch phải qua **change request** và phân tích tác động. Làm việc đó trước khi thử phương án đã duyệt là đảo ngược thứ tự.

### Vì sao đáp án đúng: A. Xem risk register để tìm phương án ứng phó đã lên kế hoạch và thực hiện
- Rủi ro đã **xảy ra** thì việc đầu tiên là **thực thi risk response đã lên kế hoạch**. Đó là lý do ta lập risk register từ đầu.
- Phương án đó không đủ hoặc không áp dụng được thì mới tới bước sau: đổi kế hoạch (B).
- D (cập nhật lessons learned và risk log là rủi ro đã xảy ra) là việc ghi nhận, làm cùng lúc hoặc sau khi xử lý, không giải quyết vấn đề trước mắt. C (bỏ task khỏi yêu cầu nghiệp vụ) là đổi phạm vi, đề không có căn cứ nào cho việc đó.

### Cách tự kiểm lần sau
Đề có nói rủi ro này **đã được nhận diện từ trước** không? Có thì đáp án đầu tiên là "lấy phương án đã có trong risk register ra dùng", rồi mới xét các giải pháp mới.

## Question 9

### Câu hỏi thực chất là gì?
Năm team agile, từng team báo đúng tiến độ, nhưng đến khi ghép lại mới lộ nhiều lỗi tích hợp: nguyên nhân gốc là **ghép quá muộn**, nên cách phòng là **tích hợp thường xuyên và liên tục để lỗi lộ ra sớm**, không phải thêm một bước kiểm tra ở cuối.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** ("separate quality assurance team ... test all items" nghe như đảm bảo chất lượng) và bẫy **dùng cách làm của predictive cho vấn đề của agile** (một nhóm riêng kiểm tra sau khi làm xong). Anh chọn đúng B ở lượt 1 và lượt 2, nên lần này nhiều khả năng là bị từ khóa của C kéo, không phải thiếu kiến thức. Gợi ý mã `error`: R5; anh tự phân loại lại nếu thấy khác.

### Câu trả lời của tôi: C. Lập một team QA riêng để kiểm thử mọi sản phẩm từ các team vào cuối mỗi sprint
- Đề hỏi "should have **done differently**": tìm **nguyên nhân** để phòng, không phải thêm chỗ bắt lỗi. C chỉ phát hiện lỗi **sau khi** các team đã làm xong phần của mình.
- Ví dụ: năm đội xây năm đoạn cầu, mỗi đoạn đo đúng, đến lúc nối mới thấy lệch. Cách phòng là nối thử từng chút ngay từ đầu, không phải thuê thêm một nhóm kiểm tra riêng sau mỗi giai đoạn.
- Trong agile, chất lượng là việc của **cả team** và được làm **ngay trong sprint**. Tách ra một team QA riêng tạo thêm một lớp chuyển giao và phản hồi chậm.

### Vì sao đáp án đúng: B. Bảo đảm tích hợp công việc thường xuyên và liên tục để có phản hồi sớm và học liên tục
- Triệu chứng của đề là "mỗi team ổn, ghép lại mới hỏng". Chữa đúng chỗ là **continuous integration**: mỗi ngày hoặc mỗi vài ngày ghép phần việc của các team lại, lỗi nhỏ thì sửa nhỏ.
- A (buổi học online về khái niệm tích hợp và công cụ) là đào tạo, không bảo đảm việc tích hợp thật sự được làm thường xuyên.
- D (Scrum of Scrums) giúp các team phối hợp và gỡ vướng mắc, nhưng là cuộc họp. Nó không thay việc ghép phần việc thật với nhau sớm.

### Cách tự kiểm lần sau
Đề hỏi "đã nên làm gì khác" với triệu chứng "đến lúc ghép mới lộ lỗi" thì tìm đáp án làm lỗi **lộ sớm và lộ thường xuyên**. Đáp án nào chỉ thêm một cổng kiểm tra ở cuối thì loại.

## Question 11

### Câu hỏi thực chất là gì?
Đề hỏi làm gì để **trao quyền (empower)** cho công ty địa phương được thuê: giao rõ kỳ vọng và yêu cầu đầu ra rồi để họ tự làm, theo dõi bằng báo cáo định kỳ; không đứng cạnh giám sát.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** và bẫy **hai đáp án gần giống nhau**: B và D gần như cùng một câu, chỉ khác "Set" so với "Manage" và "with periodic progress reports" so với "under the supervision of the project manager". Anh chọn đúng B ở lượt 1 và lượt 2, nên lần này nhiều khả năng là đọc lướt phần khác nhau giữa hai đáp án. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: D. Quản lý kỳ vọng và thống nhất yêu cầu mà nhà thầu sẽ giao, dưới sự giám sát của project manager
- Cụm **"under the supervision of the project manager"** đi ngược chữ **empower** của đề: được giám sát sát sao là chưa được trao quyền.
- "Manage expectations" nghe rất giống việc của PM (quản lý stakeholder) nên dễ làm đáp án trông "chuẩn", nhưng đề không hỏi cách quản lý kỳ vọng, đề hỏi cách **trao quyền**.
- Ví dụ: thuê một đội triển khai địa phương, anh giao rõ "cần giao gì, khi nào, đạt chuẩn nào" rồi để họ tự sắp xếp. Anh chỉ cần báo cáo theo kỳ. D thì giống như anh vẫn đứng cạnh để chỉ từng việc.

### Vì sao đáp án đúng: B. Đặt kỳ vọng và thống nhất yêu cầu mà nhà thầu sẽ giao, kèm báo cáo tiến độ định kỳ
- B có đủ hai nửa: **giao rõ kỳ vọng và đầu ra** (nhà thầu biết mình chịu trách nhiệm điều gì) và **theo dõi nhẹ qua báo cáo định kỳ** (PM vẫn nắm tình hình mà không can thiệp từng bước).
- A (đưa nhân sự nhà thầu làm dưới sự giám sát của PM) và C (micromanage) cũng là kiểm soát chặt, cùng bẫy với D.

### Cách tự kiểm lần sau
Khi hai đáp án gần giống nhau, **gạch chân chỗ khác nhau** rồi đối chiếu với **động từ của đề** (ở đây là "empower"). Chỗ khác nào đi ngược động từ đó thì loại.

## Question 15 (Repeated)

### Câu hỏi thực chất là gì?
Một stakeholder phát hiện **rủi ro mới** (chưa có trong register) trong dự án lớn: việc đúng là **ghi nó vào risk register, rồi đánh giá lại register cùng team và các stakeholder**, không phải xử lý riêng với một người.

### Loại bẫy
Bẫy **làm một mình, bỏ qua team**: chỉ làm việc với người nêu rủi ro. Anh đã gắn R5 ở lượt 1 và lượt 2; ba lượt liền chọn A cho thấy đây không còn là lỡ tay mà là một niềm tin chưa sửa được ("người nêu rủi ro thì làm việc trực tiếp với họ"), nên cân nhắc thêm R3 (kiến thức: ai tham gia đánh giá rủi ro).

### Câu trả lời của tôi: A. Phân tích rủi ro trực tiếp với stakeholder nêu rủi ro rồi cập nhật risk register
- **Chọn lại đúng đáp án sai cũ ở cả ba lượt.** A hấp dẫn vì người phát hiện hiểu rủi ro nhất và làm trực tiếp với họ nghe nhanh, nghe tôn trọng.
- Nhưng "dự án lớn" nghĩa là rủi ro đụng đến nhiều bên. Xác suất, tác động và chủ rủi ro cần **nhiều góc nhìn** (team, các stakeholder liên quan), một người không đủ thông tin để đánh giá.
- A còn **sai thứ tự**: phân tích xong mới ghi vào register. Rủi ro mới thì phải được ghi nhận ngay, để không có rủi ro nào nằm ngoài sổ.
- Ví dụ: một người trong tòa nhà phát hiện chỗ rò điện. Đúng là ghi ngay vào sổ sự cố rồi cả ban quản lý cùng đánh giá, không phải chỉ ngồi riêng với người phát hiện rồi tự quyết.

### Vì sao đáp án đúng: D. Thêm rủi ro vào risk register và đánh giá lại register cùng team và stakeholder
- Thứ tự đúng: **ghi nhận trước, rồi đánh giá chung** để xếp ưu tiên và lên phương án.
- B (báo steering committee và xin kế hoạch giảm thiểu từ lãnh đạo cấp cao) là leo thang khi chưa phân tích. C (xác nhận register đã hoàn tất và được mọi người duyệt) phủ nhận một rủi ro có thật.

### Cách tự kiểm lần sau
Gặp "rủi ro mới" thì tự hỏi hai câu: (1) đáp án có **ghi nhận** rủi ro vào register không? (2) đáp án có đưa **team và các stakeholder** vào việc đánh giá không? Thiếu một trong hai thì loại.

## Question 16 (Repeated)

### Câu hỏi thực chất là gì?
Ngày 4 của sprint 15 ngày, đường **Actual gần như trùng Planned** (chênh khoảng 10 trên ~600, đọc ước lượng từ hình): tiến độ đang đúng kế hoạch, nên **không cần đổi gì**, tiếp tục làm và theo dõi.

### Loại bẫy
Bẫy **đọc quá mức một chênh lệch nhỏ** (chi tiết gây nhiễu): Actual nằm dưới Planned một chút bị hiểu thành "dư năng lực". Gợi ý mã `error`: R2, như anh đã gắn ở lượt 2 (kèm R3).

### Câu trả lời của tôi: A. Bảo team chọn thêm story vì còn dư năng lực
- **Chọn lại đúng đáp án sai cũ ở cả ba lượt.** Phản xạ ở đây là "đường Actual thấp hơn đường Planned là đang nhanh hơn, vậy nhận thêm việc", mà bỏ qua **độ lớn** của chênh lệch và **thời điểm** (mới ngày 4 trên 15).
- Chênh vài điểm ở đầu sprint là dao động bình thường của công việc hằng ngày, chưa phải tín hiệu. Chỉ khi hai đường tách nhau rõ và kéo dài, team mới có cơ sở bàn với product owner chuyện thêm hoặc bớt phạm vi.
- Thêm story giữa sprint khi chưa có tín hiệu rõ làm lung lay cam kết của sprint.

### Vì sao đáp án đúng: C. Tiếp tục làm theo kế hoạch và tiếp tục theo dõi
- Tiến độ **đúng kế hoạch** thì việc hợp lý là làm tiếp và xem burndown mỗi ngày.
- B (cắt story ưu tiên thấp) là việc xử lý khi **chậm**, đề không cho thấy chậm.
- D cũng nói "continue" nhưng gán một **lý do không có căn cứ** (tiến độ cho thấy có vùng đệm). Hành động đúng mà lý do sai thì vẫn là đáp án sai.

### Cách tự kiểm lần sau
Nhìn burndown, hỏi: hai đường có **tách nhau rõ** không, và đã đủ nhiều ngày chưa? Gần như trùng nhau thì đáp án là "tiếp tục và theo dõi".
