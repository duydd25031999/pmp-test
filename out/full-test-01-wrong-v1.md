# full-test-01: các câu sai lượt 1 (105 câu)

## Question 2

### Đề

The project manager is 6 months into a multi-million-dollar project. The latest analysis shows a **CPI of 1.5** and an **SPI of 0.6**. What should she do?

- A. Replace one of the higher paid team members with a lower-salaried employee
- B. Inform the customer that you are extending the delivery date for the project
- C. **Nothing**. The analysis shows the project is on budget and on schedule
- D. Consider **crashing the project schedule**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
CPI 1,5 (đang dưới ngân sách) nhưng SPI 0,6 (trễ tiến độ nghiêm trọng): PM cần **xử lý chậm tiến độ bằng cách dùng phần ngân sách còn dư**.

### Loại bẫy
Lỗi kiến thức (đọc sai ý nghĩa chỉ số). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: C. Không làm gì, dự án đúng ngân sách và đúng tiến độ
- CPI > 1 là **tốt** (tiêu ít hơn kế hoạch), nhưng SPI < 1 là **xấu** (làm chậm hơn kế hoạch). SPI 0,6 nghĩa là mới làm được khoảng 60% khối lượng đáng ra phải xong.
- Chỉ nhìn CPI mà bỏ qua SPI nên kết luận "ổn cả hai".

### Vì sao đáp án đúng: D. Cân nhắc crashing lịch trình
- Crashing = thêm nguồn lực để rút ngắn tiến độ, **đổi lấy chi phí tăng**. Dự án đang tiêu ít hơn kế hoạch nên có dư địa tiền để làm việc này.
- A (thay người lương cao bằng người lương thấp) không cải thiện tiến độ. B (báo khách dời ngày giao) là bỏ cuộc quá sớm: chưa thử nén lịch đã xin lùi.

---

## Question 4

### Đề

A company is experiencing exponential growth and will soon run out of space in their current production facility. A **needs assessment has been completed** to evaluate alternatives. One of the options to support future growth is to **build an expansion** on to their existing production facility. What should the company do next?

- A. **Understand the business goals and objectives** to recommend proposals
- B. Perform the processes within the Initiating Process Group
- C. **Prepare the business case and benefits management plan**
- D. Collect requirements and develop the project management plan


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Needs assessment đã xong, đã có phương án cụ thể: bước kế tiếp là **biến phương án thành business case** để có cơ sở duyệt dự án.

### Loại bẫy
Bẫy **nhìn lại quá khứ** (làm lại bước đã xong). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: A. Hiểu mục tiêu kinh doanh để đề xuất các phương án
- Việc "hiểu mục tiêu kinh doanh, đề xuất phương án" chính là **nội dung của needs assessment**, mà đề nói đã hoàn thành.
- Chọn A là quay lại bước trước.

### Vì sao đáp án đúng: C. Lập business case và benefits management plan
- Trình tự: **needs assessment → business case (+ benefits management plan) → duyệt → project charter (Initiating)**.
- B (chạy Initiating) và D (thu thập yêu cầu, lập PM plan) là nhảy cóc: chưa có business case được duyệt thì chưa có dự án để khởi tạo hay lập kế hoạch.

---

## Question 5 (*)

### Đề

You are halfway through a project, which has experienced several setbacks due to unanticipated problems. Based on recent feedback, you are concerned that **critical support for the project among key stakeholders is eroding**. You want to bring the stakeholders together for a meeting to address any concerns and **rebuild support** for the project. Which of the following meetings would be the most beneficial for the key stakeholders to attend?

- A. **Change control meeting**
- B. **Iteration retrospective**
- C. Celebration meeting
- D. Customer wrap-up meeting


> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) stakeholders together for a meeting to address any concerns
> `why_best`: retrospective

### Câu hỏi thực chất là gì?
Dự án gặp trục trặc và stakeholder mất niềm tin: PM cần **một cuộc họp mở để nhìn lại chuyện gì đã xảy ra, lắng nghe lo ngại và cùng cam kết cải tiến** (không phải họp duyệt thay đổi).

### Loại bẫy
Bẫy **dùng sai công cụ** (họp có mục đích khác).

### Câu trả lời của tôi: A. Họp kiểm soát thay đổi (change control meeting)
- Họp này chỉ để **duyệt hoặc từ chối change request**. Mục đích của đề (giải tỏa lo ngại, xây lại niềm tin) không nằm trong chức năng đó.

### Vì sao đáp án đúng: B. Iteration retrospective
- Retrospective là buổi họp để **nhìn lại điều đã làm tốt, điều trục trặc và cải tiến tiếp theo**. Mời stakeholder chủ chốt dự là cách minh bạch để lấy lại niềm tin.
- C (họp ăn mừng) không hợp khi dự án đang gặp sự cố. D (customer wrap-up) là họp tổng kết cuối dự án, mà dự án mới đi nửa đường.

---

## Question 6

### Đề

You are leading an off-grid housing construction project. Each of the ten homes in the development will have solar shingles to generate energy and a novel energy storage system. The performing organization is highly experienced with traditional construction methods, but this is their **first project to incorporate energy generation and storage**. How might you best support **continuous improvement** efforts throughout the project?

- A. Utilize an incremental project management approach for the development of the homes and **hold a project retrospective**
- B. Build all of the homes concurrently using a predictive approach and update the lessons learned register continuously
- C. **Construct the homes sequentially using a predictive model and hold a retrospective after the completion of each home**
- D. Review the lessons learned repository during project planning and apply the knowledge gained during project execution


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Công nghệ hoàn toàn mới với tổ chức, xây 10 căn giống nhau: cách tốt nhất để **học từ căn này rồi áp dụng sang căn sau** là gì?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** ("incremental", "retrospective" nghe đúng tinh thần cải tiến). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: A. Cách tiếp cận incremental và tổ chức một project retrospective
- "**a** project retrospective" là **một lần** (thường ở cuối dự án): bài học đến quá muộn để áp dụng cho 10 căn.
- Đề nói tổ chức giỏi xây truyền thống, nên không có lý do đổi sang incremental, vấn đề chỉ là **công nghệ mới**.

### Vì sao đáp án đúng: C. Xây tuần tự bằng predictive, họp retrospective sau mỗi căn
- Xây **tuần tự** thì bài học của căn 1 áp dụng được ngay cho căn 2, 3... Họp retrospective **sau mỗi căn** là cải tiến liên tục theo đúng nghĩa.
- B (xây đồng thời) không cho cơ hội học giữa các căn. D (xem lại lessons learned cũ) vô ích vì đây là **dự án đầu tiên** có công nghệ này, chưa có bài học cũ nào.

---

## Question 11

### Đề

Four vendors have responded to a bid request on your project. Which of the following vendors should you select based on the **expected monetary value (EMV)**?

- A. Vendor 3 with a 75% probability of success and profit of $18,000
- B. Vendor 1 with an 80% probability of success and profit of $20,000
- C. **Vendor 2 with a 90% probability of success and profit of $19,000**
- D. Vendor 4 with an 85% probability of success and profit of $20,000


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Tính **EMV = xác suất × lợi nhuận** cho từng nhà thầu, chọn số lớn nhất.

### Loại bẫy
Lỗi tính toán (bốn kết quả sát nhau). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: D. Vendor 4 (85%, $20.000)
- 0,85 × 20.000 = **$17.000**, thấp hơn Vendor 2 chỉ $100. Dễ chọn nhầm vì lợi nhuận $20.000 nhìn "to" nhất.

### Vì sao đáp án đúng: C. Vendor 2 (90%, $19.000)
- Vendor 2: 0,90 × 19.000 = **$17.100**. Các vendor còn lại: Vendor 1 = $16.000; Vendor 3 = $13.500; Vendor 4 = $17.000.
- Quy tắc: câu hỏi EMV thì **luôn nhân ra từng đáp án**, đừng chọn theo con số lớn nhất.

---

## Question 13

### Đề

You are leading a software development project for a client. Due to unstable requirements, you have elected to use a **change-driven life cycle**. You are currently facilitating an **iteration planning meeting** with the product owner and the development team. What should you do as part of the meeting?

- A. **Make sure the scope of the iteration is fixed**
- B. **Review the product increment** and get feedback
- C. Recommend improvements for the next iteration
- D. Control the scope to prevent scope creep


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đang ở buổi **iteration planning** (đầu iteration): việc nào thuộc về buổi họp này?

### Loại bẫy
Bẫy **từ khóa** (nhầm các buổi họp agile với nhau). Gợi ý mã `error`: R1.

### Câu trả lời của tôi: B. Xem lại product increment và lấy phản hồi
- Đây là việc của **iteration review (demo)** ở **cuối** iteration, không phải của buổi planning.
- C (đề xuất cải tiến cho iteration sau) là việc của **retrospective**.

### Vì sao đáp án đúng: A. Đảm bảo phạm vi của iteration được chốt cố định
- Planning chọn các mục từ backlog vào iteration và **chốt phạm vi trong lúc iteration chạy**. Thay đổi mới được đưa vào backlog cho iteration sau.
- D (kiểm soát scope creep) là cách nghĩ predictive; agile xử lý thay đổi bằng việc xếp lại backlog chứ không "kiểm soát" kiểu change control.

---

## Question 14 (*)

### Đề

A project manager has been communicating with **10 stakeholders** regularly. Last week **2 more stakeholders** were identified and added to the communications management plan. What is the number of potential communication channels?

- A. 66
- B. **78**
- C. 55
- D. **12**


> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) potential communication channels
> `why_best`: 10 + 2

### Câu hỏi thực chất là gì?
Tính số kênh giao tiếp **n(n−1)/2**, trong đó n gồm cả **PM**.

### Loại bẫy
Lỗi tính toán (quên đếm PM). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: D. 12
- 12 chỉ là số stakeholder, không phải số **kênh** giao tiếp (mỗi cặp người một kênh).

### Vì sao đáp án đúng: B. 78
- 10 + 2 = 12 stakeholder, cộng PM = **13 người**: 13 × 12 ÷ 2 = **78**.
- A (66) là kết quả khi **quên đếm PM** (12 × 11 ÷ 2). Đây là chỗ PMI hay đặt bẫy: PM cũng là một đầu kênh.

---

## Question 15

### Đề

Customer requirements for the new application to be developed by an agile team **limit the technology choices to only two approaches**. The team members are **not familiar with any of them** and ask the scrum master for advice. Which of the following should the scrum master recommend to select the best approach?

- A. Exploratory testing
- B. **An architectural spike**
- C. **Prototyping**
- D. A risk-based spike


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Team chưa biết hai công nghệ nào dùng được: cần **một nghiên cứu ngắn có giới hạn thời gian để so sánh phương án kỹ thuật**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (prototyping nghe giống "thử nghiệm"). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: C. Prototyping
- Prototype dùng để **lấy phản hồi về yêu cầu, giao diện** từ người dùng, không phải để chọn kiến trúc.

### Vì sao đáp án đúng: B. Architectural spike
- **Spike** là nghiên cứu ngắn, có timebox, để trả lời câu hỏi kỹ thuật. **Architectural spike** dùng khi phải chọn giữa các hướng kỹ thuật/kiến trúc, đúng với "chọn một trong hai công nghệ".
- D (risk-based spike) dùng để **tìm hiểu một rủi ro** cụ thể. A (exploratory testing) là kiểm thử, không liên quan.

---

## Question 16

### Đề

A project has **short iterative planning and executing cycles** where the requirements are progressively elaborated. The key stakeholders are continuously involved and provide frequent feedback allowing the team to respond to changes more quickly. What is the best way for the project manager to **manage quality** in this type of project environment?

- A. **By using the quality control matrix**
- B. By conducting periodic quality audits
- C. **By scheduling regular retrospectives**
- D. By using the Validate Scope process


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Môi trường lặp ngắn, phản hồi liên tục: chất lượng được quản lý bằng **vòng cải tiến liên tục** nào?

### Loại bẫy
Bẫy **dùng công cụ của predictive cho dự án agile**. Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Dùng quality control matrix
- Công cụ kiểu "ma trận kiểm soát" thuộc lối làm có kế hoạch cố định từ đầu, không hợp môi trường yêu cầu thay đổi liên tục.

### Vì sao đáp án đúng: C. Lên lịch retrospective đều đặn
- Agile quản lý chất lượng bằng **kiểm tra liên tục (feedback từ stakeholder) và retrospective** để cải tiến quy trình sau mỗi iteration.
- B (audit định kỳ) và D (Validate Scope) thiên về cách làm kiểm tra theo giai đoạn của predictive.

---

## Question 17 (*)

### Đề

A project manager is developing the communications management plan. She has **determined which stakeholders need what information and how often** she will distribute the various reports. **What else** should the project manager do as part of this process?

- A. **Measure the effectiveness of the communications**
- B. **Determine how the information will be transmitted**
- C. Submit a change request to update the communications management plan
- D. Determine the information needs of the stakeholders


> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - B) information will be transmitted
> `why_best`: Measure the effectiveness

### Câu hỏi thực chất là gì?
Đang **lập** kế hoạch truyền thông: đã có "ai cần gì, bao lâu một lần", còn thiếu **cách thức gửi**.

### Loại bẫy
Bẫy **nhảy cóc** (việc của giai đoạn sau).

### Câu trả lời của tôi: A. Đo hiệu quả của việc truyền thông
- Đo hiệu quả là việc của **thực thi/giám sát** (Manage/Monitor Communications), khi kế hoạch đã chạy. Kế hoạch còn chưa xong.

### Vì sao đáp án đúng: B. Xác định thông tin sẽ được truyền bằng cách nào
- Kế hoạch truyền thông cần đủ: **cái gì, cho ai, khi nào/tần suất, bằng cách nào**. Đề đã cho "ai" và "tần suất", còn thiếu "phương thức".
- D (xác định nhu cầu thông tin) đề nói đã xong. C (change request) vô nghĩa vì kế hoạch đang soạn, chưa là baseline.

---

## Question 18

### Đề

A member of an agile project team gathered data about the project and discovered an opportunity for improvement. The team member thinks that a **change to the process used by the team** to develop the product of the project would improve team performance. The team member approaches the **scrum master** for advice on the best way to implement the change. What advice can the scrum master give to the team member?

- A. Send an email to the functional manager to report the findings and ask for permission to make the change
- B. **Submit a change request, wait for the approval of the change control board**, and implement the change
- C. **Inform the team of the opportunity for improvement and, if the team supports it, implement the change**
- D. Make the change, see what happens, then report the results during the upcoming retrospective meeting


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Cải tiến **quy trình làm việc của chính team agile**: ai quyết định?

### Loại bẫy
Bẫy **dùng quy trình của predictive** (change request, CCB). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: B. Nộp change request, chờ CCB duyệt rồi thực hiện
- Change request dành cho thay đổi **baseline** của dự án. Quy trình làm việc nội bộ của team agile **không phải baseline**.
- Team agile là **tự tổ chức (self-organizing)**: họ có quyền chỉnh quy trình của mình.

### Vì sao đáp án đúng: C. Báo cho team, nếu team ủng hộ thì thực hiện
- Quyết định mang tính **tập thể của team**, nhanh, không qua cấp trên.
- D (cứ làm rồi báo ở retrospective) thiếu sự đồng thuận. A (xin phép functional manager) sai cấp.

---

## Question 22

### Đề

A project manager is assigned to an agile software development project for a large banking corporation. With the project just getting underway, the project manager has learned about **new hacking tactics** that present a **potential threat to regulatory compliance** for the project. What should the project manager do **next**?

- A. Submit a change request to update the risk management plan
- B. **Analyze the consequences of non-compliance**
- C. Develop a cumulative flow diagram
- D. **Review the risks during the project retrospective**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Vừa biết một **mối đe dọa mới** đối với tuân thủ quy định: bước tiếp theo là **hiểu mức độ hậu quả**.

### Loại bẫy
Bẫy **trì hoãn / nhìn lại quá khứ** (retrospective là họp định kỳ, không phải nơi xử lý rủi ro đang nổi lên). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: D. Xem lại các rủi ro ở retrospective
- Dự án vừa bắt đầu, rủi ro đã **xuất hiện ngay bây giờ**. Chờ đến retrospective là chậm.

### Vì sao đáp án đúng: B. Phân tích hậu quả của việc không tuân thủ
- Bước đầu của xử lý rủi ro tuân thủ là **hiểu hậu quả (phạt, đình chỉ, mất uy tín)** để biết mức ưu tiên và cách ứng phó.
- A (change request cập nhật risk management plan) là nhảy cóc. C (cumulative flow diagram) không liên quan rủi ro.

---

## Question 23

### Đề

You are preparing for an upcoming software development project. The project will be **initiated and planned using a predictive approach**, while the development team will use **Kanban**. A budget has been established for training, and you need to determine how to allocate those funds. What is your best course of action?

- A. Send the development team to a seminar on maximizing WIP
- B. **Provide training to transform T-shaped people into I-shaped people**
- C. Train the team on how to best prioritize the features to be developed
- D. **Deliver training to convert I-shaped people into T-shaped people**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Team làm Kanban cần người **đa kỹ năng** để dòng công việc không bị nghẽn: chọn khóa đào tạo nào?

### Loại bẫy
Không hiểu lựa chọn (đọc ngược chiều **I → T**). Gợi ý mã `error`: R1.

