# **Resource Allocation (Phân bổ nguồn lực): Gắn con người và vật tư vào WBS.**

## **Main Knowledge**

### Gắn kết cấu trúc

- **Gắn kết cấu trúc** là quy trình chuyển hóa các số liệu ước tính tài nguyên trên giấy thành sự phân bổ thực tế bằng cách **gán cụ thể** từng con người, từng mét vật tư, từng chiếc máy móc vào **đúng vị trí trên WBS (Phạm vi)** và **đúng mốc thời gian trên Tiến độ (Lịch trình)**.

- Khi thực hiện Gắn kết cấu trúc cho gói công việc (Work Package), PM sẽ tiến hành gán 3 nhóm nguồn lực sau:

1. Gán Nhân sự (People) – "Ai làm việc này?": PM không ghi chung chung nguồn lực vào Work Package => gán đích danh ai sẽ trực tiếp chịu trách nhiệm cho Work Package. 
	- **Mặt cấu trúc:** Việc này giúp xác lập rõ ràng trách nhiệm cá nhân (gắn với ma trận **RACI**) và đảm bảo không có ai bị phân bổ trùng lịch.

2. Gán Vật tư (Materials) – "Tiêu hao những cái gì?": PM gán chính xác lượng tài nguyên cho riêng gói công việc này.
	- **Mặt cấu trúc:** Đội hoặc phòng ban sẽ dựa vào đây để xuất kho đúng số lượng vật tư cho người chịu trách nhiệm. Tránh việc các ban khác tự ý lấy vật tư, gây thiếu hụt nguồn lực hệ thống.

3. Gán Thiết bị/Máy móc (Equipment) – "Sử dụng công cụ nào?": PM gán công cụ cho đội thi công.
	- **Mặt cấu trúc:** Điều này giúp tối ưu hóa hiệu suất thiết bị / công cụ.

- Ví dụ sự khác biệt giữa "Chưa gắn kết" vs "Đã gắn kết cấu trúc"

| Tiêu chí | Trạng thái CHƯA GẮN KẾT (Chỉ có Ước lượng) | Trạng thái ĐÃ GẮN KẾT CẤU TRÚC |
| :--- | :--- | :--- |
| **Giao việc** | *"Cần khoảng 5 bạn ra phụ dựng cổng chào nhé!"* ➡️ Kết quả: Không ai ra vì nghĩ người khác sẽ làm. | *"An và Bình phụ trách gói việc 'Cổng chào', làm việc từ 8h00 - 11h00 ngày 15/10."* ➡️ **Rõ ràng trách nhiệm**. |
| **Quản lý vật tư** | *"Đi mua bóng bay về làm cổng chào đi."* ➡️ Kết quả: Mua thừa gây lãng phí ngân sách hoặc mua thiếu sát giờ diễn. | *"Gói việc này được cấp đúng 100 quả bóng đỏ và 150k chi phí."* ➡️ **Kiểm soát chặt chẽ ngân sách**. |
| **Điều phối thiết bị** | *"Ai dùng máy bơm xong thì để lại chỗ cũ."* ➡️ Kết quả: Các ban tranh nhau dùng cùng một lúc, gây cãi vã. | *"Máy bơm điện được gán cho ban Mỹ thuật (8h-11h), sau đó chuyển cho ban Sân khấu (11h-13h)."* ➡️ **Dòng chảy công việc mượt mà**. |


### Tối ưu hóa nguồn lực (Resource Optimization) – "Cân bằng cán cân Nhân - Lực"

- PM chủ động điều chỉnh Ngày Bắt Đầu và Ngày Kết Thúc của các công việc nhằm giải quyết tình trạng **nguồn lực bị quá tải** (nhân sự bị ép làm việc quá giờ) hoặc **xung đột lịch làm việc** (hai việc cùng cần một thiết bị tại một thời điểm). 

#### San bằng nguồn lực (Resource Leveling) – "Nguồn lực là tối cao, tiến độ có thể lùi"

- **Tư duy cốt lõi:** Coi giới hạn nguồn lực là một **"giới hạn cứng"** không thể phá vỡ => Khi có thay đổi trong công việc, thay đổi thời gian
- Ví dụ **Cách xử lý thực tế ở Nhạc hội:** 
	- Vào ngày 14/10, theo kế hoạch ban đầu, bạn cần 15 người để dựng sân khấu chính VÀ 20 người để đi treo băng rôn khắp trường (Tổng cộng cần 35 người). 
	- Vì chỉ có tối đa 30 người, bạn quyết định **dời lịch** việc treo băng rôn sang hẳn ngày hôm sau (15/10) để đội 15 người dựng xong sân khấu hôm nay rồi ngày mai mới phụ đi treo băng rôn.
	- **Hệ quả (Chuẩn PMP):** Vì bạn dời công việc treo băng rôn, toàn bộ các khâu trang trí phía sau bị đẩy lùi theo. Việc này sẽ **làm thay đổi đường găng (Critical Path) và có thể kéo dài ngày kết thúc dự án** (ví dụ đêm nhạc bị trễ lịch diễn mất 1 ngày).
- Kỹ thuật San bằng nguồn lực (Resource Leveling) mặc dù giải quyết triệt để tình trạng quá tải hoặc xung đột tài nguyên, nhưng lại tiềm ẩn nguy cơ kích hoạt các **Rủi ro phát sinh (Secondary Risks)** nghiêm trọng đối với Đường găng (Critical Path) và độ linh hoạt của toàn bộ hệ thống. 
	- Về mặt lý thuyết, việc trì hoãn hoặc kéo giãn các công việc dựa trên giới hạn cứng về sự sẵn có của tài nguyên sẽ trực tiếp triệt tiêu lượng thời gian dự phòng (Total Float/Slack) của các hoạt động không găng.
	- Khi lượng dự phòng an toàn này bị xóa bỏ hoặc kéo giảm về mức bằng không, các công việc phụ vốn có tính linh hoạt cao sẽ lập tức biến đổi thành các hoạt động găng mới (near-critical hoặc critical activities). 
	- Hệ quả là, tiến độ dự án mất đi hoàn toàn "tấm đệm" thời gian để hấp thụ biến động, khiến mạng công việc trở nên cực kỳ nhạy cảm và dễ vỡ trận; bất kỳ một sự chậm trễ phát sinh nào ở những mắt xích phụ trước đây cũng sẽ trực tiếp kéo lùi ngày hoàn thành dự án theo tỷ lệ 1:1. 
	- Song song với đó, việc kéo giãn tổng thời gian thực hiện để chờ đợi nguồn lực còn có thể đẩy các hoạt động tương lai vào những vùng thời gian bất lợi mới (như mùa mưa bão, kỳ nghỉ lễ, hoặc giai đoạn thị trường biến động), vô tình phơi bày dự án trước các mối đe dọa vĩ mô hoàn toàn mới nằm ngoài kế hoạch ban đầu.