### Câu trả lời của tôi: B. Biến người T-shaped thành I-shaped
- **I-shaped** = chuyên sâu một kỹ năng. **T-shaped** = chuyên sâu một kỹ năng và biết rộng nhiều kỹ năng khác. Lựa chọn B đi **ngược** hướng cần thiết (làm người ta hẹp lại).

### Vì sao đáp án đúng: D. Đào tạo biến I-shaped thành T-shaped
- Kanban muốn việc chảy đều: ai rảnh thì hỗ trợ chỗ nghẽn, nên cần nhiều người **làm được hơn một loại việc**.
- A sai: Kanban **giới hạn WIP**, không "tối đa hóa" WIP. C (xếp ưu tiên tính năng) là việc của product owner, không phải đào tạo team.

---

## Question 24

### Đề

You have been assigned to lead an initiative for which the **business case has not been sufficiently made** to get approval to initiate a hybrid project. In some of the past projects, teams **realized too late** into project execution that **no one in the company had the skills** needed to build some of the features, so it was developed by a contractor, resulting in cost overruns. What would you do differently in your assignment to avoid cost overruns?

- A. Encourage team knowledge sharing
- B. Use burndown charts for reporting
- C. **Start with a proof of concept**
- D. **Develop a project charter**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Business case chưa đủ vững, có nguy cơ thiếu kỹ năng: làm gì **sớm** để kiểm chứng tính khả thi và phát hiện khoảng trống kỹ năng?

### Loại bẫy
Bẫy **nhảy cóc** (project charter cần business case đã được chấp thuận). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: D. Lập project charter
- Charter chỉ có thể lập khi dự án **đã được duyệt**. Đề nói business case **chưa đủ** để được duyệt.
- Charter cũng không giúp phát hiện ai thiếu kỹ năng gì.

### Vì sao đáp án đúng: C. Bắt đầu bằng proof of concept (PoC)
- PoC là bản thử nhỏ để kiểm chứng ý tưởng có làm được không. Làm sớm thì **lộ ngay thiếu kỹ năng/công nghệ**, tránh bất ngờ giữa chừng gây vượt ngân sách.
- A (chia sẻ kiến thức) vô ích nếu **không ai** có kỹ năng đó. B (burndown chart) chỉ báo cáo tiến độ.

---

## Question 26

### Đề

A senior executive suggests initiating a project to replace a significant portion of the company's labor force with an automated production line. **Other company executives are skeptical** that this approach is the best way to increase profit margins and wonder if they are ready to sponsor such an effort. What is the **first thing** that should be done in this scenario?

- A. Consulting with the project management office
- B. **Performing a needs assessment**
- C. Providing a project manager with the authority to apply organizational resources
- D. **Appointing a project sponsor to create a project charter**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Mới có ý tưởng, ban lãnh đạo còn nghi ngờ: **việc đầu tiên** là kiểm tra xem nhu cầu có thật không.

### Loại bẫy
Bẫy **nhảy cóc**. Gợi ý mã `error`: R2.

### Câu trả lời của tôi: D. Chỉ định sponsor để lập project charter
- Charter chỉ lập khi đã có business case được duyệt. Ở đây lãnh đạo còn **chưa tin** ý tưởng này đúng.

### Vì sao đáp án đúng: B. Thực hiện needs assessment
- Thứ tự: **needs assessment → business case → charter**. Needs assessment trả lời "vấn đề/cơ hội này có thật và đáng giải quyết không".
- A (hỏi PMO) và C (cấp quyền cho PM) đều **sớm**: chưa chắc có dự án thì chưa có PM.

---

## Question 27

### Đề

The project team reports that they have finished creating the **requirements management plan, the requirements documentation, and the requirements traceability matrix**. The team informs that they are going to start working on the project **work breakdown structure** (WBS) next. What has the project team forgotten to do?

- A. Complete the project management plan
- B. **Perform the Validate Scope process**
- C. **Create the project scope statement**
- D. Update the lessons learned register


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đã xong Collect Requirements, sắp làm WBS: **bước nằm giữa** là gì?

### Loại bẫy
Lỗi kiến thức về thứ tự quy trình. Gợi ý mã `error`: R3.

### Câu trả lời của tôi: B. Thực hiện Validate Scope
- Validate Scope là quy trình **Monitoring & Controlling**: khách hàng nghiệm thu **sản phẩm bàn giao**. Chưa có WBS nên chưa có gì để nghiệm thu.

### Vì sao đáp án đúng: C. Lập project scope statement
- Thứ tự Scope: Plan Scope Management → Collect Requirements → **Define Scope (scope statement)** → Create WBS → ...
- Scope statement mô tả sản phẩm, deliverable, tiêu chí chấp nhận và giới hạn, là đầu vào để tạo WBS.

---

## Question 29

### Đề

After reviewing proposals for a large-scale product development project, **vendors X and Y are equally qualified** to deliver both the hardware and software. The project manager believes the **hardware should be developed with a traditional** project management approach, but the **software might be better suited to an agile** framework. What is the best course of action?

- A. **Contract with either vendor X or vendor Y for both hardware and software and utilize a master services agreement**
- B. Contract with vendor X for both hardware and software and require an agile framework for the entire project
- C. **Contract with vendor X for hardware, with vendor Y for software** and use the appropriate methodology for each
- D. Contract with vendor Y for both hardware and software and require a waterfall approach for the entire project


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Hai nhà thầu **ngang nhau**, một sản phẩm cần hai phương pháp: cách ký hợp đồng nào **vừa linh hoạt vừa đơn giản**?

### Loại bẫy
Bẫy **làm phức tạp hóa**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: C. Tách hợp đồng: X làm phần cứng, Y làm phần mềm
- Chia hai nhà thầu **tăng chi phí điều phối và rủi ro tích hợp** giữa phần cứng và phần mềm, trong khi đề nói **cả hai đều đủ khả năng làm trọn gói**.

### Vì sao đáp án đúng: A. Một nhà thầu làm cả hai, dùng master services agreement (MSA)
- MSA là hợp đồng khung; mỗi phần (cứng/mềm) có **SOW hoặc work order riêng** với phương pháp riêng (traditional cho phần cứng, agile cho phần mềm).
- B và D ép **một** phương pháp cho cả dự án, trái với nhận định của PM.

---

## Question 30

### Đề

You and the project management team have been vigilant about observing different aspects of the project to ensure the project is progressing as planned. Currently, you are **using performance data generated during project execution** to determine if the **status of overall project risk has changed**, if the project assumptions are still valid, if **contingency reserves** for cost or schedule require modification, and if project strategy remains valid. What process are you performing?

- A. **Plan Risk Management**
- B. Identify Risks
- C. Plan Risk Responses
- D. **Monitor Risks**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đang dùng **dữ liệu hiệu suất khi thực thi** để kiểm tra rủi ro, giả định, dự phòng: quy trình nào?

### Loại bẫy
Lỗi nhận diện nhóm quy trình (Monitoring & Controlling). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Plan Risk Management
- Plan Risk Management là quy trình **lập kế hoạch** (cách quản lý rủi ro), diễn ra từ đầu, không dùng dữ liệu hiệu suất.

### Vì sao đáp án đúng: D. Monitor Risks
- Dấu hiệu nhận biết: "performance data", "rủi ro tổng thể có thay đổi không", "giả định còn đúng không", "contingency reserve có cần chỉnh không": đây là các **đầu ra/hoạt động của Monitor Risks**.
- B (Identify Risks) tìm rủi ro mới; C (Plan Risk Responses) lập đối phó.

---

## Question 31

### Đề

To better use existing knowledge and to create new knowledge for a project, the project manager is looking for ways to **identify any knowledge gaps**. Which of the following would help the project manager the most to complete this process?

- A. To-complete performance index
- B. Bid documents
- C. **Quality metrics**
- D. **Resource breakdown structure**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Muốn tìm **khoảng trống kiến thức** (Manage Project Knowledge): tài liệu nào cho biết cần những kỹ năng/vai trò gì?

### Loại bẫy
Lỗi kiến thức (đầu vào của Manage Project Knowledge). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: C. Quality metrics
- Quality metrics mô tả **thuộc tính sản phẩm cần đo** (độ tin cậy, số lỗi), không cho biết team thiếu kiến thức gì.

### Vì sao đáp án đúng: D. Resource breakdown structure (RBS)
- RBS liệt kê **loại nhân lực, kỹ năng, thiết bị** dự án cần. Đối chiếu với năng lực của team hiện có thì thấy **khoảng trống kiến thức**.
- A (TCPI) là chỉ số chi phí. B (bid documents) thuộc mua sắm.

---

## Question 34

### Đề

You have been provided a list of concerns some stakeholders have with your project. You meet with them to address the concerns in hopes of gaining their support and cooperation. You pay close attention by **actively and effectively listening**. You focus on each person's input to ensure you are aware of and are taking all perspectives into consideration. You then **clearly articulate your point and your position and ask for their support**. Which tool or technique best describes the skills you are using?

- A. **Influencing**
- B. **Emotional intelligence**
- C. Conflict management
- D. Team performance assessments


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Lắng nghe rồi **trình bày quan điểm và xin sự ủng hộ**: đây là kỹ năng nào?

### Loại bẫy
Bẫy **từ khóa trong đề** ("listening" kéo sang Emotional intelligence). Gợi ý mã `error`: R4.

### Câu trả lời của tôi: B. Emotional intelligence
- Lắng nghe là một phần của EI, nhưng đề còn mô tả bước **"trình bày vị trí của mình và xin ủng hộ"**, mục tiêu là **thuyết phục**.

### Vì sao đáp án đúng: A. Influencing
- Influencing (gây ảnh hưởng) gồm: lắng nghe chủ động, xem xét mọi quan điểm, rồi **nêu rõ lập trường để có được sự ủng hộ và hợp tác**.
- C (conflict management) cần có xung đột, đề chỉ có "lo ngại". D là kỹ thuật đánh giá team, không liên quan.

---

## Question 35

### Đề

A project manager is developing a quality management plan for a project to design a medical device. Given the nature of the product, quality will play a vital role. Additionally, the **acceptance criteria** for the project deliverables will have a direct impact on quality standards. The project manager wants to gain an understanding of the acceptance criteria. What document should the project manager review for this purpose?

- A. **The requirements management plan**
- B. The acceptance criteria register
- C. The project charter
- D. **The scope statement**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Muốn biết **tiêu chí chấp nhận** của sản phẩm: tài liệu nào ghi?

### Loại bẫy
Lỗi kiến thức (tài liệu nào chứa gì). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Requirements management plan
- Tài liệu này mô tả **cách quản lý yêu cầu** (lập, theo dõi, báo cáo), không chứa tiêu chí chấp nhận.

### Vì sao đáp án đúng: D. Scope statement
- Project scope statement ghi **mô tả phạm vi, deliverable, tiêu chí chấp nhận, loại trừ, giả định, ràng buộc**.
- B (acceptance criteria register) **không có** trong PMBOK. C (project charter) chỉ có mức cao.

---

## Question 36

### Đề

A scheduling error occurred on a construction project that you are managing. The painting contractors arrived as scheduled, but the drywall was not yet finished. As the project manager, you want to know **who was responsible for scheduling the contractors and who should be held accountable**. What tool or technique is most helpful in this situation?

- A. **Resource management plan**
- B. Hierarchical charts
- C. **Responsibility assignment matrix**
- D. Project organization charts


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Muốn biết **ai chịu trách nhiệm (responsible) và ai chịu trách nhiệm giải trình (accountable)** cho từng việc: dùng công cụ nào?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (plan "có chứa" vai trò nên dễ chọn). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: A. Resource management plan
- Plan này mô tả cách ước tính, huy động, quản lý nguồn lực, **không phải công cụ** đối chiếu "ai làm gì".

### Vì sao đáp án đúng: C. Responsibility assignment matrix (RAM/RACI)
- RAM kết hợp **công việc × người** và ghi rõ vai trò **R**esponsible, **A**ccountable, **C**onsulted, **I**nformed.
- B, D chỉ cho biết **cơ cấu tổ chức, báo cáo cho ai**, không gán trách nhiệm theo từng việc.

---

## Question 37

### Đề

An agile coach is leading an iteration planning meeting, which is being **dominated by a highly respected senior developer**. The agile coach is concerned that the senior developer might be exerting too much influence and **overcommitting the team**. What is the best course of action for the agile coach?

- A. Reduce the story points to avoid over-commitment
- B. Do not interfere as the iteration plan is determined by the team
- C. **Address the situation during the next project retrospective**
- D. **Suggest that the team holds a round of fist-of-five voting**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Planning đang diễn ra, người giỏi nhất đang **áp đảo**: agile coach làm gì **ngay lúc này** để tiếng nói của cả team được nghe?

### Loại bẫy
Bẫy **nhìn lại quá khứ** (để đến retrospective thì cam kết sai đã chốt). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: C. Nêu vấn đề ở retrospective kế tiếp
- Đến lúc đó team **đã cam kết quá sức** cho iteration này rồi.

### Vì sao đáp án đúng: D. Mời team bỏ phiếu fist-of-five
- Fist-of-five cho **mọi người giơ tay cùng lúc** (0 đến 5 ngón) để thể hiện mức ủng hộ, giảm ảnh hưởng của một người nói to.
- B (không can thiệp) sai: coach là **người điều phối**. A (giảm story point) là việc của team ước lượng, không phải coach.

---

## Question 38

### Đề

A scrum master is working with stakeholders to develop the project vision for inclusion in the project charter and wants to ensure that regulatory compliance measures are incorporated into the project requirements. How might the scrum master **analyze the consequences of non-compliance**?

- A. Lead a round of planning poker
- B. Conduct a t-shirt sizing exercise
- C. **Facilitate a project post-mortem**
- D. **Play a session of "remember the future"**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đang ở **đầu** dự án, muốn **hình dung hậu quả** nếu không tuân thủ quy định: dùng kỹ thuật nào?

### Loại bẫy
Bẫy **nhìn lại quá khứ** (post-mortem chỉ dùng khi dự án đã xong). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: C. Post-mortem
- Post-mortem phân tích sự việc **đã xảy ra**. Dự án chưa chạy thì chưa có gì để mổ xẻ.

### Vì sao đáp án đúng: D. Chơi "remember the future"
- Đây là trò chơi cộng tác của agile: mọi người **tưởng tượng tương lai** (ví dụ dự án thất bại vì vi phạm quy định) rồi kể lại điều gì đã xảy ra, giúp thấy trước hậu quả.
- A (planning poker) và B (t-shirt sizing) là kỹ thuật **ước lượng**.

---

## Question 40

### Đề

You have joined a project in which requirements are **elaborated at several intervals** during delivery, and the delivery is **divided into subsets** of the overall product. **Change is incorporated at periodic intervals**, and risk and cost are controlled by progressively elaborating the plans with new information. Key stakeholders are regularly involved. What development approach is used on your project?

- A. Predictive
- B. **Agile**
- C. **Hybrid**
- D. Periodic


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đặc điểm của đề **trộn** iterative (làm rõ yêu cầu từng đợt) và incremental (giao theo từng phần): đây là cách tiếp cận nào?

### Loại bẫy
Lỗi kiến thức (đặc điểm từng loại vòng đời). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: B. Agile
- Agile: yêu cầu được làm rõ **thường xuyên**, giao **các phần nhỏ, rất thường xuyên**, thay đổi liên tục.
- Đề chỉ nói "khoảng thời gian định kỳ" và "tập con của sản phẩm", mức độ chưa đạt tính chất agile hoàn toàn.

### Vì sao đáp án đúng: C. Hybrid
- Kết hợp **iterative** (yêu cầu làm rõ qua nhiều lượt) và **incremental** (giao theo từng phần) và quản lý rủi ro, chi phí bằng cách lập kế hoạch tinh dần: đó là **hybrid**.
- A (predictive) yêu cầu cố định từ đầu nên loại ngay.

---

## Question 41

### Đề

The project team has just completed its fourth sprint. As part of the Control Costs process, you determine that the team's **average velocity is 25 points per sprint**, and the team has **earned 1/3 of the total number of story points** required to complete the entire project. The average cost per story point is $575. What is the **estimate to complete the remaining work**?

- A. **$14,375**
- B. **$115,000**
- C. $57,500
- D. $172,500


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Tính **ETC** cho **phần việc còn lại** (2/3 dự án), không phải cho một sprint.

### Loại bẫy
Lỗi tính toán. Gợi ý mã `error`: R2.

### Câu trả lời của tôi: A. $14.375
- 25 điểm × $575 = $14.375 là chi phí của **một sprint**, không phải của toàn bộ phần còn lại.

### Vì sao đáp án đúng: B. $115.000
- 4 sprint × 25 = **100 điểm đã xong = 1/3 tổng** → tổng = 300 điểm → **còn 200 điểm**.
- ETC = 200 × $575 = **$115.000**.

---

## Question 43

### Đề

You are leading a meeting with the project sponsor and key stakeholders to review the recently completed project management plan. The goal of the meeting is to establish a common understanding of the plan, answer any questions or concerns, and gain formal approval of the project management plan. Which of the following interpersonal and team skills is the **least beneficial** to the project manager to use to achieve the meeting's goal?

- A. Meeting management
- B. Conflict management
- C. **Facilitation**
- D. **Team building**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đề hỏi kỹ năng **ít hữu ích nhất** (dạng câu "least") cho buổi họp xin phê duyệt PM plan.

### Loại bẫy
Hiểu nhầm đề: bỏ qua từ **"least"**. Gợi ý mã `error`: R2.

### Câu trả lời của tôi: C. Facilitation
- Facilitation giúp buổi họp đạt mục tiêu chung (hiểu thống nhất, phê duyệt). Đây là kỹ năng **rất hữu ích** ở đây, nên không thể là câu "ít hữu ích nhất".

### Vì sao đáp án đúng: D. Team building
- Mục tiêu họp là **thống nhất và phê duyệt kế hoạch** với sponsor và stakeholder chính, không phải gắn kết đội nhóm.
- A (meeting management) và B (conflict management, xử lý bất đồng về kế hoạch) đều phục vụ trực tiếp mục tiêu này.
- Mẹo: gặp "least/NOT/EXCEPT" thì **gạch chân** trước khi đọc đáp án.

---

## Question 44

### Đề

Midway into an iteration, an agile team faces a **minor technical issue**. One of the team members recalls that the agile **coach is an expert** in the field from her past experience as a senior developer. The team requests that the coach help resolve the issue. What should the agile coach do first?

- A. **Help the team resolve the issue**
- B. Consult with the product owner
- C. **Let the team resolve the issue**
- D. Resolve the issue for the team


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Vấn đề **nhỏ**, team vừa nhờ coach: coach nên **trao quyền** cho team trước hay giải quyết hộ?

### Loại bẫy
Bẫy **chi tiết gây nhiễu** (coach là chuyên gia nên dễ thấy mình nên giúp). Gợi ý mã `error`: R4.

### Câu trả lời của tôi: A. Giúp team giải quyết
- Coach là **servant leader**, vai trò là **tạo điều kiện** để team tự giải quyết. Vấn đề nhỏ, team hoàn toàn có thể tự làm.
- Nhảy vào giúp dễ khiến team **phụ thuộc** vào coach về sau.

### Vì sao đáp án đúng: C. Để team tự giải quyết
- Nguyên tắc agile: **team tự tổ chức**. Coach chỉ hỗ trợ khi team **thật sự bế tắc**.
- D (giải quyết hộ) còn tệ hơn A. B (hỏi PO) là sai cấp vì vấn đề kỹ thuật không thuộc trách nhiệm PO.

---

## Question 46

### Đề

As project execution begins, the project manager acquires the project team and, based on project needs, decides that the team will use Scrum to develop the product of the project. After conducting an assessment of the project team's Scrum skillset, the project manager realizes that according to the **Shu-Ha-Ri model**, the team is **at the Shu level**. What should the project manager recommend to the team?

- A. **Closely follow Scrum ceremonies**
- B. **Modify Scrum to fit the project needs**
- C. Develop a new agile method
- D. Request project termination


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Shu-Ha-Ri: team đang ở mức **Shu** (người mới) thì nên làm gì?

### Loại bẫy
Lỗi kiến thức. Gợi ý mã `error`: R3.

### Câu trả lời của tôi: B. Điều chỉnh Scrum cho phù hợp dự án
- "Điều chỉnh, tùy biến" là mức **Ha** (đã nắm quy tắc, biết phá cách có chủ đích).

### Vì sao đáp án đúng: A. Làm đúng theo các nghi thức Scrum
- **Shu** = tuân theo quy tắc (học theo thầy), **Ha** = hiểu và biến tấu, **Ri** = tự sáng tạo cách mới (đáp án C ứng với mức Ri).
- D (chấm dứt dự án) hoàn toàn không liên quan.

---

## Question 47

### Đề

Two project team members are having a disagreement over how to approach a **minor technical detail**. The project manager has little experience working with them, and **her technical knowledge is limited**. What is the best action for the project manager to take?

- A. Request the human resource department's representative to step in
- B. **Abide by the decision of the most senior team member**
- C. **Avoid being involved in the discussion and decision making**
- D. Stop the discussion and direct the team members to get back to work


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Bất đồng **nhỏ** về một chi tiết kỹ thuật mà PM không rành: PM nên **can thiệp hay để chuyên gia tự giải quyết**?

### Loại bẫy
Bẫy **sai cấp / can thiệp quá mức**. Gợi ý mã `error`: R2.

### Câu trả lời của tôi: B. Làm theo quyết định của người cấp cao nhất
- Chọn người quyết định theo **cấp bậc**, không theo chuyên môn, là cách quyết định không tốt, lại biến PM thành người can thiệp vào việc nhỏ.

### Vì sao đáp án đúng: C. Không tham gia vào thảo luận và quyết định
- Hai người là **chuyên gia kỹ thuật** và vấn đề **nhỏ**, PM cũng không đủ kiến thức: để họ tự giải quyết là cách tôn trọng sự tự chủ của team.
- A (nhờ HR) và D (ra lệnh quay lại làm việc) đều can thiệp quá mức vào một bất đồng bình thường.

---

## Question 48

### Đề

Up until now, your project team has allowed the use of flextime where project team members may take time off during regular business hours and make up the time during the evening hours or weekends. Recently, excessive use of flextime has become a roadblock as some team members are not available when needed. The **team feels they should set a standard** that flextime is only to be used for personal emergencies. How should you handle this situation?

- A. **Submit a change request to update the team charter** based on the team's inputs
- B. Do nothing as the team has already agreed to use flextime for personal emergencies only
- C. Contact the human resources department to update the corporate policies to prohibit flextime
- D. **Discuss the issue with the team and update the team charter accordingly**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Quy tắc làm việc của team (team charter) cần chỉnh: **ai** chỉnh và **bằng cách nào**?

### Loại bẫy
Bẫy **làm quá quy trình** (change request cho thứ không phải baseline). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Nộp change request để cập nhật team charter
- Team charter **không phải baseline** của dự án, không cần qua change control.

### Vì sao đáp án đúng: D. Bàn với team rồi cập nhật team charter
- Team charter là tài liệu **do team tự xây dựng và sở hữu**. Khi thấy luật cũ không hiệu quả, team họp, đồng thuận và **sửa trực tiếp**.
- B (không làm gì) bỏ mặc vấn đề. C (nhờ HR cấm hẳn) đẩy lên cấp tổ chức quá mức.

---

## Question 49

### Đề

You have been assigned to manage an agile project to develop various analytical tools for your company's executive team. **Everyone involved in the project is new to agile** methodologies. After the first few tools are released, the executives are frustrated that the **tools they needed the most are still in the pipeline** for future development. What might you have done differently to avoid this issue?

- A. **Explained that agile focuses on developing the highest-risk features last** to avoid early failure
- B. Colocated the development team to take advantage of osmotic communication
- C. Trained the development team on pair-programming and code refactoring
- D. **Provided the product owner with the training on how to prioritize the product backlog**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Tool quan trọng nhất của khách bị xếp sau: **lỗi nằm ở việc xếp ưu tiên backlog**, và người chịu trách nhiệm là PO.

### Loại bẫy
Không hiểu lựa chọn (đáp án A **sai về nguyên tắc agile**). Gợi ý mã `error`: R1.

### Câu trả lời của tôi: A. Giải thích rằng agile làm các tính năng rủi ro cao nhất sau cùng
- Agile làm **trước** các hạng mục **giá trị cao** (và xử lý sớm rủi ro cao) để học nhanh. "Rủi ro cao nhất **sau cùng**" là nguyên tắc ngược lại.
- Dù đúng thì cũng không giải quyết được việc executive thấy tool họ cần chưa có.

### Vì sao đáp án đúng: D. Đào tạo PO cách xếp ưu tiên product backlog
- PO sở hữu backlog. Mọi người mới với agile nên PO chưa biết xếp theo **giá trị kinh doanh**.
- B (colocate) và C (pair programming, refactoring) là thực hành kỹ thuật, không liên quan thứ tự ưu tiên.

---

## Question 51

### Đề

A project has to procure goods and services from a seller. **Some aspects of the procurement are well-defined up-front while others will be known only after initial deliverables** are validated and accepted. What contracting technique would work best for this procurement?

- A. **Cost plus award fee**
- B. Request for quotation
- C. Procurement audit
- D. **Multi-tiered structure**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Hợp đồng có phần **đã rõ** và phần **chỉ rõ sau khi có kết quả giai đoạn đầu**: cấu trúc hợp đồng nào phù hợp?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** ("cost plus award fee" nghe giống loại hợp đồng). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: A. Cost plus award fee
- Đây là **một loại hợp đồng** với một cách tính tiền cho cả hợp đồng, không phản ánh việc "phần rõ trước, phần rõ sau".

### Vì sao đáp án đúng: D. Multi-tiered structure (cấu trúc nhiều tầng)
- Hợp đồng chia **tầng**: tầng khung (master) cho phần đã rõ, các tầng tiếp theo (mỗi tầng một mức giá/phạm vi) chỉ được chốt khi đã biết thêm. Hay dùng trong **hợp đồng agile**.
- B (RFQ) là tài liệu mời thầu. C (procurement audit) là kiểm tra, không phải cấu trúc hợp đồng.

---

## Question 52 (*)

### Đề

A project team will work in a noisy environment requiring hearing protection. To communicate in this type of environment, your employer has a **mandatory proprietary instant messaging mobile phone application** that will be installed on the phone of every project team member for the duration of the project. The requirement to install this messaging application is an example of which of the following?

- A. **Enterprise environmental factors**
- B. Communication model
- C. **Push communication**
- D. Pull communication


> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) mandatory proprietary instant messaging mobile phone application
> `why_best`: Push

### Câu hỏi thực chất là gì?
Ứng dụng nhắn tin **do công ty bắt buộc**: nó thuộc loại yếu tố gì của dự án?

### Loại bẫy
Bẫy **từ khóa trong đề** ("messaging" kéo sang push communication).

### Câu trả lời của tôi: C. Push communication
- Push nghĩa là **gửi thông tin đến người nhận** (email, thông báo), nói về cách gửi, không phải về **ràng buộc** của tổ chức.

### Vì sao đáp án đúng: A. Enterprise environmental factors (EEF)
- Quy định, hệ thống, công cụ **do tổ chức áp đặt từ bên ngoài dự án** là EEF. Dự án không được chọn khác.
- B (communication model) mô tả cách thông tin truyền đi giữa người gửi và người nhận.

---

## Question 53

### Đề

Gold plating had been an issue with your current software development project. However, you found that ever since instituting daily stand-up meetings, **no more features or functionalities that the customer did not request** have been introduced into the project. What is your best course of action to prevent gold plating for the remainder of the current project and on **future projects**?

- A. Bring up the topic during the project retrospective
- B. **Ensure that the scope management plan includes daily stand-up meetings**
- C. **Capture the best practice in the lessons learned register**
- D. Gold plating adds customer value and should not be prevented


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Daily stand-up đã **giải quyết** gold plating: làm sao để thực hành tốt này **không bị mất** cho phần còn lại của dự án và dự án sau?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (scope management plan nghe đúng chủ đề). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: B. Đưa daily stand-up vào scope management plan
- Scope management plan nói về **cách quản lý phạm vi**, không quy định các nghi thức agile.
- Cách này cũng không giúp **các dự án khác** biết đến thực hành này.

### Vì sao đáp án đúng: C. Ghi thực hành tốt vào lessons learned register
- Lessons learned register là nơi **lưu bài học (tốt và xấu)** để dùng cho phần còn lại của dự án và cho **dự án tương lai**.
- A (nêu ở retrospective) chỉ là thảo luận, chưa lưu lại. D sai vì gold plating là việc **cần ngăn**.

---

## Question 55

### Đề

You are managing a project that is nearing its end. You have been reviewing the project management plan to ensure that all the project work is completed and that the project has met its objectives. The next thing you need to do before moving on to the next project is to complete the **administrative closure** of the project. Which of the following activities **will not be performed** as part of this process?

- A. **Handing over the project deliverables to operations**
- B. **Closing seller contracts**
- C. Transferring the knowledge gained to the lessons learned repository
- D. Measuring stakeholder satisfaction


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đề hỏi việc **KHÔNG** thuộc quy trình Close Project or Phase (dạng câu "not").

### Loại bẫy
Lỗi kiến thức + hiểu nhầm đề. Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Bàn giao deliverable cho vận hành
- Bàn giao sản phẩm cho bộ phận vận hành **là một phần** của Close Project or Phase.

### Vì sao đáp án đúng: B. Đóng hợp đồng với nhà cung cấp
- Đóng hợp đồng thuộc **quy trình mua sắm** (Control Procurements, nơi hoàn tất và đóng hợp đồng), không nằm trong Close Project or Phase.
- C (lưu lessons learned) và D (đo mức hài lòng stakeholder) là hoạt động đóng dự án.

---

## Question 61

### Đề

A software development project is in planning. The planning is done traditionally, but the product will be developed incrementally. The project manager creates a **resource breakdown structure** to identify staffing needs, work assignments, and training required for the team members. The project manager assigns **hierarchical level 1 to individuals in a leading role**.

1. ….. = Data Server

2. ….. = Team space room

3. ….. = Product Owner

4. ….. = Team members

5. ….. = Digital Scrum board

- A. 1.Software 2.Facilities 3.Personnel (level 2) 4.Personnel (level 1) 5.Equipment
- B. **1.Software 2.Facilities 3.Personnel (level 1) 4.Personnel (level 2) 5.Equipment**
- C. 1.Equipment 2.Facilities 3.Personnel (level 2) 4.Personnel (level 1) 5.Software
- D. **1.Equipment 2.Facilities 3.Personnel (level 1) 4.Personnel (level 2) 5.Software**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Ghép từng mục vào đúng **loại nguồn lực** trong RBS: Data server, phòng họp, PO, thành viên team, bảng Scrum điện tử.

### Loại bẫy
Lỗi kiến thức (phân loại nguồn lực). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: B (Data server là Software, Scrum board là Equipment)
- Hai mục này bị **đổi chỗ**. Phần ghép con người và phòng ốc của B đúng.

### Vì sao đáp án đúng: D
- **Data Server** là máy chủ vật lý: **Equipment** (thiết bị). **Digital Scrum board** là ứng dụng: **Software**.
- **Team space room**: Facilities. **Product Owner** giữ vai trò dẫn dắt: Personnel **level 1**. **Team members**: Personnel **level 2**.

---

## Question 62 (*)

### Đề

After completing an iteration, an agile team is planning to hold an iteration review meeting to demonstrate the new product increment developed during the iteration. To ensure that relevant stakeholders are invited, the team is **classifying all project stakeholders according to the type of requirements** the stakeholders are likely to be interested in during the demo.

How should the team classify the stakeholders with regard to their requirements?

1. ….. = Project Sponsors

2. ….. = Project Deliveriables

3. ….. = Data Security Experts

4. ….. = Project Team Members

5. ….. = Project Manager

- A. 1.Organizational Requirements 2.Functional Requirements 3.Non-functional Requirements 4.Whole Picture 5.Technical Requirements
- B. **1. Whole Picture** ments 2.Functional Requirements 3.Non-functional Requirements 4.Technical Requirements 5.Organizational Require
- C. 1.Organizational Requirements 2.Whole Picture 3.Non-functional Requirements 4.Technical Requirements 5. Functional Requirements
- D. **1.Organizational Requirements 2.Functional Requirements 3.Non-functional Requirements 4.Technical Requirements 5. Whole Picture**


> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - D) **Sponsor**: quan tâm **Organizational Requirements** (mục tiêu và lợi ích kinh doanh).
> `why_best`: Sponsor là Whole picture

### Câu hỏi thực chất là gì?
Mỗi nhóm stakeholder quan tâm một **loại yêu cầu** khác nhau: ghép đúng.

### Loại bẫy
Lỗi kiến thức.

### Câu trả lời của tôi: B (Sponsor là Whole picture, PM là Organizational)
- Hai vai trò bị **đổi chỗ**.

### Vì sao đáp án đúng: D
- **Sponsor**: quan tâm **Organizational Requirements** (mục tiêu và lợi ích kinh doanh).
- **Project deliverables**: **Functional** (hệ thống làm gì). **Data Security Experts**: **Non-functional** (bảo mật, hiệu năng). **Team members**: **Technical**.
- **Project Manager**: nhìn **Whole Picture** (cân bằng tất cả các yêu cầu).

---

## Question 64 (*)

### Đề

You and your team are currently developing the stakeholder engagement plan. A project team member has already created the **stakeholder engagement assessment matrix**. Which answer choice represents the **most important element** to be included in the stakeholder engagement plan?

![Question](../question-bank/full-test-01/images/image1.jpeg)

- A. A strategy to improve the engagement level of **Tonya Stewart**
- B. A plan to improve Marie Smith's engagement level
- C. A strategy to address the engagement level of **John Snow**
- D. An engagement level improvement plan for Todd Young


> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: ai có khoảng cách lớn nhất giữa mức hiện tại (C) và mức mong muốn (D)
> `why_best`: John Snow

### Câu hỏi thực chất là gì?
Đọc ma trận: **ai có khoảng cách lớn nhất giữa mức hiện tại (C) và mức mong muốn (D)** thì người đó cần kế hoạch cải thiện quan trọng nhất.

### Loại bẫy
Bẫy **chi tiết gây nhiễu** (nhìn nhầm hàng/cột).

### Câu trả lời của tôi: C. Chiến lược cho John Snow
- John Snow: hiện tại **Unaware**, mong muốn **Neutral**: chỉ cách **1 mức**.