### Làm mịn nguồn lực (Resource Smoothing) – "Hạn chót là tối cao, nguồn lực phải tự linh hoạt"
- **Tư duy cốt lõi:** Coi Hạn chót là **khóa cứng tuyệt đối** không được phép trễ dù chỉ một giờ. Bạn chỉ được phép điều chỉnh công việc dựa trên lượng **thời gian dự phòng (Float/Slack)** cho phép của các công việc không nằm trên đường găng.
- Ví dụ **Cách xử lý thực tế ở Nhạc hội:**
	- Công việc treo băng rôn không nằm trên đường găng và có thời gian dự phòng (Float) là 2 ngày (nghĩa là treo sớm hay muộn 2 ngày thì Nhạc hội vẫn diễn ra đúng ngày 20/10).
	- Thay vì bắt 20 người đi treo băng rôn cùng lúc vào sáng ngày 14/10 gây quá tải, bạn **"làm mịn"** bằng cách chia nhỏ việc: Cho 10 người treo vào sáng ngày 14/10, và 10 người còn lại treo vào chiều ngày 15/10 (vẫn nằm gọn trong 2 ngày dự phòng).
	- **Hệ quả (Chuẩn PMP):** Do bạn chỉ di dịch công việc trong phạm vi thời gian dự phòng cho phép, **ngày kết thúc dự án hoàn toàn không bị thay đổi**. Đường găng ban đầu được giữ vững tuyệt đối.

#### Bảng so sánh nhanh:

| Tiêu chí | San bằng nguồn lực (Resource Leveling) | Làm mịn nguồn lực (Resource Smoothing) |
| :--- | :--- | :--- |
| **Yếu tố nào là tối cao?** | **Nguồn lực** (Bị giới hạn cứng về số lượng/thiết bị). | **Tiến độ** (Hạn chót dự án không được phép thay đổi). |
| **Cách điều chỉnh** | Dời việc tự do, bất kể có vượt quá thời gian dự phòng (Float) hay không. | Chỉ được phép di dịch công việc **trong phạm vi Float/Slack** cho phép. |
| **Ảnh hưởng ngày kết thúc** | **Có thể kéo dài** ngày hoàn thành dự án. | **Không làm thay đổi** ngày hoàn thành dự án. |
| **Ảnh hưởng đường găng** | Đường găng có thể bị thay đổi hoặc xuất hiện đường găng mới. | Đường găng ban đầu được giữ nguyên. |

## **Additional**

### **Điều kiện phụ thuộc**

> *WBS* (Bạn phải biết mình có những Gói công việc (Work Packages) nào thì mới biết cần gán ai vào làm)

## Câu sai cần ôn: Resource Allocation

### full-test-04-Q70

**Metadata**

- `question_ref`: full-test-04-Q70 · `set_id`: full-test-04 · `q_no`: 70 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **C → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

The project manager learns that **one team member** needs to **complete a critical task** that is **outside of the project**, resulting in a **scheduling risk** for the project.How can the project manager **eliminate this risk**?

- A. Send a report to the project sponsor, documenting noncompliance from the member’s manager
- B. Ask the team member to focus on the critical task, and obtain an additional resource from another department
- C. Tell the team member’s manger to **release the team member from outside activities** until the scheduled project activity is complete
- D. Meet with the team member’s manager, and **negotiate for an alternative time** to complete the other task

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: C

#### Lời giải thích

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag @
> `key_phrase`: (Answer - D) negotiate for an alternative time
> `why_best`: release the team member from outside activities

##### Câu hỏi thực chất là gì?
Thành viên bận việc ngoài dự án nên lịch bị đe dọa: **thương lượng** với functional manager để loại bỏ rủi ro.

##### Loại bẫy
Bẫy **ép buộc thay vì thương lượng**. Gợi ý mã `error`: R3.

##### Câu trả lời của tôi: C. Bảo manager của thành viên thả người ra khỏi việc ngoài dự án
- PM không có quyền ra lệnh cho functional manager. Ép buộc làm hỏng quan hệ và có thể không được chấp nhận.

##### Vì sao đáp án đúng: D. Gặp manager của thành viên và thương lượng thời điểm khác để làm việc kia
- Thương lượng nguồn lực với functional manager để tìm lịch phù hợp **cho cả hai bên**, nên rủi ro được loại bỏ mà không phá quan hệ.
- A (báo cáo sponsor về "vi phạm") là leo thang quá sớm. B (xin thêm người từ phòng khác) tốn kém và không giải quyết gốc.

---

### full-test-04-Q103

**Metadata**

- `question_ref`: full-test-04-Q103 · `set_id`: full-test-04 · `q_no`: 103 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **C → A** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

A project manager receives complaints from a project sponsor because of a **delay in developing a prototype**. The project manager consults the **resource management plan** and responds that the delay was due to a **lack of knowledge in a specific skill** that was needed by the **cross-functional project team**.How can the project manager **perform this task better** in the future?

- A. **List required skills** for the project and **organize the project team based on those skills**
- B. Empower team members to problem solve where skills may be lacking, using the skills they do have
- C. Consult with the project sponsor to **add training once the lack of specific skill becomes apparent**
- D. Create training sessions at the start of the project, so all necessary skills are learned

**Đáp án đúng: A** · Đáp án đã chọn sai: lượt 1: C

#### Lời giải thích

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag @
> `key_phrase`: (Answer - A) List required skills for the project
> `why_best`: lack of specific skill becomes apparent

##### Câu hỏi thực chất là gì?
Muốn **làm tốt hơn lần sau**: lập danh sách kỹ năng cần có ngay từ đầu rồi tổ chức team theo kỹ năng.

##### Loại bẫy
Bẫy **phản ứng muộn** (thêm đào tạo khi thiếu đã lộ ra). Gợi ý mã `error`: R3.

##### Câu trả lời của tôi: C. Hỏi sponsor để thêm đào tạo khi thiếu kỹ năng lộ ra
- Chờ thiếu kỹ năng lộ ra mới xử lý là **phản ứng muộn**, và hậu quả (trễ prototype) đã xảy ra.

##### Vì sao đáp án đúng: A. Liệt kê kỹ năng cần cho dự án và tổ chức team theo các kỹ năng đó
- Phân tích khoảng cách kỹ năng **trước** khi bắt đầu cho thấy thiếu gì để tuyển hoặc đào tạo kịp thời.
- B (cho team tự xoay xở bằng kỹ năng sẵn có) không lấp được thiếu hụt. D (đào tạo mọi thứ từ đầu) tốn kém và không cần.

---

### full-test-04-Q105

**Metadata**

- `question_ref`: full-test-04-Q105 · `set_id`: full-test-04 · `q_no`: 105 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **A → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

A project is in the **execution stage**, and a change in the market pushes stakeholders to **make the due date earlier**. The project manager **rapidly assigns skilled resources** to **build and establish the team**. Which of the following would **NOT be included** in the project manager’s **next steps**?

- A. **Train the new team**
- B. Plan suitable interactions for the team
- C. Create a project schedule
- D. **Assess required skills** for the project

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: A

#### Lời giải thích

> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi @
> `key_phrase`: (Question) would NOT be included
> `why_best`: Train

##### Câu hỏi thực chất là gì?
Dạng "**NOT**": việc nào **không còn** nằm trong các bước tiếp theo vì đã làm rồi?

##### Loại bẫy
Hiểu nhầm đề (bỏ sót "NOT"). Gợi ý mã `error`: R4.