### Vì sao đáp án đúng: A. Tonya Stewart
- Tonya: hiện tại **Resistant**, mong muốn **Leading**: cách **3 mức** (Resistant → Neutral → Supportive → Leading), khoảng cách lớn nhất, cũng là người đang **phản đối**.
- Marie Smith: C và D cùng ở **Supportive** (không có khoảng cách). Todd Young: hiện tại Supportive, mong muốn Neutral (đang **thừa** mức tham gia, không cần "nâng").

---

## Question 66

### Đề

A project manager has developed the following **earned value analysis chart** for a software development project. Based on the **current trend**, what action should the project manager take **immediately**?

![Question](../question-bank/full-test-01/images/image3.jpeg)

- A. Submit a change request to increase funding for the project
- B. Crash the schedule to bring it back into alignment with project objectives
- C. **No immediate action is required in this case**
- D. **Look for options to reduce costs and improve schedule performance** to meet project objectives


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đọc biểu đồ EVA: dự án đang **tốt hay xấu**? Nếu tốt thì không cần làm gì.

### Loại bẫy
Bẫy **nhảy cóc** (hành động khi chưa có vấn đề). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: D. Tìm cách giảm chi phí và cải thiện tiến độ
- Đây là việc cần làm khi **cả chi phí và tiến độ đều xấu**. Biểu đồ không cho thấy điều đó.

### Vì sao đáp án đúng: C. Không cần hành động ngay
- Tại data date: đường **EV cao nhất**, cao hơn **PV** (EV > PV nên **SPI > 1**, vượt tiến độ) và cao hơn **AC** (EV > AC nên **CPI > 1**, dưới ngân sách).
- Đường **EAC** cũng nằm **dưới BAC**: dự báo tổng chi phí thấp hơn ngân sách.
- A (xin thêm vốn) và B (crashing) là xử lý khi **trễ hoặc vượt chi phí**.
- Mẹo đọc biểu đồ: xếp thứ tự ba đường tại data date. EV cao nhất là tốt nhất.

---

## Question 71 (*)

### Đề

A project manager is in the process of creating the stakeholder register. He has just completed the stakeholder classifications and needs to update the project roles. According to the **partial stakeholder register** below, which individual is **most likely to be the project sponsor**?

![Question](../question-bank/full-test-01/images/image7.jpeg)

- A. **Todd Young**
- B. Tonya Stewart
- C. Marie Smith
- D. **John Snow**


> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: **Internal**, **High power / High interest**, **Upward**
> `why_best`: Todd Young

### Câu hỏi thực chất là gì?
Sponsor của dự án: **người trong tổ chức, quyền lực cao, quan tâm cao, ảnh hưởng đi lên**.

### Loại bẫy
Bẫy **chi tiết gây nhiễu** (bỏ sót cột Internal/External).

### Câu trả lời của tôi: A. Todd Young
- Todd cũng **High/High, Upward**, nhưng là **External** (bên ngoài tổ chức thực hiện): giống khách hàng hoặc đối tác hơn là sponsor.

### Vì sao đáp án đúng: D. John Snow
- John: **Internal**, **High power / High interest**, **Upward**: đúng hồ sơ của người tài trợ, cấp cao hơn PM trong chính tổ chức.
- Marie (Low/High, Outward, External) và Tonya (Low/High, Sideway, Internal) đều **quyền lực thấp**.

---

## Question 76

### Đề

You are managing a construction project with several contractors involved and want to finalize dates for painters to come on site. You do not recall the planned finish date for the drywall installation, which will need to be completed before painting work can begin. **Where do you find the dates** when the drywall contractor is **planned to start and complete** their activities?

- A. **Resource breakdown structure**
- B. Terms of reference
- C. Requirements traceability matrix
- D. **Project schedule**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Cần **ngày bắt đầu và kết thúc** của một công việc: tài liệu nào chứa lịch?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: A. Resource breakdown structure
- RBS chia nguồn lực theo **loại** (nhân lực, thiết bị...), **không có ngày tháng**.

### Vì sao đáp án đúng: D. Project schedule
- Project schedule là nơi ghi **ngày bắt đầu, ngày kết thúc** kế hoạch của từng hoạt động.
- B (terms of reference) mô tả phạm vi/nhiệm vụ. C (traceability matrix) nối yêu cầu với deliverable.

---

## Question 77

### Đề

An organization that is steeped in a predictive project management approach has decided to adopt hybrid methods as a transition strategy to agile project management. A **pilot scrum project has been chartered** and scrum roles and responsibilities assigned. The project manager wants to ensure the **optimal delivery of value** to the customer. What should the project manager do next?

- A. **Assign story points to prioritize the product backlog**
- B. **Schedule scrum training for the product owner**
- C. Request that the team use the MoSCoW method
- D. Decompose the WBS into scrum user stories


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đã chartered và gán vai trò scrum: để **giá trị giao cho khách tối ưu**, cần người xếp thứ tự ưu tiên backlog giỏi: tức **PO**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (story points nghe liên quan backlog). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: A. Gán story points để xếp ưu tiên backlog
- Story point là **ước lượng công sức** (do team làm), **không phải mức ưu tiên**. Ưu tiên theo **giá trị kinh doanh** do PO quyết định.

### Vì sao đáp án đúng: B. Cho PO học Scrum
- Tổ chức mới chuyển từ predictive, PO chưa quen vai trò. **Giá trị giao ra tối ưu hay không phụ thuộc PO xếp backlog tốt hay không.**
- C (MoSCoW) là kỹ thuật PO có thể dùng sau khi được đào tạo. D (chia WBS thành user story) kéo thói quen predictive sang Scrum.

---

## Question 79

### Đề

You are attempting to coordinate activities between your project, another related project, and operations, all of which are being managed as a group. A **conflict has arisen over control of a key resource that is vital to both projects as well as operations**. The conflict has reached an impasse and needs to be resolved by a **higher authority**. What is your best course of action?

- A. Escalate the issue to the operations manager
- B. **Discuss the problem with the portfolio manager**
- C. Raise the issue with the other project manager
- D. **Request help from the project management office**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Xung đột giữa **hai dự án và vận hành** về nguồn lực chung, đã bế tắc: ai có **thẩm quyền cao hơn tất cả các bên**?

### Loại bẫy
Bẫy **sai cấp**. Gợi ý mã `error`: R3.

### Câu trả lời của tôi: D. Nhờ PMO hỗ trợ
- PMO chủ yếu **hỗ trợ, chuẩn hóa quy trình**, thường không có quyền phân bổ nguồn lực giữa dự án và vận hành.

### Vì sao đáp án đúng: B. Thảo luận với portfolio manager
- Portfolio manager quản lý **nhóm dự án/chương trình/vận hành** theo mục tiêu chiến lược, có quyền **phân bổ nguồn lực** giữa chúng.
- A (operations manager) chỉ đại diện một phía. C (PM dự án kia) là **ngang cấp** và là chính bên tranh chấp.

---

## Question 82

### Đề

To determine the budget for your project, you aggregate cost estimates of the work packages and send the draft budget to the sponsor for review. The sponsor replies with a request to **remove training costs** for the project team arguing that since the product will be developed by a **self-organizing agile team**, the team members can self-study the missing knowledge. How should you respond to the sponsor?

- A. Agree with the sponsor that self-organizing agile teams have the ability to self-educate themselves on the missing knowledge and remove the amount accounted for the training of the team members from the project budget
- B. Request that the sponsor submit a change request to remove the costs of training for the team members and, after the change control board approves the request, update the cost baseline and project budget accordingly
- C. **Facilitate a meeting between the sponsor and the team** and suggest that the sponsor uses the fist of five voting technique to determine the level of support of the team to self-educate themselves on the missing knowledge
- D. **Explain that even if the team members may learn the missing skills on their own, the budget will still have to cover the time** the team will spend to close the knowledge gap since the team will be less productive during that period


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Sponsor cho rằng "tự học thì miễn phí": PM cần **giải thích chi phí thật** của việc tự học.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (fist of five, self-organizing). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: C. Tổ chức họp để sponsor dùng fist of five
- Fist of five đo mức đồng thuận, **không trả lời được câu hỏi tiền bạc**. Việc tự học vẫn tốn thời gian, tức tốn chi phí.

### Vì sao đáp án đúng: D. Giải thích ngân sách vẫn phải tính thời gian team bù khoảng trống kiến thức
- Dù tự học, team vẫn **mất giờ làm việc** và **năng suất giảm** trong giai đoạn đó. Phải giữ khoản này trong ngân sách.
- A (đồng ý ngay) bỏ khoản chi thật. B (change request) sai thời điểm: đây mới là **bản nháp** ngân sách chưa thành baseline.

---

## Question 84

### Đề

Your enterprise software integration project has just begun execution when your organization acquires a new subsidiary and involves them in the project. The new subsidiary recently finished a similar integration project using a compatible tool. Using the tool may accelerate both your project and the new subsidiary's assimilation into the organization. However, the schedule and cost variances to take this opportunity **do not quite meet agreed-upon risk thresholds**. **What should you do**?

- A. **Ask your project sponsor for permission to switch** to the tool that has been used by the new subsidiary in their recently completed project.
- B. Do nothing, because the opportunity does not meet your existing stakeholders' risk thresholds as documented in your risk management plan.
- C. **Submit a change request to adjust the risk thresholds** that consider the new stakeholders' risk appetite and to update the baselines.
- D. Train your team to use the new tool based on the expert judgment of your new subsidiary's integration project team members.


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

> **Lưu ý:** trang LMS **không in đáp án đúng** của câu này (cho câu sai nó chỉ báo "Incorrect"). Đáp án A là **suy luận** theo logic PMP, chưa được LMS xác nhận. Nếu lượt sau LMS hiện đáp án khác thì sửa lại `questions.csv`.

### Câu hỏi thực chất là gì?
Cơ hội tốt nhưng **vượt ngưỡng rủi ro đã thống nhất**: PM **không có quyền tự quyết**, cần xin phép người có thẩm quyền.

### Loại bẫy
Bẫy **nhảy cóc / sai cấp**. Gợi ý mã `error`: R2.

### Câu trả lời của tôi: C. Nộp change request để chỉnh ngưỡng rủi ro và baseline
- Ngưỡng rủi ro phản ánh **khẩu vị rủi ro của stakeholder**, PM không tự đổi để vừa với cơ hội.
- Muốn đổi baseline thì phải có **quyết định đồng ý trước** từ sponsor.

### Vì sao đáp án đúng: A. Xin sponsor cho phép chuyển sang công cụ đó
- Cơ hội vượt ngưỡng thì **báo cáo lên sponsor** để họ quyết định chấp nhận hay không.
- B (không làm gì) bỏ phí cơ hội mà chưa hỏi ai. D (đào tạo team) là chuẩn bị cho việc **chưa được duyệt**.

---

## Question 85

### Đề

A project manager meets with the team to decide on the technology to be used on their upcoming agile project. At the end of the meeting, the project manager **obtains consensus from the team on the choice of technology**. Which of the following agile practices do the project manager and the team demonstrate in this situation?

- A. Cross-functional training
- B. **Participatory decision making**
- C. Collaboration
- D. **Self-organization**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
PM họp với team và **lấy đồng thuận**: thực hành agile nào?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: D. Self-organization
- Tự tổ chức nghĩa là **team tự quyết**, PM không chủ trì. Ở đây **PM chủ trì họp** và chốt bằng đồng thuận.

### Vì sao đáp án đúng: B. Participatory decision making (ra quyết định có sự tham gia)
- Mọi thành viên cùng thảo luận, **đóng góp ý kiến** và quyết bằng đồng thuận. Từ khóa là **"consensus"**.
- C (collaboration) quá chung. A (cross-functional training) là đào tạo chéo.

---

## Question 87

### Đề

A project manager is executing the quality management plan of a project to manufacture a new reusable rocket to launch commercial satellites. Due to the extremely high cost of failure, the tolerances for the parts are held to a very exacting standard. The project manager has established a threshold of **no more than 3.4 defects per million opportunities (DPMO)**. What is the best approach to accomplish this goal?

- A. Perform the Plan-do-check-act process
- B. Design for X (DfX) is the most appropriate tool
- C. **Utilize the Three Sigma quality improvement technique**
- D. **Use Six Sigma as a quality improvement methodology**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Mục tiêu **3,4 lỗi trên một triệu cơ hội** là chuẩn của phương pháp nào?

### Loại bẫy
Bẫy **từ khóa** (Three vs Six). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: C. Three Sigma
- Three Sigma tương ứng khoảng **66.800 lỗi/triệu**, còn xa mới đạt 3,4.

### Vì sao đáp án đúng: D. Six Sigma
- **Six Sigma = 3,4 DPMO.** Đây là kiến thức nhớ thuộc lòng.
- A (PDCA) là vòng cải tiến, không có mức lỗi. B (DfX) là thiết kế để tối ưu một thuộc tính sản phẩm.

---

## Question 88

### Đề

A team of efficiency experts hired by your company has concluded that the **transportation costs associated with your project are excessive**. You have been requested by the sponsor to **cut the costs**. What is your best course of action?

- A. Carry out a trend analysis
- B. Use a decision tree analysis
- C. **Perform a root cause analysis**
- D. **Conduct a cost reduction analysis**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Chi phí vận chuyển cao: **trước khi cắt**, phải biết **vì sao nó cao**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** ("cost reduction" bám theo "cut costs"). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: D. Phân tích giảm chi phí
- Chọn theo từ khóa. Đây không phải kỹ thuật chuẩn để **tìm nguyên nhân**: mới là đi tìm cách cắt mà chưa hiểu nguyên nhân.

### Vì sao đáp án đúng: C. Phân tích nguyên nhân gốc (root cause analysis)
- Biết **vì sao chi phí vận chuyển cao** (tuyến đường, nhà cung cấp, đóng gói...) mới cắt đúng chỗ, không ảnh hưởng chất lượng hay tiến độ.
- A (trend analysis) và B (decision tree) không trả lời câu hỏi "nguyên nhân là gì".

---

## Question 89

### Đề

A project manager has been assigned to a project that will transform a large organization from a predictive environment to agile methodologies. In its current state, the work in the organization is decomposed into **departmental silos**, and the employees are best described as **specialized contributors**. What is the **best strategy for this agile transformation**?

- A. Establish a fixed date for all projects to transition from predictive to agile
- B. Introduce some agile techniques on a large and complex project
- C. **Tailor projects so that the scope is fixed with time and cost being variable**
- D. **Use hybrid life cycles as a transition strategy from predictive to agile**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Tổ chức đang quen predictive, chia silo: **chuyển dần** sang agile bằng cách nào?

### Loại bẫy
Không hiểu lựa chọn (C **đảo ngược** nguyên tắc agile). Gợi ý mã `error`: R1.

### Câu trả lời của tôi: C. Cố định scope, để time và cost biến đổi
- Agile làm ngược lại: **cố định time và cost, scope thay đổi** (ưu tiên giá trị trước). C là cách nghĩ của "cố định phạm vi".

### Vì sao đáp án đúng: D. Dùng hybrid làm chiến lược chuyển tiếp
- Hybrid cho phép **giữ phần quen thuộc (predictive)** và **thêm dần phần agile**, giảm kháng cự khi chuyển đổi.
- A (chốt ngày chuyển hết) quá đột ngột. B (chỉ thử một dự án lớn, phức tạp) rủi ro cao, không nên làm thử ở dự án phức tạp nhất.

---

## Question 90

### Đề

A project manager is determining the budget for a software development project where the product will be built incrementally. Since the project is subject to a **strict budget**, the project manager has to ensure that scope and schedule baselines stay within cost constraints. The project manager includes budgetary requirements in the **release plan**. How can the information in the release plan help the project manager with determining the project budget?

- A. The release plan can become a part of the cost management plan.
- B. **Review meetings with stakeholders can be used to discuss the scope and schedule**
- C. **Release burndown charts can be updated with cost trend lines**
- D. The velocity can be increased for the project to stay within budget constraints


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Có ngân sách chặt: **release plan giúp lập ngân sách bằng cách nào**? Thông qua thảo luận với stakeholder về **scope và schedule** để cân đối với chi phí.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: C. Cập nhật release burndown chart với đường chi phí
- Burndown chart theo dõi **công việc còn lại theo thời gian**, không phải công cụ lập ngân sách.

### Vì sao đáp án đúng: B. Họp review với stakeholder để thảo luận scope và schedule
- Release plan cho thấy **tính năng nào, vào release nào, khi nào**. Họp review với stakeholder giúp **cân nhắc điều chỉnh scope/schedule** để vừa ngân sách.
- A (release plan thành một phần cost management plan) sai: release plan thuộc scope và schedule. D (tăng velocity) không phải việc PM ép được.

---

## Question 91

### Đề

Your software development project has an approved project management plan that will incorporate an iterative approach as well as constraint-driven delivery to complete the project on time and budget. You have empowered the development team with a high level of decision-making authority, and the team has established a stable velocity that is exceeding expectations. Which of the following decisions is **least likely to be delegated** to team members?

- A. Adjusting the project schedule with the tasks assigned to the team
- B. **Deciding the number of story points for inclusion in each iteration**
- C. **Moving up the release date in response to the accelerated delivery of features**
- D. Determining how many features will be developed by the release date


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Dạng câu "**least likely**": quyết định nào **PM/sponsor** giữ lại, không giao cho team?