##### Câu trả lời của tôi: A. Đào tạo team mới
- Đào tạo team mới **là** một bước hợp lý tiếp theo, tức là "có" trong các bước. Chọn A là chọn việc **nên làm**, ngược với "NOT".

##### Vì sao đáp án đúng: D. Đánh giá kỹ năng cần có cho dự án
- PM đã "nhanh chóng gán nhân sự có kỹ năng", tức bước **đánh giá kỹ năng cần thiết đã làm trước đó** (nếu không thì không biết gán ai).
- B (lên kế hoạch tương tác) và C (lập lịch dự án) vẫn là việc cần làm tiếp.

---

### full-test-04-Q107

**Metadata**

- `question_ref`: full-test-04-Q107 · `set_id`: full-test-04 · `q_no`: 107 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **A → C** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

Several **new members are added to an ongoing project**. Although all **original team members received basic training** on the specifics of the business operation that the project supports, the **new members do NOT have the same basic understanding**. This lack of understanding results in **decreased productivity**.How should the project manager respond to this issue?

- A. Assure all new team members that they should **feel comfortable asking for help** from both the long-term members and project manager
- B. Revise the team, so that the newer resources are moved to other projects and resources with relevant experience are added, then log lessons learned
- C. Ask the **original team members to provide support and training** and schedule a **second kick-off meeting** for new team members
- D. Recognize that this is a common occurrence when teams experience changes and revise the schedule to allow for the slight decrease in productivity

**Đáp án đúng: C** · Đáp án đã chọn sai: lượt 1: A

#### Lời giải thích

> `trap_type`: (R2) Không hiểu câu hỏi @
> `key_phrase`: (Question) lack of understanding results in decreased productivity
> `why_best`: feel comfortable asking for help

##### Câu hỏi thực chất là gì?
Thành viên mới thiếu hiểu biết nền, năng suất giảm: **chủ động bù khoảng trống**, không chờ họ hỏi.

##### Loại bẫy
Bẫy **thụ động** (trấn an, chờ họ tự hỏi). Gợi ý mã `error`: R2.

##### Câu trả lời của tôi: A. Trấn an thành viên mới là cứ thoải mái nhờ giúp đỡ
- Đề đã nói năng suất giảm, nên chờ họ hỏi là thụ động.

##### Vì sao đáp án đúng: C. Nhờ thành viên cũ hỗ trợ, đào tạo và lên lịch một cuộc kickoff lần hai cho người mới
- Đồng đội cũ chuyển giao kiến thức nền. Kickoff lần hai giúp người mới nắm mục tiêu, quy tắc và các hiểu biết chung.
- B (thay người) lãng phí. D (chấp nhận giảm năng suất, sửa lịch) là bỏ cuộc.

---

### full-test-04-Q109

**Metadata**

- `question_ref`: full-test-04-Q109 · `set_id`: full-test-04 · `q_no`: 109 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **B → C** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

A project team has been **efficiently delivering results**. The product upgrade they are working on must be **released in three months** or else a **competitor’s new product** will make theirs obsolete. Citing this reason, the product owner makes a **sudden request for a feature revision**. However, **no one on the project team is capable** of doing the work. The project sponsor is **willing to extend the budget but CANNOT extend the schedule**.What should the project manager do?

- A. Recommend suspending the project until a firm decision can be made
- B. Challenge the request and **initiate customer research** to determine whether the new feature is desirable
- C. Meet the new demand by **adding new resources with the required skills**
- D. Discuss options with the project sponsor and choose the best one

**Đáp án đúng: C** · Đáp án đã chọn sai: lượt 1: B

#### Lời giải thích

> `trap_type`: (R2) Không hiểu câu hỏi @
> `key_phrase`: (Question) willing to extend the budget but CANNOT extend the schedule
> `why_best`: initiate customer research

##### Câu hỏi thực chất là gì?
Lịch **không dời được**, sponsor sẵn sàng thêm ngân sách, team không có người làm được: **thêm nguồn lực có kỹ năng**.

##### Loại bẫy
Bẫy **không dùng các ràng buộc đề đã cho**. Gợi ý mã `error`: R2.

##### Câu trả lời của tôi: B. Thách thức yêu cầu và nghiên cứu khách hàng xem tính năng có đáng không
- PO đã nêu lý do cạnh tranh rõ ràng. Nghiên cứu thêm tốn thời gian trong khi lịch không dời được.

##### Vì sao đáp án đúng: C. Đáp ứng yêu cầu bằng cách thêm nguồn lực có kỹ năng cần thiết
- Ràng buộc đề cho: **tiền được thêm, lịch không**. Thêm người có kỹ năng khớp trọn các điều kiện đó.
- A (treo dự án) làm mất hạn. D (bàn phương án với sponsor) thừa vì sponsor đã nói rõ điều kiện.

---

### full-test-04-Q111

**Metadata**

- `question_ref`: full-test-04-Q111 · `set_id`: full-test-04 · `q_no`: 111 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **B → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

An **agile approach is required during the final phase** in a team’s project. As the team discusses the phase, some team members disclose that they have **NOT worked with agile before**. The **deadline is approaching soon**.How should the project manager respond?

- A. File a change request that addresses the agile training that members lack
- B. Ask the **team members who have worked with agile to mentor the others**
- C. Escalate this as an issue to the project sponsor, as it is a company-wide issue and a blocker for this project
- D. Identify and provide the **most cost-effective agile training** for team members

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: B

#### Lời giải thích

> `trap_type`: (R2) Không hiểu câu hỏi @
> `key_phrase`: (Question) The deadline is approaching soon
> `why_best`: to mentor the others

##### Câu hỏi thực chất là gì?
Một số thành viên chưa biết agile, hạn sắp tới: **PM chủ động tổ chức đào tạo hiệu quả về chi phí**.

##### Loại bẫy
Bẫy **dựa vào cách làm không có cấu trúc** (nhờ người có kinh nghiệm kèm). Gợi ý mã `error`: R2.

##### Câu trả lời của tôi: B. Nhờ thành viên đã làm agile kèm những người còn lại
- Chưa biết bao nhiêu người đủ kinh nghiệm. Kèm riêng lẻ không đều và kéo người giỏi khỏi việc, trong khi hạn gấp.

##### Vì sao đáp án đúng: D. Xác định và cung cấp khóa đào tạo agile tiết kiệm chi phí nhất cho team
- Khoảng trống kỹ năng là việc PM phải xử lý. Đào tạo có cấu trúc cho tất cả cho kết quả đồng đều và nhanh.
- A (change request cho đào tạo) không cần thiết. C (leo thang sponsor) là đẩy việc PM tự làm được.

---

### full-test-04-Q113

**Metadata**

- `question_ref`: full-test-04-Q113 · `set_id`: full-test-04 · `q_no`: 113 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **D → C** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

During Project A’s kickoff phase, the project manager **provided training for the entire team** regarding the specifics of the **company operations** that the project supports. **A year later**, project **productivity is suffering** because **members who were added later** in the project **do NOT have the same level of understanding**.How should the project manager respond to this challenge?

- A. Add new members who have the relevant experience, reassign the newer team members, and log turnover issues in the lessons learned register
- B. Recognize that this is a natural project progression and revise the schedule to allow for the slight decrease in productivity
- C. Ask **current team members to provide training and support** and hold a **second kick-off meeting** for new team members
- D. Tell the newer team members to **ask for help from the long-term members** when they run into things they do not understand

**Đáp án đúng: C** · Đáp án đã chọn sai: lượt 1: D

#### Lời giải thích

> `trap_type`: (R2) Không hiểu câu hỏi @
> `key_phrase`: (Question) project productivity is suffering because members who were added later
> `why_best`: ask for help from the long-term members

##### Câu hỏi thực chất là gì?
Người vào sau không có hiểu biết nền như người đầu: **chủ động đào tạo và bắt nhịp lại** (giống Q107).

##### Loại bẫy
Bẫy **thụ động** (bảo họ hỏi khi không hiểu). Gợi ý mã `error`: R2.

##### Câu trả lời của tôi: D. Bảo người mới hỏi người lâu năm khi gặp điều không hiểu
- Đề nói **năng suất đang giảm**. Chờ họ tự hỏi thì chậm và không đều.

##### Vì sao đáp án đúng: C. Nhờ thành viên hiện tại đào tạo và hỗ trợ, và tổ chức kickoff lần hai cho người mới
- Chuyển giao kiến thức có chủ đích, cộng với kickoff để người mới nắm cùng bối cảnh.
- A (thay người) và B (xem là bình thường rồi sửa lịch) không giải quyết nguyên nhân.

---

### full-test-04-Q117

**Metadata**

- `question_ref`: full-test-04-Q117 · `set_id`: full-test-04 · `q_no`: 117 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **D → B** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

A project manager is working on a small project that is **critical for a larger program milestone**. A **new resource has been assigned to replace a key resource** who had to leave the project. Unfortunately, an **outside stakeholder claims** that the person who assigned the new resource **sent their weakest team member**.How should the project manager **approach this rumor**?

- A. File a request with the project management office (PMO) manager in order to obtain a better resource
- B. **Evaluate the skills of the new resource** to see how the resource can **provide value** to the project
- C. Assess the new resource’s ability to perform the necessary work by testing their communication skills with the current project team
- D. **Address the rumor with the new resource’s functional manager** to mitigate any conflict within the project team

**Đáp án đúng: B** · Đáp án đã chọn sai: lượt 1: D

#### Lời giải thích

> `trap_type`: (R2) Không hiểu câu hỏi @
> `key_phrase`: (Question) sent their weakest team member
> `why_best`: functional manager

##### Câu hỏi thực chất là gì?
Có tin đồn người mới là "người yếu nhất": **đánh giá bằng dữ liệu** về kỹ năng thật của họ, đừng phản ứng theo tin đồn.

##### Loại bẫy
Bẫy **đi xử lý tin đồn** (không có dữ kiện). Gợi ý mã `error`: R2.

##### Câu trả lời của tôi: D. Nói chuyện với functional manager của người mới về tin đồn
- Đưa một tin đồn lên functional manager khi chưa có dữ kiện dễ gây thêm xung đột.

##### Vì sao đáp án đúng: B. Đánh giá kỹ năng của người mới để xem họ đóng góp giá trị được ở đâu
- Đánh giá khách quan thay cho nghe đồn, rồi giao việc đúng với năng lực.
- A (xin PMO đổi người) dựa trên tin đồn. C (kiểm tra giao tiếp) đo sai tiêu chí.

---

### full-test-04-Q118

**Metadata**

- `question_ref`: full-test-04-Q118 · `set_id`: full-test-04 · `q_no`: 118 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **D → B** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

A project manager in an organization that uses **traditional project management** is assigned to an **ongoing project**. Recently, the organization has **started to use agile methodologies** for projects. The project manager hears that some team members think **key subject matter expertise is missing** and that the team **does NOT collaborate**enough.How should the project manager **respond to these team members' concerns**?

- A. Employ third-party specialists to fill the knowledge gap
- B. **Add cross-functional internal resources** and explain their value to the team
- C. At the next stand-up meeting, emphasize the importance of collaboration to the entire team
- D. Start using **Kanban boards instead of Gantt charts** so that work co-dependencies become obvious to everyone

**Đáp án đúng: B** · Đáp án đã chọn sai: lượt 1: D

#### Lời giải thích

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn @
> `key_phrase`: (Answer - B) cross-functional internal resources
> `why_best`: Kanban boards instead of Gantt charts

##### Câu hỏi thực chất là gì?
Team thiếu chuyên môn và hợp tác kém khi chuyển sang agile: **bổ sung nguồn lực chéo chức năng** và giải thích giá trị.

##### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (Kanban thay Gantt nghe đúng "chuyển sang agile"). Gợi ý mã `error`: R5.

##### Câu trả lời của tôi: D. Dùng Kanban board thay cho Gantt để thấy rõ các phụ thuộc
- Đổi công cụ không bù được **thiếu chuyên môn**. Đổi cách quản lý giữa chừng cũng có thể gây xáo trộn.

##### Vì sao đáp án đúng: B. Thêm nguồn lực chéo chức năng trong nội bộ và giải thích giá trị của họ cho team
- Bổ sung chuyên môn còn thiếu và xây hợp tác bằng người thật, trong nội bộ nên chi phí hợp lý.
- A (thuê chuyên gia bên ngoài) tốn kém và không xây năng lực nội bộ. C (nhắc về hợp tác trong daily) chỉ nói, không bổ sung chuyên môn.

---

### full-test-04-Q123

**Metadata**

- `question_ref`: full-test-04-Q123 · `set_id`: full-test-04 · `q_no`: 123 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **C → B** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

During a meeting, a project manager learns that a business result needs to be **delivered in four (4) weeks**, although the **original schedule stated sixteen (16) weeks**. The project manager also hears that there is **NO available technical resource**. The project manager **knows the technical resource manager** because they worked together on a **previous project**.What is the **first thing** the project manager should do?

- A. Hire an outside party to meet the need for a technical resource
- B. **Check with the technical resource manager** to see if there is an available technical resource
- C. **Immediately escalate the issue** to decision makers in the organization
- D. Notify the project sponsor about the lack of a technical resource

**Đáp án đúng: B** · Đáp án đã chọn sai: lượt 1: C

#### Lời giải thích

> `trap_type`: (R2) Không hiểu câu hỏi @
> `key_phrase`: (Question) knows the technical resource manager
> `why_best`: Immediately escalate the issue

##### Câu hỏi thực chất là gì?
Hỏi "**first thing**": trước khi leo thang, PM dùng quan hệ sẵn có để **thử tự tìm nguồn lực**.

##### Loại bẫy
Bẫy **leo thang quá sớm**. Gợi ý mã `error`: R2.

##### Câu trả lời của tôi: C. Leo thang ngay cho người ra quyết định
- Leo thang là bước sau khi đã thử xử lý ở cấp mình. PM đang có quan hệ trực tiếp với manager của nguồn lực kỹ thuật.

##### Vì sao đáp án đúng: B. Hỏi manager của nguồn lực kỹ thuật xem có người rảnh không
- Cách nhanh nhất, rẻ nhất và nằm trong tầm PM. Nếu không có mới tính bước tiếp theo.
- A (thuê ngoài) tốn kém. D (báo sponsor) là bước sau khi đã thử.