### Loại bẫy
Hiểu nhầm đề (bỏ sót từ "least"). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: B. Quyết số story point đưa vào mỗi iteration
- Đây là việc **team tự quyết** dựa trên velocity: team nhận bao nhiêu việc là do chính họ cam kết.

### Vì sao đáp án đúng: C. Dời sớm ngày release
- Ngày release là **cam kết với khách hàng và stakeholder**, ảnh hưởng nhiều bên (marketing, vận hành...), nên do PM/PO/sponsor quyết.
- A (xếp lại việc), D (số tính năng đến ngày release) đều thuộc quyền team trong giới hạn đã thống nhất.

---

## Question 92

### Đề

You are leading a software development project using agile methodologies. If the project is successful, it will open up vast opportunities for future revenue and growth. The project has a **high risk of failure**, but the potential benefits outweigh the risks. These **risks and rewards must be considered** when selecting the content of each iteration. Which features should be prioritized and developed first in this scenario?

- A. **High-value and high-risk features**
- B. Low-value and low-risk features
- C. **High-value and low-risk features**
- D. Low-value and high-risk features


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Dự án rủi ro cao nhưng lợi ích lớn: **làm gì trước** để vừa tạo giá trị vừa sớm biết có thành công không?

### Loại bẫy
Lỗi kiến thức (nguyên tắc xếp thứ tự trong agile). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: C. Giá trị cao, rủi ro thấp
- Làm việc "an toàn" trước thì **rủi ro lớn nhất bị dồn về cuối**: phát hiện thất bại khi đã tốn nhiều công sức.

### Vì sao đáp án đúng: A. Giá trị cao và rủi ro cao
- Agile theo hướng **fail fast**: làm sớm phần **vừa quan trọng vừa bấp bênh** để học nhanh, quyết định tiếp hay dừng với chi phí thấp.
- B và D (giá trị thấp) không hợp với đề, vì đề nhấn mạnh lợi ích lớn.

---

## Question 93

### Đề

The project you are leading is supposed to upgrade the application developed by your company on desktop computers and mobile devices. Last week, a major supplier of electronics unexpectedly released a new mobile device. You realize that your application, with a little bit of modification, can run much faster and more securely on the new device. **What should you do next** in regards to this **opportunity**?

- A. Conduct variance analysis for an appropriate reserve amount
- B. Update project funding requirements in consideration for the unexpected work
- C. **Create a cost forecast and communicate it to stakeholders**
- D. **Submit a change request to modify the application**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Có **cơ hội** cần sửa ứng dụng: bước đầu tiên là **xin duyệt thay đổi**.

### Loại bẫy
Bẫy **nhảy cóc** (thực hiện trước khi được duyệt). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: C. Lập dự báo chi phí và thông báo stakeholder
- Dự báo chi phí cho một thay đổi **chưa được duyệt** là bước làm trước. Thay đổi phạm vi, chi phí, tiến độ phải qua **integrated change control** trước.

### Vì sao đáp án đúng: D. Nộp change request để sửa ứng dụng
- Mọi thay đổi baseline đều **bắt đầu bằng change request**. Được duyệt thì mới cập nhật chi phí, dự báo, ngân sách (A, B, C).

---

## Question 95

### Đề

Two days before the end of the last iteration of the project, an agile coach has noticed that the **performance of one of the developers significantly degraded**, **risking the iteration goal**. The coach and the developer have a one-on-one coaching meeting scheduled a day after the iteration's end date. What is the best course of action for the agile coach to take in this situation?

- A. Ask the team to swarm on the tasks assigned to the developer
- B. **Conduct the individual performance appraisal of the develope**
- C. Wait for the one-on-one meeting scheduled with the developer
- D. **Employ real-time feedback to address the issue with the developer**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Còn 2 ngày là hết iteration: coach phải **can thiệp ngay** bằng cách phản hồi tại chỗ, không chờ buổi họp 1:1.

### Loại bẫy
Bẫy **dùng công cụ chậm / trang trọng** (đánh giá hiệu suất chính thức). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: B. Đánh giá hiệu suất cá nhân
- Đánh giá chính thức là việc **định kỳ**, mất thời gian và không giải quyết được rủi ro cho iteration đang chạy.

### Vì sao đáp án đúng: D. Phản hồi theo thời gian thực
- Agile coach dùng **feedback tức thời, thân thiện** để biết nguyên nhân (vấn đề cá nhân? bị chặn?) và giúp ngay.
- C (chờ họp 1:1) quá muộn (sau khi iteration kết thúc). A (swarm) có thể dùng, nhưng **chưa biết** lý do thì chưa chắc là cách tốt nhất.

---

## Question 96

### Đề

After the project team has completed their first iteration, you are requested to provide the project's status report to the sponsor. You collect the following data: The **cost baseline for the entire project is $528,000**. The schedule baseline provides for **six two-week iterations**. The actual costs associated with the first iteration were $80,000. The team completed **45 of 50 story points** planned for the first iteration. What should you report to the sponsor?

- A. **The SPI for the first iteration is 0.9**
- B. The team's velocity in the first iteration is zero
- C. **The CPI for the first iteration is 1.1**
- D. The team's velocity in the first iteration is 50


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Tính **SPI, CPI, velocity** cho iteration đầu rồi chọn câu báo cáo đúng.

### Loại bẫy
Lỗi tính toán (dùng PV thay EV). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: C. CPI = 1,1
- Chia ngân sách 6 iteration: **PV = 528.000 ÷ 6 = 88.000**. 88.000 ÷ 80.000 = 1,1, nhưng **đó là PV/AC**, không phải CPI.
- CPI = **EV / AC**, với **EV = 45/50 × 88.000 = 79.200**: CPI = 79.200 ÷ 80.000 = **0,99**.

### Vì sao đáp án đúng: A. SPI = 0,9
- **SPI = EV / PV = 79.200 ÷ 88.000 = 0,9** (cũng bằng 45/50).
- B và D sai velocity: velocity của iteration là **45 điểm** (số điểm đã hoàn thành), không phải 0 và không phải 50.

---

## Question 97

### Đề

An organization is transitioning from predictive project management to agile. As a project manager, your upcoming project will require **compliance reporting** that will need to be submitted to **internal auditors** due to **regulatory oversight**. How might you address the need for compliance reporting in this hybrid environment?

- A. **Work with the auditors to streamline the process**
- B. **Avoid agile as it not suitable for projects that operate in a regulatory environment**
- C. Task one of the team members to complete the compliance reporting
- D. Transfer the responsibility of compliance reporting to the legal department


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Dự án cần báo cáo tuân thủ cho kiểm toán nội bộ: làm sao **đáp ứng** mà không bỏ agile?

### Loại bẫy
Bẫy **câu cực đoan** ("avoid agile as it is not suitable..."). Gợi ý mã `error`: R4.

### Câu trả lời của tôi: B. Tránh dùng agile
- Agile vẫn dùng được trong môi trường có quy định, chỉ cần **điều chỉnh**. Kết luận "không phù hợp" là tuyệt đối, thường sai trong PMP.

### Vì sao đáp án đúng: A. Làm việc với kiểm toán viên để đơn giản hóa quy trình
- Hợp tác để biết **họ cần gì**, rồi thiết kế quy trình báo cáo **gọn nhẹ nhưng đủ** (một phần của hybrid).
- C (giao cho một thành viên) và D (chuyển cho phòng pháp chế) không hề giải quyết việc thiết kế quy trình.

---

## Question 99

### Đề

You are managing a project to build 100 site towers, and you have just completed building the 50th tower. To mark the successful completion of this first significant milestone, you hold a celebration where you share the developments, challenges, and lessons learned so far on the project. In what process will you **use this information and knowledge gained so far to improve the future performance of the project**?

- A. Perform Continuous Improvement
- B. **Direct and Manage Project Work**
- C. Manage Quality
- D. **Control Quality**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Bài học (lessons learned) đã có: **ở quy trình nào được dùng để cải thiện công việc sắp tới**?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: D. Control Quality
- Control Quality **kiểm tra deliverable** so với yêu cầu chất lượng. Không phải nơi áp dụng bài học chung của cả dự án.

### Vì sao đáp án đúng: B. Direct and Manage Project Work
- Lessons learned register là **đầu vào** của Direct and Manage Project Work: bài học từ giai đoạn trước được dùng cho phần việc **còn lại** để cải thiện hiệu suất.
- A (Perform Continuous Improvement) **không phải** quy trình PMBOK. C (Manage Quality) chỉ gói trong phạm vi chất lượng.

---

## Question 100

### Đề

You are leading a project with a **critical time constraint** and cannot afford any project delays. An argument between two project team members over a report format to document their testing results turns into a shouting match. The team members draw you into their argument. You realize that **resolving the conflict would delay the project timeline**. What is your best course of action?

- A. **Select the report format that you think is best and make the decision**
- B. Request the team members to go back to work to avoid any further delays
- C. Tell the team members to figure it out for themselves
- D. **Look for an approach that would completely satisfy both team members**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Dự án **không được trễ** và vấn đề rất nhỏ (định dạng báo cáo): chọn cách xử lý xung đột **nhanh nhất**.

### Loại bẫy
Bẫy **chi tiết gây nhiễu** (đề đã cho ràng buộc thời gian). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: D. Tìm cách làm hài lòng cả hai
- Đó là **collaborate/problem-solving**: tốt nhất lâu dài nhưng **tốn thời gian**. Đề nói rõ không thể trễ.

### Vì sao đáp án đúng: A. PM tự chọn định dạng và quyết định
- Khi có **áp lực thời gian** và vấn đề **nhỏ**, dùng **forcing/directing** (PM quyết định). Mất ít thời gian và có thể giải quyết ngay.
- B và C là **né tránh**: hai người vẫn cãi nhau, rủi ro lặp lại.

---

## Question 101

### Đề

The PMBOK® Guide defines project charter as a document that "formally authorizes the existence of a project and provides the project manager with the authority to apply organizational resources to project activities." **Developing project charters on agile projects**:

- A. **Must follow the PMBOK® Guide processes**
- B. **Does not necessarily require a formal document**
- C. Must not follow the PMBOK® Guide processes
- D. Is not required because Agile is paperless


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Project charter trong agile: có bắt buộc theo quy trình/biểu mẫu của PMBOK không?

### Loại bẫy
Bẫy **câu cực đoan** ("must", "is not required because paperless"). Gợi ý mã `error`: R4.

### Câu trả lời của tôi: A. Phải theo quy trình của PMBOK
- Agile **tùy biến**: charter có thể ngắn gọn (project vision, một trang), không bắt buộc theo mẫu dày của predictive.

### Vì sao đáp án đúng: B. Không nhất thiết là một tài liệu chính thức
- Mục đích charter là **cho phép dự án tồn tại và trao quyền cho PM**. Đạt được mục đích đó bằng hình thức nhẹ vẫn được.
- D sai vì agile **không "paperless"**: vẫn có tài liệu cần thiết, chỉ ít hơn. C ("must not follow") cũng cực đoan như A.

---

## Question 103

### Đề

To ensure that lessons learned are **captured and documented throughout the project life cycle**, the project manager creates the **lessons learned register**. What project management process is being performed?

- A. **Manage Project Knowledge**
- B. **Monitor and Control Project Work**
- C. Create Lessons Learned
- D. Direct and Manage Project Work


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
**Lập lessons learned register** thuộc quy trình nào?

### Loại bẫy
Lỗi kiến thức. Gợi ý mã `error`: R3.

### Câu trả lời của tôi: B. Monitor and Control Project Work
- Quy trình này **theo dõi và đánh giá hiệu suất**, không phải nơi tạo ra register.

### Vì sao đáp án đúng: A. Manage Project Knowledge
- Lessons learned register là **đầu ra của Manage Project Knowledge**, được tạo sớm và cập nhật suốt vòng đời dự án để chia sẻ kiến thức.
- C (Create Lessons Learned) **không có** trong PMBOK. D (Direct and Manage Project Work) dùng register để áp dụng bài học.

---

## Question 106

### Đề

You meet with your team and key stakeholders to decide on what approach, waterfall or agile, should be used for your project. You explain to the meeting participants that **continuous improvement** is of utmost priority for the project. Someone asks you how **waterfall methodologies compare with agile** as it relates to continuous improvement. How should you respond to this question?

- A. Continuous improvement is handled essentially the same in agile and waterfall project management frameworks
- B. Waterfall takes a more proactive approach to continuous improvement, comparing to agile which is more reactive
- C. **Agile projects conduct retrospectives during project execution but not at the end of the project as in waterfall**
- D. **Agile teams tend to be more focused on continuous improvement and will review performance more regularly**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
So sánh waterfall và agile về **cải tiến liên tục**: agile làm điều đó **thường xuyên hơn**.

### Loại bẫy
Bẫy **câu sai chi tiết** ("not at the end of the project"). Gợi ý mã `error`: R1.

### Câu trả lời của tôi: C. Agile họp retrospective trong khi chạy, không họp ở cuối dự án như waterfall
- Hai vế đều mô tả sai: agile **vẫn** có tổng kết cuối dự án, và waterfall **không chỉ** cải tiến ở cuối.

### Vì sao đáp án đúng: D. Agile tập trung vào cải tiến liên tục, rà soát thường xuyên hơn
- Agile có **retrospective sau mỗi iteration**: rà soát và cải tiến theo vòng ngắn. Waterfall thường tổng kết ở **cuối** giai đoạn hoặc dự án.
- A (giống nhau) và B (waterfall chủ động hơn) đều sai.

---

## Question 108

### Đề

As a project manager, you recently completed a project team performance appraisal, and a **previously unknown competency gap in technical skills** was uncovered, which needs to be addressed. What should you do next?

- A. Consult the training management plan
- B. **Implement the response planned for this risk**
- C. Let go of the staff who have technical skill gaps
- D. **Conduct unplanned training to address the competency gap**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Khoảng trống kỹ năng **trước đó chưa biết**: không có kế hoạch sẵn, phải đào tạo ngay.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (risk response). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: B. Thực hiện đối phó đã lập cho rủi ro này
- Đề nói "**previously unknown**": **chưa có rủi ro nào được nhận diện**, nên chưa có kế hoạch đối phó sẵn.

### Vì sao đáp án đúng: D. Đào tạo ngoài kế hoạch
- Phát hiện khoảng trống qua **team performance assessment** thì giải pháp là **bổ sung đào tạo** (unplanned training), một nhóm hoạt động nằm trong Develop Team.
- A (training management plan) không có sẵn. C (sa thải) cực đoan và không giải quyết gì.

---

## Question 110

### Đề

A project manager and team are in the process of finalizing all project activities. They have obtained final acceptance and transferred ownership of deliverables, obtained administrative closure, collated lessons learned, archived all project documents, and obtained feedback from relevant stakeholders. Finally, the project manager and team have been **released and reassigned to other assignments**. Based on the information provided, what **might have been forgotten**?

- A. **Sharing the final project report**
- B. Verifying project deliverables
- C. Reviewing project requirements
- D. **Conducting benefit analysis**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đã làm nhiều việc đóng dự án: **còn thiếu** điều gì nằm trong quy trình Close Project?

### Loại bẫy
Bẫy **nhầm giai đoạn** (benefit analysis là việc sau dự án). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: D. Phân tích lợi ích
- Đánh giá lợi ích mang lại thường diễn ra **sau khi dự án kết thúc**, do **tổ chức** thực hiện (team đã bị giải tán). Không phải việc bắt buộc trong lúc đóng.

### Vì sao đáp án đúng: A. Chia sẻ final project report
- **Final project report** là đầu ra của Close Project or Phase, cần chia sẻ với stakeholder. Đề liệt kê đủ nghiệm thu, đóng hành chính, lessons learned, lưu trữ, phản hồi, nhưng **không nhắc báo cáo cuối**.
- B (xác nhận deliverable) đề nói đã nghiệm thu. C (xem lại yêu cầu) không thuộc việc đóng dự án.

---

## Question 112

### Đề

In their first iteration, an agile team **completed only half of the planned work**. It turns out that before the current project began, the team members were requested to provide ongoing support for the prior release. Angry project stakeholders meet with the scrum master and complain that **supporting prior releases** should have never been included in the project plans. How should the scrum master respond?

- A. Ignore the stakeholders' complain and instruct the team to continue supporting the prior releases
- B. **Agree with the stakeholders and remove all further support work** from the next iterations
- C. Request that from now on the team work overtime to complete both the planned work and support
- D. **Explain that routine work of supporting prior releases may be included in project plans**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Team làm nửa việc vì phải hỗ trợ bản cũ: scrum master **giải thích** rằng việc vận hành thường ngày có thể nằm trong kế hoạch.

### Loại bẫy
Bẫy **chiều ý stakeholder** (cắt bỏ công việc thật). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: B. Đồng ý, bỏ hết việc hỗ trợ khỏi các iteration sau
- Công việc hỗ trợ bản cũ **là có thật** và vẫn phải làm: cắt khỏi kế hoạch chỉ khiến team **quá tải mà không được ghi nhận**.

### Vì sao đáp án đúng: D. Giải thích công việc hỗ trợ có thể nằm trong kế hoạch dự án
- Việc **thường nhật (routine/operational work)** được tính vào **năng lực (capacity)** của team. Lẽ ra phải lập kế hoạch với số giờ thực, không phải 100%.
- A (phớt lờ) thiếu tôn trọng stakeholder. C (làm thêm giờ) không bền vững.

---

## Question 114

### Đề

A project manager creates a procurement statement of work (SOW) from the project scope baseline. The scope of the SOW, however, is not yet well defined, therefore the project manager decides to contract with a vendor to provide an agile team of programmers. The contract is structured with **fixed-price increments based on user stories**. How might the project manager **verify that the vendor has met the contractual obligations**?

- A. **Request the product owner to approve or reject user stories during a sprint review**
- B. **Conduct a procurement audit with the vendor each time a sprint retrospective is held**
- C. Wait until the team completes the development of all user stories specified in the SOW
- D. Validate the user stories as soon as they are completed at any point during a sprint


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Hợp đồng trả theo user story hoàn thành: **ai nghiệm thu và ở đâu**?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (procurement audit, retrospective). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: B. Procurement audit mỗi lần có sprint retrospective
- Procurement audit là rà soát **toàn bộ quá trình mua sắm**, không phải kiểm tra nghiệm thu hằng sprint. Retrospective là họp **nội bộ team**, không có vai trò xác nhận giao hàng.

### Vì sao đáp án đúng: A. PO duyệt hoặc từ chối user story trong sprint review
- **Sprint review** là nơi PO xem sản phẩm và **chấp nhận/từ chối** từng user story. Đó là bằng chứng vendor hoàn thành nghĩa vụ từng đợt.
- C (chờ hết toàn bộ) trái với hợp đồng theo từng increment. D (nghiệm thu bất cứ lúc nào) thiếu nhịp rõ ràng.

---

## Question 115

### Đề

The project management plan and the performance measurement baseline have been approved. As you monitor the project's progress, you realize the **approved budget is limiting the project** and will affect the targeted completion date. This constraint could affect the company's success in the new venture. What is your **best course of action**?

- A. Cut costs to stay within the budget
- B. **Use the contingency reserves**
- C. **Ask for a change in the budget**
- D. Use the management reserves


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Ngân sách đã phê duyệt **quá chặt** cho kế hoạch: PM xin **thay đổi baseline** qua quy trình chính thức.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (contingency reserves). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: B. Dùng contingency reserve
- Contingency reserve dành cho **rủi ro đã nhận diện**, nằm trong cost baseline. Đề nói vấn đề là **ngân sách bị giới hạn**, không phải một rủi ro xảy ra.

### Vì sao đáp án đúng: C. Xin thay đổi ngân sách
- Ngân sách là **baseline**: muốn tăng phải gửi **change request** kèm dữ liệu (ảnh hưởng đến ngày hoàn thành, thành công của dự án).
- A (cắt giảm) làm hại chất lượng hoặc phạm vi. D (management reserve) chỉ dùng cho công việc **ngoài dự kiến** trong phạm vi và vẫn phải có phê duyệt.

---

## Question 116

### Đề

As a scrum master, you are facilitating a retrospective for a sprint that failed to meet all of its objectives. Members of the development team and the product owner are **arguing over who is responsible for the failure**. After performing a **root cause analysis**, you uncover the source of the conflict. Of the following, what did you most likely discover?

- A. **The product owner determined how many user stories were to be completed during the sprint**
- B. You, as the scrum master, failed to assign user stories to the development team
- C. **The development team decided how many user stories were to be completed during the sprint**
- D. The Gantt chart did not include enough story points


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Nguyên nhân gốc của việc đổ lỗi: ai đã **làm sai vai trò** trong Scrum?

### Loại bẫy
Lỗi kiến thức (vai trò trong Scrum). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: C. Dev team quyết định số user story
- Đó là **đúng vai trò Scrum**: dev team tự quyết mình nhận bao nhiêu việc trong sprint. Làm đúng vai thì không phải nguyên nhân gốc của xung đột.

### Vì sao đáp án đúng: A. PO quyết định số user story
- Nếu PO **ép số lượng**, team không còn thấy cam kết là của mình, sprint thất bại thì sinh ra **đổ lỗi**.
- B sai: scrum master **không giao việc**. D sai: Scrum không dùng Gantt chart.

---

## Question 117

### Đề

The quality management has been perfect for the project up to this point. Suddenly, the quality assurance (QA) lead who developed and performed most of the quality activities for the project has been **temporarily reassigned** to help another project. What should the project manager do?

- A. **Assign another team member to carry out the originally planned quality activities**
- B. Pause quality activities until the QA lead returns to the project
- C. **Submit a change request to adjust the cost baseline and the schedule baseline**
- D. Request the team to develop replacement quality activities


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Chỉ **người** thay đổi, kế hoạch chất lượng vẫn tốt: giao việc cho người khác là đủ.

### Loại bẫy
Bẫy **nhảy cóc / làm quá**. Gợi ý mã `error`: R2.

### Câu trả lời của tôi: C. Nộp change request chỉnh cost và schedule baseline
- Chưa có dấu hiệu nào cho thấy baseline phải đổi. Kế hoạch vẫn nguyên, chỉ thiếu một người thực hiện.

### Vì sao đáp án đúng: A. Giao các hoạt động chất lượng đã lập cho thành viên khác
- Giữ nguyên **hoạt động chất lượng đã lên kế hoạch**, chỉ **đổi người thực hiện**.
- B (tạm dừng) làm chất lượng bị bỏ hở. D (lập hoạt động thay thế) là phát minh lại thứ đã tốt.

---

## Question 118

### Đề

A project manager is reviewing a document where information about problems impacting project performance is recorded and monitored. According to the document, a new problem that was logged yesterday by a project team member indicates that **delays have just exceeded the established schedule variance threshold** and corrective action is required. **No additional details** about the new problem are provided in the document.

What should the project manager do immediately?

- A. **Record the disposition of the change request**
- B. **Assign a responsible party to follow up on the problem**
- C. Send the project progress report to the stakeholders
- D. Update the lessons learned register


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Issue log vừa có **vấn đề mới**, chưa ai phụ trách: việc **ngay lập tức** là gắn **người chịu trách nhiệm**.

### Loại bẫy
Bẫy **nhảy cóc** (change request chưa tồn tại). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: A. Ghi quyết định cho change request
- Đề không nói có change request nào. Cần **phân công người xử lý** trước, họ phân tích rồi mới có thể phát sinh CR.

### Vì sao đáp án đúng: B. Giao người chịu trách nhiệm theo dõi vấn đề
- Issue log cần **chủ sở hữu (owner)**, hạn xử lý và trạng thái. Chưa có owner thì vấn đề bị bỏ sót.
- C (gửi báo cáo) và D (lessons learned) đều **đến sau** khi vấn đề đã được xử lý.

---

## Question 119 (*)

### Đề

Midway into project execution, a **key stakeholder leaves the company**. A **new stakeholder fills in** the vacant role. The project manager understands that the **stakeholder engagement plan should be updated** to reflect the strategies and actions required to involve the new stakeholder in the project. The project manager **meets with the new stakeholder for an interview**. Which of the following questions would be the **most helpful for the project manager in updating the plan**? (**Choose four**)

- A. Which information serves as input or is a tool and technique in the plan stakeholder engagement process?
- B. **How much risk are you willing to take** for an anticipated benefit?
- C. What **position did you hold in your previous company?**
- D. What are your communication preferences?
- E. Which **information is likely to be found elsewhere?**
- F. Have you **ever managed a project before?**


> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question)  meets with the new stakeholder for an interview
> `why_best`: position did you hold; ever managed a project before

> **Lưu ý:** LMS chấm câu này là **đúng** dù đáp án đã chọn (A, C, D, F) khác đáp án in trên trang (A, B, D, E). Script tính theo so khít nên ghi là **sai**.

### Câu hỏi thực chất là gì?
Phỏng vấn stakeholder mới để **cập nhật kế hoạch tham gia**: chọn 4 câu hỏi cho biết **kỳ vọng, khẩu vị rủi ro, cách giao tiếp**, không phải lý lịch cá nhân.

### Loại bẫy
Bẫy **chi tiết gây nhiễu** (câu hỏi về lý lịch nghe "quen" với một cuộc phỏng vấn).

### Câu trả lời của tôi: A, C, D, F
- A và D đúng. **C** (chức vụ ở công ty cũ) và **F** (từng quản lý dự án chưa) là câu hỏi về **lý lịch**, không giúp xây chiến lược tham gia.

### Vì sao đáp án đúng: A, B, D, E
- **B**: mức chấp nhận rủi ro của họ. **D**: cách họ muốn được giao tiếp. Đây là thông tin cốt lõi để chọn cách tham gia.
- **A** và **E**: hỏi để biết thông tin đầu vào của quy trình và thông tin còn thiếu mà **tài liệu khác chưa có**, tránh hỏi lại điều đã biết.

---

## Question 120 (*)

### Đề

You have been assigned to lead an agile project. You want to ensure that project information is **shared within and across the organization**, so that any misalignments, dependencies, or other issues related to the frequently changing requirements are **surfaced as quickly as possible**. How could this goal be best achieved?

- A. By distributing the project report weekly
- B. **By promoting aggressive transparency**
- C. By inviting stakeholders to daily standups
- D. **By sharing comprehensive documentation**


> `trap_type`: 
> - (R1) Không hiểu các lựa chọn
> - (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) changing requirements are **surfaced as quickly as possible**
> `why_best`: sharing ... documentation

### Câu hỏi thực chất là gì?
Muốn thông tin **ai cũng thấy ngay** để lộ sớm các vấn đề: nguyên tắc agile là **minh bạch tối đa**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (tài liệu đầy đủ nghe "chia sẻ thông tin").

### Câu trả lời của tôi: D. Chia sẻ tài liệu chi tiết
- Agile ưu tiên **phần mềm chạy được hơn tài liệu đầy đủ**. Tài liệu dày chậm cập nhật, khó thấy vấn đề sớm khi yêu cầu liên tục đổi.

### Vì sao đáp án đúng: B. Thúc đẩy minh bạch tối đa (aggressive transparency)
- Thông tin được **công khai trực quan** (task board, burndown, information radiator) để mọi người, kể cả ngoài team, nhìn thấy ngay.
- A (báo cáo hằng tuần) chậm. C (mời stakeholder vào daily stand-up) chỉ bao phủ một nhóm nhỏ, không "khắp tổ chức".

---

## Question 122 (*)

### Đề

You are leading a project to develop a product that will be sold through an existing nationwide dealer network. The product will be **built incrementally by a virtual team**, while the dealer training and product rollout processes will be well-defined upfront. You want the **dealers to provide the team with regular feedback throughout product development**? What is the **best strategy to achieve your goal**?

- A. **Collect requirements upfront and develop a detailed WBS** for product development
- B. Colocate the dealers with some of the developers for the duration of the project
- C. Suggest that the dealers attend the biweekly iteration retrospective meetings
- D. **Invite the dealers to attend product demonstrations via video conference**


> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: dealers to provide the team with regular feedback throughout product development
> `why_best`: develop a detailed WBS

### Câu hỏi thực chất là gì?
Muốn dealer **phản hồi đều đặn trong lúc phát triển sản phẩm**: cho họ xem **sản phẩm** từng iteration.

### Loại bẫy
Bẫy **dùng cách làm của predictive**.

### Câu trả lời của tôi: A. Thu thập yêu cầu trước và lập WBS chi tiết
- Đây là cách predictive: dealer đưa yêu cầu **một lần** rồi không còn phản hồi trong quá trình làm.

### Vì sao đáp án đúng: D. Mời dealer xem demo qua video
- Demo cuối iteration (iteration review) là nơi stakeholder **xem sản phẩm chạy và góp ý**. Team ảo nên dùng video.
- B (đặt dealer cạnh developer) không khả thi: team là **virtual**, dealer là mạng lưới toàn quốc. C (retrospective) là họp nội bộ của team về quy trình.

---

## Question 123

### Đề

A project manager is leading an agile research and development project. The project team is using a diagram, which **breaks down the causes of an identified problem into discrete branches** to determine the main cause of the problem. Which diagram might the project team be using in this situation?

- A. Pareto diagram
- B. **Tornado diagram**
- C. Matrix diagram
- D. **Ishikawa diagram**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Sơ đồ chia **nguyên nhân thành các nhánh**: đó là **xương cá (Ishikawa/fishbone)**.

### Loại bẫy
Lỗi kiến thức (tên sơ đồ). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: B. Tornado diagram
- Tornado dùng trong **phân tích độ nhạy** của rủi ro (biến nào ảnh hưởng nhiều nhất), không phải tìm nguyên nhân.

### Vì sao đáp án đúng: D. Ishikawa diagram
- Ishikawa (cause-and-effect/fishbone): **vấn đề ở "đầu cá", nguyên nhân tách thành các nhánh** (con người, quy trình, công cụ...).
- A (Pareto): biểu đồ cột tần suất, tìm vài nguyên nhân chiếm đa số. C (matrix diagram): quan hệ giữa các nhóm dữ liệu.

---

## Question 125

### Đề

You are leading a construction project that involves a vendor. A team member tells you that based on the rough assessment of the vendor's current work in progress, she suspects that the vendor will be unable to complete their work on time. You share your concerns with the vendor, but they **claim that they are progressing as planned**. What is your best course of action to ensure a **mutual understanding of the work in progress**?

- A. **Conduct a walkthrough**
- B. Resort to alternative dispute resolution (ADR)
- C. Conduct an audit
- D. **Perform an earned value analysis (EVA)**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Hai bên **bất đồng về thực tế công việc**: cách tốt nhất để hiểu chung là **cùng đi xem** công việc đang làm.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (EVA nghe "đo tiến độ"). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: D. Phân tích earned value
- EVA dựa vào **số liệu do vendor báo cáo**, mà đó chính là điều đang bị nghi ngờ. Số liệu không tạo ra **hiểu biết chung** giữa hai bên.

### Vì sao đáp án đúng: A. Walkthrough
- Walkthrough: **cùng khảo sát tại hiện trường**, hai bên nhìn thấy cùng một thực tế, nhanh và ít đối đầu.
- B (ADR) là giải quyết tranh chấp, dùng khi đàm phán không được. C (audit) là rà soát chính thức, nặng nề và gây căng thẳng khi mới chỉ "nghi ngờ".

---

## Question 126 (*)

### Đề

You and your project team have just **completed the development** of the **project management plan** for your agile project. You have requested one of the team members to schedule a meeting to **present the finalized project management plan**. The team member has asked **who should be invited** to the meeting. How should you respond?

- A. Invite only the project sponsor and the project team
- B. Invite the customer only because it is an agile project
- C. **Consult the project schedule network diagram**
- D. **Find the answer in the organization process assets**


> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - D) organization process assets
> `why_best`: schedule network diagram

### Câu hỏi thực chất là gì?
Muốn biết **mời ai** dự buổi trình bày kế hoạch: tra **quy định/quy trình của tổ chức**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**.

### Câu trả lời của tôi: C. Xem schedule network diagram
- Network diagram cho thấy **thứ tự công việc**, không liệt kê người dự họp.

### Vì sao đáp án đúng: D. Tìm trong organizational process assets (OPAs)
- OPAs chứa **chính sách, quy trình, mẫu biểu** của tổ chức, trong đó quy định ai cần xem xét và phê duyệt kế hoạch.
- A (chỉ sponsor và team) bỏ sót stakeholder khác. B (chỉ khách hàng vì là agile) là kết luận tùy tiện.

---

## Question 130

### Đề

A new smartphone will be developed by two teams: a hardware team that will use a predictive project management approach and a software team that will use an agile framework. Each team is colocated but resides in **two different parts of the country**. The teams will need to coordinate their activities very closely, but **bringing them together in one location is not an option**. What should the project manager do to create the most collaborative environment?

- A. **Create a fishbowl window**
- B. Transition the hardware team to agile
- C. **Implement caves and common**
- D. Use a blended agile approach


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Hai team **ở hai nơi**, cần phối hợp sát: tạo **cầu nối liên tục** giữa hai địa điểm.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: C. Caves and common
- "Caves and common" là cách bố trí khi **cả team ngồi chung một nơi** (góc riêng "cave" và khu chung "common"). Ở đây hai team **không thể ngồi chung**.

### Vì sao đáp án đúng: A. Fishbowl window
- Fishbowl window là **kênh video luôn mở** giữa hai địa điểm, như một "cửa sổ" nhìn sang nhau: ai cũng thấy ai đang làm việc, hỏi nhanh được ngay.
- B (chuyển hardware sang agile) không cần thiết. D ("blended agile") không phải cách tạo môi trường cộng tác.

---

## Question 131

### Đề

Due to an uncertain market environment and complexity of upcoming projects, your company is considering a transition from a traditional to hybrid project management approach. The company tasks you with researching various options for incorporating new project management practices that would help the company move closer to its goal. Which of the following would you **least likely recommend**?

- A. Implementing tools to identify complex project elements
- B. Involving business analysts in requirements management
- C. **Increasing the level of detail during initial project planning**
- D. **Incorporating agile, incremental, and iterative practices**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Dạng "**least likely**": việc nào **trái** với hướng chuyển sang hybrid?

### Loại bẫy
Hiểu nhầm đề (bỏ sót "least"). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: D. Đưa vào các thực hành agile, incremental, iterative
- Đây chính là **hướng chuyển** sang hybrid, tức câu **nên** đề xuất, không phải câu "ít khả năng nhất".

### Vì sao đáp án đúng: C. Tăng mức chi tiết khi lập kế hoạch ban đầu
- Thị trường bất định và dự án phức tạp thì **không thể chi tiết hóa từ đầu**: chi tiết càng nhiều càng dễ sai. Cách làm là lập kế hoạch **tinh dần**.
- A (công cụ nhận diện phần phức tạp) và B (BA quản lý yêu cầu) đều giúp xử lý bất định.