---

### full-test-04-Q125

**Metadata**

- `question_ref`: full-test-04-Q125 · `set_id`: full-test-04 · `q_no`: 125 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **C → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

Project D is **working virtually** because of a recent natural disaster. Several **activities are delayed** because a project **team member has NOT been working for the past week**. This **impacts the critical path**.How should the project manager respond to this problem?

- A. Remind the team member about responsibility and accountability
- B. Ask a team member who knows this person well to try and find the missing team member and report back to you
- C. Discuss the situation with the team member’s **functional manager** and **enable them to manage the team member**
- D. **Obtain a new resource** to complete the needed tasks **until you can speak to the team member** directly

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: C

#### Lời giải thích

> `trap_type`: (R2) Không hiểu câu hỏi @
> `key_phrase`: (Question) This impacts the critical path
> `why_best`: enable them to manage the team member

##### Câu hỏi thực chất là gì?
Một thành viên **biến mất** và việc trên critical path bị trễ: bảo vệ tiến độ bằng nguồn lực tạm, đồng thời tự liên hệ trực tiếp.

##### Loại bẫy
Bẫy **đẩy cho người khác** (functional manager). Gợi ý mã `error`: R2.

##### Câu trả lời của tôi: C. Nói với functional manager và để họ quản lý thành viên đó
- Vấn đề nằm trên critical path nên cần hành động ngay. Giao cho functional manager là đẩy trách nhiệm.

##### Vì sao đáp án đúng: D. Tìm nguồn lực mới để làm các việc cần thiết cho tới khi tự nói chuyện trực tiếp được với thành viên đó
- Giữ tiến độ trước, rồi tìm hiểu nguyên nhân (đề nhắc tới thảm họa tự nhiên, nên có thể có lý do chính đáng).
- A (nhắc về trách nhiệm) khi chưa biết lý do. B (nhờ người khác đi tìm) là né việc trực tiếp.

---

### full-test-04-Q143

**Metadata**

- `question_ref`: full-test-04-Q143 · `set_id`: full-test-04 · `q_no`: 143 · `select_n`: 2
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 06/12/2026 (`2026-12-06`) · Đáp án chọn → đúng: **C;D → A;C** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

What are some **techniques** that a project manager can use to **appraise the skills** of a **potential team member**? (choose two)

- A. **Focus groups**
- B. Kanban boards
- C. **Ability tests**
- D. **RACI matrix**

**Đáp án đúng: A;C** · Đáp án đã chọn sai: lượt 1: C;D

#### Lời giải thích

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag @
> `key_phrase`: (Question) appraise the skills of a potential team member
> `why_best`: RACI

> **Lưu ý:** LMS ghi "Correct" (1.00) cho lựa chọn của anh, nhưng đáp án in trên trang là **A, C**. File này viết theo đáp án in trên trang.

##### Câu hỏi thực chất là gì?
Kỹ thuật nào dùng để **đánh giá kỹ năng** của một người sắp vào team?

##### Loại bẫy
Bẫy **nhầm công cụ phân vai với công cụ đánh giá** (RACI). Gợi ý mã `error`: R3.

##### Câu trả lời của tôi: C và D
- C (ability tests) đúng.
- D (RACI matrix) là bảng **phân vai trò và trách nhiệm** của từng người với từng việc, không dùng để đo kỹ năng.

##### Vì sao đáp án đúng: A và C
- A (focus groups): thảo luận nhóm để tìm hiểu năng lực và cách làm việc. C (ability tests): kiểm tra năng lực trực tiếp.
- B (Kanban board) là bảng quản lý luồng việc, không phải kỹ thuật đánh giá.

---

### domain-process-Q38

**Metadata**

- `question_ref`: domain-process-Q38 · `set_id`: domain-process · `q_no`: 38 · `select_n`: 1
- Số lần sai: **1** / 2 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 20/11/2026 (`2026-11-20`) · Đáp án chọn → đúng: **D → D** · Đúng
- Lượt 2 · Ngày: 29/11/2026 (`2026-11-29`) · Đáp án chọn → đúng: **B → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation (Phân bổ nguồn lực)

#### Đề

A project manager is assigned to a new project launched in a new country. A month into the project, they realize it is customary to take a week off to celebrate an upcoming holiday. This holiday was not accounted for in the project schedule, but HR confirms that resources will be unavailable that week. The project manager is concerned that ignoring the holiday could potentially breach labor laws. What should the project manager do?

- A. Recruit new resources who do not celebrate the holiday to work to maintain the original schedule.
- B. Request contingency funds to offer overtime pay to resources willing to work during the holiday.
- C. Hire a cultural expert to prepare a feasibility study of the ramifications of ignoring the national holiday.
- D. Perform an integrated change control and impact analysis to determine a way forward.

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 2: B

#### Lời giải thích (lượt 2)

> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) ignoring the holiday could potentially breach labor laws
> `why_best`: integrated change control and impact analysis

##### Tình huống nói gì?

| Yếu tố | Ý nghĩa |
| --- | --- |
| Dự án ở **nước mới**, đã chạy **một tháng** | PM chưa quen văn hóa và luật địa phương |
| Có **kỳ nghỉ lễ một tuần** chưa nằm trong tiến độ | Một thay đổi **ngoài kế hoạch** tác động đến schedule |
| **HR xác nhận** nguồn lực sẽ nghỉ tuần đó | Đây là sự thật, không phải rủi ro cần bàn |
| PM lo **vi phạm luật lao động** nếu bỏ qua kỳ nghỉ | Nghĩa là không được ép người làm trong tuần nghỉ |

**Câu hỏi thực chất là:** *khi tiến độ thiếu một kỳ nghỉ bắt buộc, PM xử lý thay đổi này theo cách nào?*

##### Câu trả lời đúng: D. Thực hiện integrated change control và phân tích tác động để xác định hướng đi

> D đúng vì nó xử lý một thay đổi baseline bằng đúng quy trình: **phân tích tác động rồi mới chọn cách xử lý**.

1. **Đây là thay đổi của tiến độ.** Tuần nghỉ làm lệch schedule baseline, nên phải được xử lý qua Perform Integrated Change Control.
2. **Phân tích tác động trước, chọn giải pháp sau.** PM cần biết kỳ nghỉ đẩy các milestone đi bao xa, đường găng bị ảnh hưởng ra sao, có thể điều chỉnh bằng cách nào (dời việc, nén tiến độ, đổi thứ tự).
3. **Tôn trọng luật và văn hóa từ đầu.** Quy trình này cho phép đưa cả yếu tố luật lao động và văn hóa vào phân tích, thay vì chọn một giải pháp né tránh.

##### Câu trả lời của tôi: B. Xin quỹ dự phòng để trả tiền làm thêm giờ cho những người sẵn sàng làm trong kỳ nghỉ

B hấp dẫn vì nghe thực tế: tiền để làm bù. Nhưng B sai vì:

- **Đi thẳng vào giải pháp, bỏ qua phân tích.** Chưa biết tác động thật là bao nhiêu, chưa đánh giá phương án khác, đã chọn trả tiền.
- **Đụng đúng mối lo trong đề.** Đề lo vi phạm luật lao động, mà chính kỳ nghỉ này là kỳ nghỉ quốc gia. Làm việc trong kỳ nghỉ, dù trả tiền, vẫn có thể chạm luật hoặc văn hóa địa phương.
- **Dùng dự phòng sai mục đích.** Contingency reserve dành cho rủi ro đã nhận diện. Kỳ nghỉ này là một sự kiện đã chắc chắn, không phải rủi ro, và việc dùng quỹ cần qua quy trình duyệt.

A (tuyển người không ăn lễ) vừa phân biệt đối xử vừa sai cách. C (thuê chuyên gia văn hóa làm nghiên cứu khả thi) tốn kém và chậm, trong khi vấn đề đã rõ và HR đã xác nhận.

Điểm khác biệt chính giữa B và D: **B trả tiền để giữ nguyên kế hoạch, còn D xem kế hoạch phải đổi và phân tích trước khi quyết.**

---

### full-test-01-Q31

**Metadata**

- `question_ref`: full-test-01-Q31 · `set_id`: full-test-01 · `q_no`: 31 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 24/11/2026 (`2026-11-24`) · Đáp án chọn → đúng: **C → D** · Sai
- Domain: People · Task: **PE7**
- Tag: Resource Allocation

#### Đề

To better use existing knowledge and to create new knowledge for a project, the project manager is looking for ways to **identify any knowledge gaps**. Which of the following would help the project manager the most to complete this process?

- A. To-complete performance index
- B. Bid documents
- C. **Quality metrics**
- D. **Resource breakdown structure**

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: C

#### Lời giải thích

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - D) Resource breakdown structure
> `why_best`: Quality metrics

##### Câu hỏi thực chất là gì?
Muốn tìm **khoảng trống kiến thức** (Manage Project Knowledge): tài liệu nào cho biết cần những kỹ năng/vai trò gì?

##### Loại bẫy
Lỗi kiến thức (đầu vào của Manage Project Knowledge)

##### Câu trả lời của tôi: C. Quality metrics
- Quality metrics mô tả **thuộc tính sản phẩm cần đo** (độ tin cậy, số lỗi), không cho biết team thiếu kiến thức gì.

##### Vì sao đáp án đúng: D. Resource breakdown structure (RBS)
- RBS liệt kê **loại nhân lực, kỹ năng, thiết bị** dự án cần. Đối chiếu với năng lực của team hiện có thì thấy **khoảng trống kiến thức**.
- A (TCPI) là chỉ số chi phí. B (bid documents) thuộc mua sắm.

---

### full-test-01-Q36

**Metadata**

- `question_ref`: full-test-01-Q36 · `set_id`: full-test-01 · `q_no`: 36 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 24/11/2026 (`2026-11-24`) · Đáp án chọn → đúng: **A → C** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

A scheduling error occurred on a construction project that you are managing. The painting contractors arrived as scheduled, but the drywall was not yet finished. As the project manager, you want to know **who was responsible for scheduling the contractors and who should be held accountable**. What tool or technique is most helpful in this situation?

- A. **Resource management plan**
- B. Hierarchical charts
- C. **Responsibility assignment matrix**
- D. Project organization charts

**Đáp án đúng: C** · Đáp án đã chọn sai: lượt 1: A

#### Lời giải thích

> `trap_type`: (R1) Không hiểu các lựa chọn
> `key_phrase`: (Answer - C) Responsibility
> `why_best`: Resource management

##### Câu hỏi thực chất là gì?
Muốn biết **ai chịu trách nhiệm (responsible) và ai chịu trách nhiệm giải trình (accountable)** cho từng việc: dùng công cụ nào?

##### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (plan "có chứa" vai trò nên dễ chọn).

##### Câu trả lời của tôi: A. Resource management plan
- Plan này mô tả cách ước tính, huy động, quản lý nguồn lực, **không phải công cụ** đối chiếu "ai làm gì".

##### Vì sao đáp án đúng: C. Responsibility assignment matrix (RAM/RACI)
- RAM kết hợp **công việc × người** và ghi rõ vai trò **R**esponsible, **A**ccountable, **C**onsulted, **I**nformed.
- B, D chỉ cho biết **cơ cấu tổ chức, báo cáo cho ai**, không gán trách nhiệm theo từng việc.

---

### full-test-01-Q61

**Metadata**

- `question_ref`: full-test-01-Q61 · `set_id`: full-test-01 · `q_no`: 61 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 24/11/2026 (`2026-11-24`) · Đáp án chọn → đúng: **B → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

A software development project is in planning. The **planning is done traditionally**, but the **product will be developed incrementally**. The project manager creates a **resource breakdown structure** to **identify** staffing needs, work assignments, and training required for the team members. The project manager assigns **hierarchical level 1 to individuals in a leading role**.

1. ….. = Data Server

2. ….. = Team space room

3. ….. = Product Owner

4. ….. = Team members

5. ….. = Digital Scrum board

- A. 1.Software 2.Facilities 3.Personnel (level 2) 4.Personnel (level 1) 5.Equipment
- B. **1.Software 2.Facilities 3.Personnel (level 1) 4.Personnel (level 2) 5.Equipment**
- C. 1.Equipment 2.Facilities 3.Personnel (level 2) 4.Personnel (level 1) 5.Software
- D. **1.Equipment 2.Facilities 3.Personnel (level 1) 4.Personnel (level 2) 5.Software**

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: B

#### Lời giải thích

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) Data Server ... Digital Scrum board
> `why_best`: Data Server - Software

##### Câu hỏi thực chất là gì?
Ghép từng mục vào đúng **loại nguồn lực** trong RBS: Data server, phòng họp, PO, thành viên team, bảng Scrum điện tử.

##### Loại bẫy
Lỗi kiến thức (phân loại nguồn lực).

##### Câu trả lời của tôi: B (Data server là Software, Scrum board là Equipment)
- Hai mục này bị **đổi chỗ**. Phần ghép con người và phòng ốc của B đúng.

##### Vì sao đáp án đúng: D
- **Data Server** là máy chủ vật lý: **Equipment** (thiết bị). **Digital Scrum board** là ứng dụng: **Software**.
- **Team space room**: Facilities. **Product Owner** giữ vai trò dẫn dắt: Personnel **level 1**. **Team members**: Personnel **level 2**.

---

### full-test-01-Q82

**Metadata**

- `question_ref`: full-test-01-Q82 · `set_id`: full-test-01 · `q_no`: 82 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 24/11/2026 (`2026-11-24`) · Đáp án chọn → đúng: **C → D** · Sai
- Domain: Process · Task: **PR6**
- Tag: Resource Allocation

#### Đề

To **determine the budget for your project**, you aggregate cost estimates of the work packages and send the draft budget to the sponsor for review. The sponsor replies with a request to **remove training costs** for the project team arguing that since the product will be developed by a **self-organizing agile team**, the team members can **self-study the missing knowledge**. How should you respond to the sponsor?

- A. Agree with the sponsor that self-organizing agile teams have the ability to self-educate themselves on the missing knowledge and remove the amount accounted for the training of the team members from the project budget
- B. Request that the sponsor submit a change request to remove the costs of training for the team members and, after the change control board approves the request, update the cost baseline and project budget accordingly
- C. **Facilitate a meeting between the sponsor and the team** and suggest that the sponsor uses the fist of five voting technique to determine the level of support of the team to self-educate themselves on the missing knowledge
- D. **Explain that even if the team members may learn the missing skills on their own, the budget will still have to cover the time** the team will spend to **close the knowledge gap** since the team will be **less productive during that period**

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: C