---

## Question 134 (*)

### Đề

A project manager is **considering to change the Control Costs process** currently used on her project. **Instead of** submitting budget change requests to the **CCB**, she wants to invite **stakeholders** to the **parking lot portion of the daily standups** and discuss requested changes there. The project manager meets with the stakeholders to **propose the process change**. Which of the following arguments would **least likely** to **convince the stakeholders of the benefits** of the new process?

- A. **The cost management and change management plans will be updated** to reflect the new process
- B. Earned value analysis data from a previous project will be compared to iterative data accumulation
- C. **Only those budget change requests that do not affect the project cost baseline will be discussed**
- D. Other project managers in the organization going through similar process changes will be consulted


> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) **least likely** to **convince the stakeholders of the benefits**
> `why_best`: The cost management and change management plans will be updated

### Câu hỏi thực chất là gì?
Dạng "**least**": lập luận nào **ít thuyết phục** stakeholder rằng quy trình mới tốt hơn CCB?

### Loại bẫy
Hiểu nhầm đề (bỏ sót "least").

### Câu trả lời của tôi: A. Cập nhật cost management plan và change management plan
- Đây là lập luận **thuyết phục**: cho thấy quy trình mới **vẫn được kiểm soát và ghi nhận chính thức** trong kế hoạch dự án.

### Vì sao đáp án đúng: C. Chỉ thảo luận các CR không ảnh hưởng cost baseline
- Giới hạn này **không chỉ ra lợi ích** nào cả. Nó còn cho thấy quy trình mới chỉ dùng cho thay đổi nhỏ, còn thay đổi ảnh hưởng baseline vẫn phải qua CCB.
- B (so sánh dữ liệu EVA) và D (tham khảo các PM khác) là **bằng chứng** ủng hộ.

---

## Question 135

### Đề

A project manager has just calculated the project performance measurements, and the project's current **cost performance index (CPI) is 0.9** while the **schedule performance index (SPI) is 1.1**. Which of the following is correct regarding the project's performance status?

- A. **Over budget and behind schedule**
- B. Under budget and behind schedule
- C. **Over budget and ahead of schedule**
- D. Under budget and ahead of schedule


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đọc **CPI và SPI**: CPI < 1 là **vượt chi phí**, SPI > 1 là **vượt tiến độ**.

### Loại bẫy
Lỗi kiến thức (đọc ngược một chỉ số). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Vượt chi phí và trễ tiến độ
- CPI 0,9 (vượt chi phí) đúng. Nhưng **SPI 1,1 là vượt tiến độ**, không phải trễ.

### Vì sao đáp án đúng: C. Vượt chi phí và vượt tiến độ
- Quy tắc nhớ: chỉ số **> 1 là tốt, < 1 là xấu** cho cả CPI và SPI. CPI 0,9 xấu (tiêu nhiều hơn giá trị làm ra). SPI 1,1 tốt (làm nhiều hơn kế hoạch).

---

## Question 136

### Đề

A vendor has been contracted by a buyer to develop a new device. The **vendor insisted that the contract thoroughly capture the device specifications**. The buyer does not have clear requirements upfront and, therefore, requested that the vendor develop the device using agile. The vendor delivers as per the contract, but the buyer is not satisfied with the outcome. Which **Agile Manifesto's value was most likely not appropriately applied**?

- A. Individuals and interactions over processes and tools
- B. **Pair programming over continuous integration**
- C. Business people and developers must work together
- D. **Customer collaboration over contract negotiations**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Nhà cung cấp bám **hợp đồng chi tiết** thay vì **cộng tác với khách hàng**: giá trị nào của Tuyên ngôn Agile bị bỏ qua?

### Loại bẫy
Không hiểu lựa chọn (B **không phải** giá trị của Tuyên ngôn). Gợi ý mã `error`: R1.

### Câu trả lời của tôi: B. Pair programming over continuous integration
- Tuyên ngôn Agile **không có** giá trị này. Đây là cặp kỹ thuật XP đặt cạnh nhau, không phải một giá trị.

### Vì sao đáp án đúng: D. Customer collaboration over contract negotiation
- 4 giá trị chuẩn: **Individuals and interactions** over processes and tools · **Working software** over comprehensive documentation · **Customer collaboration** over contract negotiation · **Responding to change** over following a plan.
- A là giá trị thật nhưng không liên quan đề. C là **nguyên tắc** (principle), không phải một trong 4 giá trị.

---

## Question 139

### Đề

You meet with your team to determine the life cycle for your project. After analyzing the best way to define and manage requirements, develop deliverables, handle changes, control risk and cost, and engage key stakeholders, the decision is made to select a **hybrid life cycle**. With the project life cycle selected, **how will the requirements be managed** on your project?

- A. Defined during the transition to the customer
- B. Defined up-front before development begins
- C. **Elaborated as often as needed during delivery**
- D. **Elaborated at periodic intervals during delivery**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đặc điểm yêu cầu của vòng đời **hybrid**: làm rõ **theo từng đợt định kỳ**.

### Loại bẫy
Lỗi kiến thức (đặc điểm từng loại vòng đời). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: C. Làm rõ thường xuyên khi cần trong lúc giao
- Đây là đặc điểm của **agile** (yêu cầu thay đổi rất thường xuyên).

### Vì sao đáp án đúng: D. Làm rõ theo khoảng thời gian định kỳ khi giao hàng
- Nhớ nhanh: **predictive** = chốt trước (B). **Hybrid, iterative, incremental** = làm rõ **theo từng đợt định kỳ**. **Agile** = làm rõ **thường xuyên**.
- Cùng chủ đề với Q40.

---

## Question 141

### Đề

A PMO steeped in traditional waterfall project management has hired you, as an agile practitioner, to guide the organization's transformation to agile. After completing an initial assessment of the organizational culture, you have realized that **many of the stakeholders are resistant to the change**.What is your best course of action?

- A. Ensure the work is decomposed into silos
- B. **Provide training to ensure the employees are more highly specialized**
- C. Transition all projects to agile at the same time
- D. **Seek a high-level executive willing to champion the cause**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Chuyển đổi tổ chức mà **stakeholder kháng cự**: cần **người có quyền** đứng ra bảo trợ.

### Loại bẫy
Không hiểu lựa chọn (B và A **trái hẳn** tinh thần agile). Gợi ý mã `error`: R1.

### Câu trả lời của tôi: B. Đào tạo để nhân viên chuyên môn hóa hơn
- Agile cần **người đa kỹ năng (T-shaped)**, chuyên môn hóa hẹp lại tăng silo, ngược hướng chuyển đổi.

### Vì sao đáp án đúng: D. Tìm lãnh đạo cấp cao sẵn sàng làm người ủng hộ (champion)
- Chuyển đổi tổ chức cần **sự bảo trợ từ cấp cao** để giảm kháng cự và tháo gỡ trở ngại.
- A (chia việc theo silo) ngược lại với mục tiêu. C (chuyển mọi dự án cùng lúc) rủi ro, dễ gây phản kháng hơn.

---

## Question 142

### Đề

**Monthly audits were performed** to determine if project activities comply with corporate policies, procedures, and best practices. Throughout the project, the results of the monthly audits indicated that the team was in compliance. However, at the end of the project, it was determined that **some of the project activities did not comply** with organizational policies. What most likely caused these compliance gaps to be missed during the audits?

- A. The audits were conducted by an auditor external to the organization
- B. **The audits were conducted by one of the project team members**
- C. **The audits were conducted by the project management office (PMO)**
- D. The audits were conducted by the company's internal audit department


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Audit nhiều lần mà vẫn bỏ sót: lỗi nằm ở **tính độc lập của người audit**.

### Loại bẫy
Bẫy **chi tiết gây nhiễu**. Gợi ý mã `error`: R2.

### Câu trả lời của tôi: C. Audit do PMO thực hiện
- PMO là **bên ngoài team dự án**, đủ độc lập để audit tuân thủ. Đây không phải lý do bỏ sót.

### Vì sao đáp án đúng: B. Audit do một thành viên của team thực hiện
- Thành viên team **tự kiểm tra việc của mình** thì có **xung đột lợi ích** và dễ bỏ qua sai sót.
- A (auditor bên ngoài) và D (audit nội bộ của công ty) đều độc lập khỏi dự án.

---

## Question 143 (*)

### Đề

During the development of the **stakeholder engagement plan**, the project manager realizes that a key stakeholder is **resistant to the project**. Without the support of this stakeholder, the project may fail. What is the best course of action for the project manager to **identify the reason for the stakeholder being resistant**?

- A. Escalate to the project sponsor
- B. **Use the mind mapping technique**
- C. Update the stakeholder register
- D. **Utilize an Ishikawa diagram**


> `trap_type`: (R1) Không hiểu các lựa chọn
> `key_phrase`: (Answer - D) Ishikawa diagram
> `why_best`: mind mapping technique

### Câu hỏi thực chất là gì?
Muốn tìm **nguyên nhân** stakeholder kháng cự: dùng công cụ **phân tích nguyên nhân gốc**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**.

### Câu trả lời của tôi: B. Mind mapping
- Mind map dùng để **liệt kê và tổ chức ý tưởng**, không truy ngược một nguyên nhân đến gốc.

### Vì sao đáp án đúng: D. Ishikawa diagram
- Ishikawa là công cụ **truy nguyên nhân gốc**: "kháng cự" là kết quả, các nhánh là nguyên nhân (lợi ích bị ảnh hưởng, thiếu thông tin, lo ngại...).
- A (leo thang lên sponsor) quá sớm. C (cập nhật stakeholder register) chỉ ghi nhận **sau khi biết** nguyên nhân.

---

## Question 147 (*)

### Đề

A **client completed a walkthrough of the deliverables** and **formally accepted the work**. The next day, the project manager returns to the project site to pick up company equipment and make arrangements for final payment. What should the project manager do when meeting the client **as part of project closure**?

- A. Ensure quality assurance was performed
- B. Settle procurement claims
- C. **Confirm the final acceptance of the deliverable**
- D. **Validate the scope objectives have been met**


> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) client completed a walkthrough of the deliverables
> `why_best`: Validate the scope objectives

### Câu hỏi thực chất là gì?
Khách đã đi một vòng nghiệm thu: **gặp khách khi đóng dự án** thì cần **xác nhận chấp nhận cuối cùng** (làm cơ sở thanh toán).

### Loại bẫy
Bẫy **nhìn lại quá khứ** (làm lại việc đã làm).

### Câu trả lời của tôi: D. Xác nhận mục tiêu phạm vi đã đạt
- Việc **kiểm tra deliverable đạt yêu cầu** (Validate Scope) là việc đã diễn ra ở bước walkthrough. Làm lại là lặp bước.

### Vì sao đáp án đúng: C. Xác nhận chấp nhận cuối cùng
- Đóng dự án cần **chấp nhận cuối cùng bằng văn bản** của khách để chuyển sang thanh toán và đóng hợp đồng.

---

## Question 148

### Đề

As part of the Develop Schedule process, the project manager creates the project schedule using a **Gantt chart**. Three Scrum teams will develop the project deliverables. Due to dependencies, the teams will be required to **coordinate their work twice a week using extended standup meetings**. What should the project manager do next?

- A. **Include Scrum of Scrums (SoS) meetings in the project schedule**
- B. Crash the schedule to eliminate the dependencies between the teams
- C. Reflect the actual velocity of the teams in the project schedule
- D. **Submit a change request to switch the Gantt chart to burndown chart**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Ba team Scrum phụ thuộc nhau, họp phối hợp 2 lần/tuần: đó là **Scrum of Scrums** và cần đưa vào lịch.

### Loại bẫy
Bẫy **nhảy cóc / làm quá** (đổi công cụ khi chưa cần). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: D. Nộp change request đổi Gantt sang burndown
- Gantt chart **vẫn dùng được** trong hybrid. Burndown theo dõi tiến độ trong một iteration, không thay được lịch tổng thể.

### Vì sao đáp án đúng: A. Đưa các buổi Scrum of Scrums vào lịch dự án
- Hybrid cần **gắn các buổi họp agile** vào lịch tổng thể để các team phối hợp theo phụ thuộc.
- B sai: crashing không xóa được phụ thuộc. C (velocity thực tế) **chưa có** vì chưa chạy.

---

## Question 153

### Đề

You are leading a software development project for a client. The change control board (CCB) has been **inundated with change requests** from the client throughout the project as the product has evolved. This situation drives the team crazy and makes controlling the project scope extremely challenging and time-consuming. Which of the following **tailoring considerations** might you have missed earlier in the project?

- A. Diversity
- B. **Validation and control**
- C. Physical location
- D. **Stability of requirements**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
CR dồn dập vì **yêu cầu thay đổi liên tục**: lẽ ra phải cân nhắc **độ ổn định của yêu cầu** khi tailoring.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: B. Validation and control
- Đây là cách **kiểm tra và kiểm soát** sản phẩm. Vấn đề của đề là **nguyên nhân sinh ra quá nhiều thay đổi**, không phải cách kiểm soát.

### Vì sao đáp án đúng: D. Độ ổn định của yêu cầu (stability of requirements)
- Yêu cầu **hay thay đổi** thì dùng cách tiếp cận **thích ứng (agile)** để đón thay đổi thay vì bắt mọi thay đổi vào CCB.
- A (diversity) và C (physical location) là các yếu tố tailoring khác, không liên quan đến số lượng CR.

---

## Question 154 (*)

### Đề

During project execution, the new state-of-the-art technology that is used on the project to produce the deliverables is unstable, which puts the **whole project at risk of failure**. Your **sponsor is on vacation** and cannot be reached. To get **immediate attention to the issue**, you want to know what is the **escalation procedure**. What should you do next?

- A. **Consult the risk register**
- B. Consult the stakeholder engagement plan
- C. Submit a change request to replace the technology
- D. **Consult the communications management plan**


> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - D)  communications management plan
> `why_best`: risk register

### Câu hỏi thực chất là gì?
Cần **quy trình leo thang** để báo vấn đề khẩn khi sponsor vắng: tài liệu nào chứa?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**.

### Câu trả lời của tôi: A. Xem risk register
- Risk register ghi **rủi ro, đối phó, chủ rủi ro**, không phải ai cần được báo khi nào theo thứ tự ưu tiên.

### Vì sao đáp án đúng: D. Xem communications management plan
- Communications management plan có **quy trình leo thang** (escalation): vấn đề nào, báo ai, theo thứ tự nào.
- B (stakeholder engagement plan) nói cách tham gia của stakeholder. C (change request thay công nghệ) nhảy cóc.

---

## Question 155

### Đề

You are in the **initiation stage** of a project that aims to deploy and then maintain the robotics for an automated production line for an important client. In the project charter, you need to include the agreed **mean time to recover (MTTR)** in the event of a breakdown. What should you do to find this information?

- A. **Check the service level agreement with the client**
- B. Do nothing since agreements are not yet available during project initiation
- C. Review any emails or other correspondence with the client
- D. **Refer to the procurement management plan**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
MTTR là **cam kết với khách**: nằm trong **thỏa thuận dịch vụ (SLA)** đã ký.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: D. Procurement management plan
- Plan này nói về cách **mua sắm** từ nhà cung cấp, **không** chứa thỏa thuận với khách hàng.

### Vì sao đáp án đúng: A. Xem service level agreement với khách
- **Agreements** (hợp đồng, SLA) là **đầu vào** của Develop Project Charter.
- B sai: thỏa thuận **có sẵn** từ giai đoạn khởi tạo. C (email) không có giá trị cam kết chính thức.

---

## Question 156

### Đề

Near the end of an iteration, the project team is ready to lead a **product review with the product manager**. What is the objective of the review?

- A. **Manage product quality**
- B. Control the product scope
- C. Close the project or phase
- D. **Validate the product scope**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Cuối iteration, team trình bày sản phẩm cho PO: mục đích là **nghiệm thu sản phẩm**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: A. Manage product quality
- Đây là hoạt động **nội bộ** của team để đảm bảo quy trình chất lượng, không phải mục đích của buổi review với PO.

### Vì sao đáp án đúng: D. Validate product scope
- Iteration review để **khách hàng/PO xem sản phẩm và chấp nhận** các deliverable: đúng với **Validate Scope**.
- B (Control Scope) quản lý thay đổi phạm vi. C (Close Project) là việc cuối dự án.

---

## Question 157

### Đề

While performing monitoring and controlling activities, the project manager discovers **inconsistencies between the project management plan and the project's actual performance**. She now needs to determine corrective actions to minimize the impact of the inconsistencies on the project. In what project document would she have documented the inconsistencies and would look at to review them?

- A. **Quality report**
- B. **Issue log**
- C. Assumption log
- D. Change log


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Chỗ **không khớp giữa kế hoạch và thực tế**: tài liệu nào **ghi các vấn đề và theo dõi**?

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: A. Quality report
- Quality report chỉ nói về **chất lượng** (vấn đề chất lượng, đề xuất cải tiến). Đề nói về lệch kế hoạch nói chung.

### Vì sao đáp án đúng: B. Issue log
- Issue log ghi **mọi vấn đề phát sinh**, người phụ trách và trạng thái để theo dõi đến khi giải quyết.
- C (assumption log) ghi giả định. D (change log) ghi các change request.

---

## Question 159

### Đề

You are managing a project team that has recently been expanded by new team members working remotely from another country. Their roles have been outlined to form a preliminary team charter. Nevertheless, you have noticed a considerable **lack of acceptance of cultural differences** in the team, resulting in frequent conflicts. Which of the following techniques could help you in this situation? (**Choose three**)

- A. **Role definition**
- B. **Meetings**
- C. **Focus groups**
- D. **Ground rules**
- E. Ability tests


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

> **Lưu ý:** LMS chấm câu này là **đúng** dù đáp án đã chọn (A, B, C) khác đáp án in trên trang (B, C, D). Script tính theo so khít nên ghi là **sai**.

### Câu hỏi thực chất là gì?
Xung đột do **khác biệt văn hóa**: chọn 3 kỹ thuật giúp team **hiểu và thống nhất cách cư xử chung**.

### Loại bẫy
Bẫy **chi tiết gây nhiễu**. Gợi ý mã `error`: R2.

### Câu trả lời của tôi: A, B, C
- B và C đúng. **A (role definition)** đề nói **đã làm rồi** (vai trò đã nêu trong team charter sơ bộ), và định nghĩa vai trò không giải quyết việc **không chấp nhận khác biệt văn hóa**.

### Vì sao đáp án đúng: B, C, D
- **Ground rules**: thống nhất chuẩn mực ứng xử chung cho cả team. **Meetings**: để mọi người trao đổi, hiểu nhau. **Focus groups**: nhóm nhỏ thảo luận về khác biệt văn hóa.
- E (ability tests) đo khả năng, không giải quyết xung đột văn hóa.

---

## Question 161

### Đề

Your project is running behind schedule. To bring the timeline back into alignment with the project management plan, you need some of your project team members to work extra hours. In order to motivate your team, you offer each team member **two tickets to a popular sporting event** if they work a weekend shift. What type of power are you using in this situation?

- A. **Persuasive**
- B. Charismatic
- C. Managerial
- D. **Reward-oriented**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
PM đưa **phần thưởng** để đổi lấy việc làm thêm: loại quyền lực **reward**.

### Loại bẫy
Lỗi kiến thức (phân loại quyền lực). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Persuasive
- Persuasive là dùng **lý lẽ, thông tin** để thuyết phục. Ở đây PM không thuyết phục bằng lập luận mà bằng **vé xem thể thao**.

### Vì sao đáp án đúng: D. Reward-oriented
- Quyền lực khen thưởng là **quyền cho phần thưởng** (tiền, quà, vé) để đổi lấy hành vi mong muốn.
- B (charismatic) dựa vào cá nhân cuốn hút. C (managerial) dựa vào vị trí quản lý.

---

## Question 162

### Đề

You are creating the schedule to deploy a new ERP software in your company. The company is currently undergoing an agile transformation, so it was decided to develop the new ERP iteratively. The first release of the ERP should be rolled out in four months, and you know that another project, a company-wide operating system upgrade, is scheduled in three months. With the upgrade project affecting your schedule, an impact on which of the following should you assess to **determine the number of iterations until rollout**?

- A. Project charter
- B. **Product roadmap**
- C. **Release planning**
- D. Iteration backlogs


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Muốn biết **có bao nhiêu iteration** đến lúc rollout: đó là nội dung của **release plan**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: B. Product roadmap
- Roadmap là **tầm nhìn cấp cao, dài hạn** (tính năng nào, ý tưởng lớn), không chi tiết số iteration cho một lần rollout.

### Vì sao đáp án đúng: C. Release planning
- Release plan xác định **tính năng nào, release nào, cần bao nhiêu iteration** để ra ngày phát hành. Ở đây việc nâng cấp hệ điều hành ở tháng thứ 3 ảnh hưởng trực tiếp đến kế hoạch này.
- D (iteration backlog) chỉ chi tiết một iteration. A (charter) không chi tiết lịch.

---

## Question 163

### Đề

You are leading a project with **two dispersed development teams**. One team is using traditional waterfall methods, and the other is using XP for product development. Budgetary constraints **prevent any of the team members from being colocated**. What should you prioritize for team collaboration?

- A. **Documenting collaboration requirements of the XP team in the communications management plan**
- B. Allocating dedicated portions of the offices to support the caves and common practice for both teams
- C. **Setting up remote pairing for the XP team and providing video conferencing capabilities for both teams**
- D. No specific considerations are required as both teams can learn to collaborate as they do their job


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Hai team ở xa, **không được ngồi chung**: ưu tiên **công cụ cộng tác từ xa**.

### Loại bẫy
Bẫy **chỉ làm trên giấy** (tài liệu thay cho hành động). Gợi ý mã `error`: R5.

### Câu trả lời của tôi: A. Ghi yêu cầu cộng tác của team XP vào communications management plan
- Chỉ ghi vào kế hoạch **chưa tạo ra** cách cộng tác nào, và chỉ cho **một** team XP. Đề cần hỗ trợ cho **cả hai** team.

### Vì sao đáp án đúng: C. Remote pairing cho team XP và video conference cho cả hai
- **Remote pairing** giữ thực hành pair programming của XP khi ở xa. **Video conferencing** giúp hai team (waterfall và XP) nói chuyện trực tiếp.
- B (caves and common) cần bố trí văn phòng chung. D (không cần gì) bỏ qua rủi ro phối hợp.

---

## Question 164

### Đề

Development team members argue with the product owner who rejected a deliverable the team developed during the recent iteration. The project manager schedules a meeting with the team, product owner, and other relevant stakeholders to break down the situation and identify the root cause of a misunderstanding. Which of the following will be considered an **antipattern** if used during the meeting?

- A. **Maximizing the number of action items**
- B. Drawing a fishbone diagram
- C. Defining the problem statement
- D. **Using the five whys method**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đề hỏi **antipattern**: việc làm **trông hữu ích nhưng gây hại** trong buổi phân tích nguyên nhân.

### Loại bẫy
Hiểu nhầm đề (từ "antipattern"). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: D. Dùng five whys
- Five whys là **kỹ thuật chuẩn** để truy nguyên nhân gốc, đây là **việc nên làm**.

### Vì sao đáp án đúng: A. Tối đa hóa số action item
- Quá nhiều hành động thì team **không làm xuể**, mất tập trung vào vấn đề chính. Nên chọn **vài hành động quan trọng nhất**.
- B (fishbone) và C (xác định problem statement) cũng là thực hành tốt.

---

## Question 166

### Đề

You are leading a project to be developed incrementally in small releases. Requirements have been established for the initial release. **Feedback from a focus group will determine the scope of each subsequent release**. The client has established a **strict budget** for the entire project. In this adaptive environment, which is the best way to proceed?

- A. **During initial project planning, develop a detailed budget for each release**
- B. Use a change control board (CCB) to prevent scope creep
- C. **Add prioritized features to the project scope with each release until the budget is exhausted**
- D. Use a traditional waterfall approach for the project


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Ngân sách **cố định**, phạm vi **thay đổi theo phản hồi**: cách làm thích ứng là **thêm tính năng theo ưu tiên đến khi hết ngân sách**.

### Loại bẫy
Bẫy **dùng cách làm predictive** (chi tiết ngân sách từ đầu). Gợi ý mã `error`: R1.

### Câu trả lời của tôi: A. Lập ngân sách chi tiết cho từng release ngay từ đầu
- Phạm vi mỗi release **chưa biết** (phụ thuộc phản hồi), nên không thể lập ngân sách chi tiết từ đầu.

### Vì sao đáp án đúng: C. Thêm tính năng ưu tiên theo từng release đến khi hết ngân sách
- Ngân sách là **ràng buộc cố định**, phạm vi là **biến**: mỗi release thêm các tính năng giá trị cao nhất cho đến khi hết tiền.
- B (CCB chống scope creep) và D (waterfall) đi ngược môi trường thích ứng.

---

## Question 167

### Đề

As the project manager, you are in the process of developing a draft of a document that **authorizes a new software development project**. You have **reviewed the agreements and both business documents**. What else should be done as part of this process?

- A. **Update the business documents to correct any errors**
- B. Identify stakeholders and prepare the stakeholder register
- C. Review the benefits management plan
- D. **Study the governance functions and processes to provide guidance and decision making**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Đang **soạn project charter** (Develop Project Charter): đã xem agreements và business documents, còn **thiếu** đầu vào/kỹ thuật nào?

### Loại bẫy
Bẫy **nhảy cóc / làm sai việc** (sửa tài liệu không thuộc quy trình). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: A. Cập nhật các business document để sửa lỗi
- Quy trình này **dùng** business documents làm đầu vào, **không có nhiệm vụ sửa** chúng.

### Vì sao đáp án đúng: D. Tìm hiểu chức năng và quy trình quản trị (governance)
- Develop Project Charter cần **bối cảnh quản trị** (EEF/OPA): ai ra quyết định, quy định gì, để charter phù hợp.
- B (Identify Stakeholders) **sau khi có charter**. C (benefits management plan) là **một trong hai business document** đề nói đã xem.

---

## Question 169

### Đề

You are the project manager for a project that is in its early stages. During a meeting, your boss informs you that senior management would like you to **include a particular staff member** on your project team because of their necessary expertise. You have not recruited any other team members, and the project **has not even been formally authorized yet**. How should you handle senior management's request?

- A. **Accept the request only after you have finished creating the project management plan**
- B. Deny the request since you have not had an opportunity to verify that the individual has the proper skills
- C. Deny the request because the project manager should be the one to acquire project resources
- D. **Accept the request, since identifying specific resources for the project can occur as part of the early planning process**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Lãnh đạo yêu cầu đưa một người cụ thể vào team: được phép **chỉ định trước (pre-assignment)** trong giai đoạn sớm.

### Loại bẫy
Bẫy **chi tiết gây nhiễu** (đề nhấn "chưa được duyệt"). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: A. Chấp nhận sau khi lập xong PM plan
- Việc chỉ định nguồn lực không **phải** chờ PM plan xong. Pre-assignment có thể xảy ra ngay từ **charter hoặc lập kế hoạch sớm**.

### Vì sao đáp án đúng: D. Chấp nhận, vì có thể xác định nguồn lực cụ thể ở giai đoạn đầu
- **Pre-assignment** (chỉ định trước) là cách huy động team hợp lệ, hay gặp khi cần chuyên môn đặc biệt.
- B và C (từ chối) đối đầu không cần thiết với lãnh đạo, và PM không có quyền tuyệt đối trong việc chọn người.

---

## Question 171

### Đề

The first phase of a software development project that was conducted using a predictive project management approach is over. The project enters its second phase which will require the project team to utilize an **eXtreme Programming (XP)** method to develop the rest of the product. How might the **team ground rules need to be updated**?

- A. The ground rules will no longer be needed as the team will use XP
- B. **Acceptance of collective responsibility for the project's deliverables**
- C. **Addition of agreements for working in a virtual environment**
- D. Accountability for the creation of highly detailed documentation


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Chuyển từ predictive sang XP: ground rules cần phản ánh **trách nhiệm tập thể** (XP có collective ownership).

### Loại bẫy
Bẫy **thêm giả định** (đề không nói team làm việc ảo). Gợi ý mã `error`: R2.

### Câu trả lời của tôi: C. Thêm thỏa thuận làm việc trong môi trường ảo
- Đề **không hề nhắc** team làm việc từ xa. Tự thêm giả định rồi chọn theo giả định đó.

### Vì sao đáp án đúng: B. Chấp nhận trách nhiệm tập thể với deliverable
- XP: cả team **cùng sở hữu mã nguồn và kết quả** (collective ownership), khác predictive nơi mỗi người chịu trách nhiệm phần việc của mình.
- A sai (ground rules vẫn cần). D (tài liệu rất chi tiết) trái tinh thần agile.

---

## Question 174

### Đề

A project manager is estimating the length of time the project will take. The project manager worked on a **comparable project two years ago** that installed 10 miles of guardrails at a rate of **one mile a day** in similar weather conditions, using the same size crew on the same type of highway. What estimating technique would be the appropriate option for the project manager to use for his duration estimate?

- A. **Parametric estimating**
- B. Bottom-up estimating
- C. Three-point estimating
- D. **Analogous estimating**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Có **tốc độ trên mỗi đơn vị** (1 dặm/ngày) và số lượng cần làm: kỹ thuật **ước tính theo tham số**.

### Loại bẫy
Bẫy **từ khóa trong đề** ("comparable project" kéo sang analogous). Gợi ý mã `error`: R4.

### Câu trả lời của tôi: D. Analogous estimating
- Analogous dựa vào **thời lượng tổng thể** của dự án tương tự trong quá khứ, thô hơn, không dùng đơn giá đơn vị.

### Vì sao đáp án đúng: A. Parametric estimating
- Parametric dùng **quan hệ thống kê giữa số lượng và năng suất**: thời lượng = số lượng × tốc độ. Ở đây tốc độ là 1 dặm/ngày với điều kiện giống nhau, nhân với số dặm mới.
- B (bottom-up) ước theo từng hoạt động nhỏ. C (three-point) cho thêm biên độ bất định.

---

## Question 175

### Đề

During a sprint retrospective, the team members complain that the **business analyst has been unresponsive** to clarify the work package to be developed in the sprint. As a result, the work package has not been accepted by the customer. The scrum master reaches out to the business analyst and requests them to collaborate with the team during the upcoming sprints. **What else should the scrum master do**?

- A. Report a work ethics violation to the human resources department
- B. No further action needed as the problem is resolved
- C. **Instruct the team to fix the work package to meet customer needs**
- D. **Continue monitoring the business analyst's involvement**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Scrum master đã nhắc BA hợp tác: **việc tiếp theo là kiểm tra xem điều chỉnh có hiệu quả không**.

### Loại bẫy
Bẫy **sai vai trò** (scrum master không ra lệnh cho team). Gợi ý mã `error`: R3.

### Câu trả lời của tôi: C. Yêu cầu team sửa work package cho phù hợp khách hàng
- Scrum master là **servant leader**: không "ra lệnh" cho team tự tổ chức. Việc sửa work package là việc team tự sắp xếp trong backlog.

### Vì sao đáp án đúng: D. Tiếp tục theo dõi mức tham gia của BA
- Đã tác động xong thì cần **theo dõi để xác nhận** vấn đề thật sự được giải quyết, nếu không thì xử lý tiếp.
- A (báo HR) leo thang quá sớm. B (dừng ngay) kết luận vội khi chưa thấy BA thay đổi.

---

## Question 176

### Đề

A project team that is experienced in the waterfall project management approach has been assigned to their first agile project. To make the transition easier, it has been decided to keep some elements of the waterfall approach in place. During the **iteration review**, it was realized that a **misunderstanding among the development team has led to a duplication of efforts**. How might the project manager address this issue?

- A. Fallback to a waterfall project management framework going forward
- B. **Submit a change request to update the communications management plan**
- C. **Bring up the topic during the upcoming iteration retrospective**
- D. Do nothing since the team members are transitioning from waterfall to agile


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Vấn đề đã xảy ra, thuộc **cách phối hợp của team**: nơi xử lý là **retrospective**.

### Loại bẫy
Bẫy **làm quá quy trình**. Gợi ý mã `error`: R3.

### Câu trả lời của tôi: B. Nộp change request để cập nhật communications management plan
- Đây là cách làm predictive. Vấn đề là **team hiểu nhầm nhau**, không chứng minh kế hoạch truyền thông sai.

### Vì sao đáp án đúng: C. Nêu ở iteration retrospective sắp tới
- Retrospective là nơi team **nhìn lại cách làm việc** và đề ra cải tiến. Khác Q22/Q37 (vấn đề **đang xảy ra**, cần hành động ngay), ở đây việc trùng lặp **đã xảy ra** và là vấn đề quy trình.
- A (quay lại waterfall) và D (không làm gì) đều bỏ lỡ cơ hội cải tiến.

---

## Question 178

### Đề

It has been decided that the project will be managed using waterfall. However, due to ambiguous requirements, the software will be developed in short iterations using Scrum. After acquiring a team from within the organization, the project manager realizes that the organization lacks technical expertise in several key areas and will require external resources from a vendor. The organization, however, wants to **preserve its strategic discretion on the work performed**. What is the best contracting technique for the project manager to use to **maximize collaboration with the vendor**?

- A. **Team augmentation**
- B. Not-to-exceed time and materials
- C. Early cancellation option
- D. **Fixed-price increments**


> `trap_type`: 
> `key_phrase`: 
> `why_best`: 

### Câu hỏi thực chất là gì?
Tổ chức muốn **giữ quyền chỉ đạo công việc** và hợp tác chặt: đưa nhân sự vendor **vào chung team**.

### Loại bẫy
Bẫy **từ khóa trong lựa chọn**. Gợi ý mã `error`: R5.

### Câu trả lời của tôi: D. Fixed-price increments
- Vendor nhận trọn gói theo từng phần: **vendor tự quyết cách làm**, tổ chức khó chỉ đạo. Đây là mô hình **ít hợp tác** nhất.

### Vì sao đáp án đúng: A. Team augmentation
- Nhân sự vendor **làm việc cùng team** của tổ chức, **dưới sự chỉ đạo** của tổ chức: vừa bù kỹ năng thiếu, vừa **giữ quyền quyết định chiến lược**.
- B (T&M có trần) và C (quyền hủy sớm) là điều khoản hợp đồng, không tối đa hóa cộng tác.