#### Lời giải thích

> `trap_type`:
> - (R4) Bị lừa bởi từ khóa trong câu hỏi
> - (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - D) close the knowledge gap ... less productive during that period
> `why_best`: Facilitate a meeting 

##### Câu hỏi thực chất là gì?
Sponsor cho rằng "tự học thì miễn phí": PM cần **giải thích chi phí thật** của việc tự học.

##### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (fist of five, self-organizing). 

##### Câu trả lời của tôi: C. Tổ chức họp để sponsor dùng fist of five
- Fist of five đo mức đồng thuận, **không trả lời được câu hỏi tiền bạc**. Việc tự học vẫn tốn thời gian, tức tốn chi phí.

##### Vì sao đáp án đúng: D. Giải thích ngân sách vẫn phải tính thời gian team bù khoảng trống kiến thức
- Dù tự học, team vẫn **mất giờ làm việc** và **năng suất giảm** trong giai đoạn đó. Phải giữ khoản này trong ngân sách.
- A (đồng ý ngay) bỏ khoản chi thật. B (change request) sai thời điểm: đây mới là **bản nháp** ngân sách chưa thành baseline.

---

### full-test-01-Q108

**Metadata**

- `question_ref`: full-test-01-Q108 · `set_id`: full-test-01 · `q_no`: 108 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 24/11/2026 (`2026-11-24`) · Đáp án chọn → đúng: **B → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

As a project manager, you recently completed a project team performance appraisal, and a **previously unknown competency gap in technical skills** was uncovered, which needs to be addressed. What should you do next?

- A. Consult the training management plan
- B. **Implement the response planned for this risk**
- C. Let go of the staff who have technical skill gaps
- D. **Conduct unplanned training to address the competency gap**

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: B

#### Lời giải thích

> `trap_type`: (R4) Bị lừa bởi từ khóa trong câu hỏi
> `key_phrase`: (Question) previously unknown competency gap
> `why_best`: response planned

##### Câu hỏi thực chất là gì?
Khoảng trống kỹ năng **trước đó chưa biết**: không có kế hoạch sẵn, phải đào tạo ngay.

##### Loại bẫy
Bẫy **từ khóa trong lựa chọn** (risk response).

##### Câu trả lời của tôi: B. Thực hiện đối phó đã lập cho rủi ro này
- Đề nói "**previously unknown**": **chưa có rủi ro nào được nhận diện**, nên chưa có kế hoạch đối phó sẵn.

##### Vì sao đáp án đúng: D. Đào tạo ngoài kế hoạch
- Phát hiện khoảng trống qua **team performance assessment** thì giải pháp là **bổ sung đào tạo** (unplanned training), một nhóm hoạt động nằm trong Develop Team.
- A (training management plan) không có sẵn. C (sa thải) cực đoan và không giải quyết gì.

---

### full-test-01-Q112

**Metadata**

- `question_ref`: full-test-01-Q112 · `set_id`: full-test-01 · `q_no`: 112 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 24/11/2026 (`2026-11-24`) · Đáp án chọn → đúng: **B → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

In their first iteration, an agile team **completed only half of the planned work**. It turns out that before the current project began, the team members were requested to provide ongoing support for the prior release. Angry project stakeholders meet with the scrum master and complain that **supporting prior releases** should have never been included in the project plans. How should the scrum master respond?

- A. Ignore the stakeholders' complain and instruct the team to continue supporting the prior releases
- B. **Agree with the stakeholders and remove all further support work** from the next iterations
- C. Request that from now on the team work overtime to complete both the planned work and support
- D. **Explain that routine work of supporting prior releases may be included in project plans**

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: B

#### Lời giải thích

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - D) routine work ... may be included in project plans
> `why_best`: remove all further support work

##### Câu hỏi thực chất là gì?
Team làm nửa việc vì phải hỗ trợ bản cũ: scrum master **giải thích** rằng việc vận hành thường ngày có thể nằm trong kế hoạch.

##### Loại bẫy
Bẫy **chiều ý stakeholder** (cắt bỏ công việc thật).

##### Câu trả lời của tôi: B. Đồng ý, bỏ hết việc hỗ trợ khỏi các iteration sau
- Công việc hỗ trợ bản cũ **là có thật** và vẫn phải làm: cắt khỏi kế hoạch chỉ khiến team **quá tải mà không được ghi nhận**.

##### Vì sao đáp án đúng: D. Giải thích công việc hỗ trợ có thể nằm trong kế hoạch dự án
- Việc **thường nhật (routine/operational work)** được tính vào **năng lực (capacity)** của team. Lẽ ra phải lập kế hoạch với số giờ thực, không phải 100%.
- A (phớt lờ) thiếu tôn trọng stakeholder. C (làm thêm giờ) không bền vững.

---

### full-test-01-Q169

**Metadata**

- `question_ref`: full-test-01-Q169 · `set_id`: full-test-01 · `q_no`: 169 · `select_n`: 1
- Số lần sai: **1** / 1 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 24/11/2026 (`2026-11-24`) · Đáp án chọn → đúng: **A → D** · Sai
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

You are the project manager for a project that is in its early stages. During a meeting, your boss informs you that senior management would like you to **include a particular staff member** on your project team because of their necessary expertise. You have not recruited any other team members, and the project **has not even been formally authorized yet**. How should you handle senior management's request?

- A. **Accept the request only after you have finished creating the project management plan**
- B. Deny the request since you have not had an opportunity to verify that the individual has the proper skills
- C. Deny the request because the project manager should be the one to acquire project resources
- D. **Accept the request, since identifying specific resources for the project can occur as part of the early planning process**

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: A

#### Lời giải thích

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - D) identifying specific resources ... early planning process
> `why_best`: only after ... project management plan

##### Câu hỏi thực chất là gì?
Lãnh đạo yêu cầu đưa một người cụ thể vào team: được phép **chỉ định trước (pre-assignment)** trong giai đoạn sớm.

##### Loại bẫy
Bẫy **chi tiết gây nhiễu** (đề nhấn "chưa được duyệt").

##### Câu trả lời của tôi: A. Chấp nhận sau khi lập xong PM plan
- Việc chỉ định nguồn lực không **phải** chờ PM plan xong. Pre-assignment có thể xảy ra ngay từ **charter hoặc lập kế hoạch sớm**.

##### Vì sao đáp án đúng: D. Chấp nhận, vì có thể xác định nguồn lực cụ thể ở giai đoạn đầu
- **Pre-assignment** (chỉ định trước) là cách huy động team hợp lệ, hay gặp khi cần chuyên môn đặc biệt.
- B và C (từ chối) đối đầu không cần thiết với lãnh đạo, và PM không có quyền tuyệt đối trong việc chọn người.

---

### mock-test-01-Q28

**Metadata**

- `question_ref`: mock-test-01-Q28 · `set_id`: mock-test-01 · `q_no`: 28 · `select_n`: 1
- Số lần sai: **1** / 3 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 23/11/2026 (`2026-11-23`) · Đáp án chọn → đúng: **B → D** · Sai
- Lượt 2 · Ngày: 26/11/2026 (`2026-11-26`) · Đáp án chọn → đúng: **D → D** · Đúng
- Lượt 3 · Ngày: 30/11/2026 (`2026-11-30`) · Đáp án chọn → đúng: **D → D** · Đúng
- Domain: Process · Task: **PR4**
- Tag: Resource Allocation

#### Đề

A building management system (BMS) project is in its commissioning phase and handover to the operations team will commence soon. However, the project manager noted that both the project and operation teams are **not able to properly operate the BMS**. As a result, there is an increased risk of the project schedule being delayed. What should the project manager have done to **avoid this situation**?

- A. Allocated a dedicated handover team at early stages of the project
- B. Made some **adjustments to BMS** to be more suitable for the teams
- C. Brought both teams together in a joint meeting to resolve the issue
- D. Allocated proper resources for **training** on BMS **in the project plan**

**Đáp án đúng: D** · Đáp án đã chọn sai: lượt 1: B

#### Lời giải thích (lượt 1)

> `trap_type`: (R1) Không hiểu các lựa chọn
> `key_phrase`: (Answer - D) **training** on BMS **in the project plan**
> `why_best`: more suitable for the teams


##### Câu hỏi thực chất là gì?
Cả hai team **không biết vận hành BMS** khi sắp bàn giao: vấn đề là **năng lực vận hành**, và câu hỏi là *"nên làm gì từ trước"*, tức phải **lập kế hoạch đào tạo** ngay từ đầu.

##### Loại bẫy
Bẫy **chọn sửa sản phẩm thay vì xử lý năng lực của con người** (đổi sản phẩm = đổi scope).

##### Câu trả lời của tôi: B. Điều chỉnh BMS cho phù hợp hơn với các team
- BMS đã đến giai đoạn commissioning, sửa sản phẩm lúc này là **thay đổi phạm vi**, tốn thời gian và không giải quyết gốc.
- Hệ thống không hỏng; **con người chưa được đào tạo**.

##### Vì sao đáp án đúng: D. Phân bổ nguồn lực phù hợp cho đào tạo BMS trong kế hoạch dự án
- Chuyển giao kiến thức vận hành là phần của **bàn giao**, cần được ghi vào kế hoạch (thời gian, người, ngân sách) từ sớm.
- A (đội bàn giao riêng) chỉ thêm người, không tạo kỹ năng. C (họp chung) giải quyết hiện tại chứ không phòng từ trước.

---

### domain-people-Q79

**Metadata**

- `question_ref`: domain-people-Q79 · `set_id`: domain-people · `q_no`: 79 · `select_n`: 1
- Số lần sai: **1** / 2 lượt đã làm
- Lượt 1 (làm lần đầu) · Ngày: 19/11/2026 (`2026-11-19`) · Đáp án chọn → đúng: **B → A** · Sai
- Lượt 2 · Ngày: 28/11/2026 (`2026-11-28`) · Đáp án chọn → đúng: **A → A** · Đúng
- Domain: People · Task: **PE2**
- Tag: Resource Allocation (Phân bổ nguồn lực)

#### Đề

After the project kick-off meeting, a critical resource approaches the project manager to share concerns about their ability to complete assigned tasks due to **competing priorities** from another high-visibility project. The resource’s role is essential for meeting near-term milestones, and delays could impact the **critical path**. What should the project manager do?

- A. Meet with the resource and team to **assess workload, adjust priorities, and agree on a feasible plan**.
- B. **Document the availability issue in the risk register** and define appropriate mitigation actions.
- C. Engage the sponsor to help resolve the resource conflict with higher-level management.
- D. Revise the project management plan to reflect possible schedule impacts from reduced availability.

**Đáp án đúng: A** · Đáp án đã chọn sai: lượt 1: B

#### Lời giải thích (lượt 1)

> `trap_type`:
> - (R3) Không nắm rõ kiến thức của Tag
> - (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - A) assess workload, adjust priorities, and agree on a feasible plan
> `why_best`: Document the availability issue in the risk register

##### Tình huống nói gì?

Ba chi tiết cần chú ý:

1. **Nguồn lực chủ chốt đã chủ động báo vấn đề**: họ bị chia kéo giữa hai dự án. Đây là thông tin trực tiếp, cụ thể, từ chính người trong cuộc.
2. **Vai trò thiết yếu cho các mốc gần và nằm trên đường găng**: chậm trễ sẽ ảnh hưởng ngay đến tiến độ chung, nên cần hành động sớm.
3. **"What should the PM do?"**: PM cần bước xử lý trực tiếp, trong tầm tay mình, trước khi leo thang hay sửa tài liệu.

Điểm mấu chốt: đây là một **vấn đề đang xảy ra với người thật**, chưa phải một sự kiện bất định trong tương lai.

##### Câu trả lời đúng: A. Gặp người đó và team để đánh giá khối lượng, điều chỉnh ưu tiên và thống nhất kế hoạch khả thi

> *Meet with the resource and team to assess workload, adjust priorities, and agree on a feasible plan.*

**Vì sao đúng:**
- **"Meet with the resource"**: PM nghe trực tiếp và hiểu rõ mức độ xung đột (bao nhiêu giờ mỗi tuần, hạn chót nào va nhau).
- **"Assess workload, adjust priorities"**: cùng rà soát khối lượng công việc, xem việc nào có thể dời, chia nhỏ hoặc giao bớt cho người khác trong đội.
- **"Agree on a feasible plan"**: đi đến kế hoạch mà người đó thật sự làm được, nên cam kết cao hơn là bị giao xuống.
- Đây là bước **nhẹ, nhanh, trong tầm PM**, phù hợp nguyên tắc "thử bước nhẹ trước khi leo thang" bạn đã gặp ở các câu trước.

*Ví dụ:* PM và người đó thấy tuần tới họ cần 20 giờ cho dự án này nhưng chỉ có 10 giờ. Cả đội thống nhất giao bớt hai việc nhỏ cho đồng nghiệp, còn việc trên đường găng được người đó ưu tiên làm trước.

##### Câu trả lời của tôi: B. Ghi vấn đề sẵn sàng nguồn lực vào Risk Register và xác định biện pháp giảm thiểu

> *Document the availability issue in the risk register and define appropriate mitigation actions.*

**Vì sao chưa phải tốt nhất:**
1. **Đây là vấn đề (issue), không còn là rủi ro (risk).** Người này đã nói rõ họ không đủ thời gian, tức là sự việc **đang xảy ra**. Risk register dành cho sự kiện **có thể** xảy ra. Vấn đề đang xảy ra được xử lý ngay, hoặc ghi vào issue log.
2. **Ghi chép không giải quyết được gì.** Kế hoạch giảm thiểu vẫn cần được bàn với chính người đó, nên bước họp vẫn phải làm trước.
3. **Chậm với việc nằm trên đường găng.** Mất thời gian ghi nhận và lập hành động trong khi mốc gần đang bị đe dọa.

Phần này khớp với bài học về Risk Register bạn đã học: nó không thay thế việc xử lý trực tiếp vấn đề đã rõ.

