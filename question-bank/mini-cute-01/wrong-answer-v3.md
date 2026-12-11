## Question 9

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn @
> `key_phrase`: (Answer - D) work-in-progress limits
> `why_best`: reduce backlog items

### Tình huống nói gì?

- Biểu đồ **cumulative flow diagram** (CFD): dải **In Progress** phình ra qua nhiều sprint, còn dải **Done** đứng yên 3 sprint gần nhất.
- Sponsor lo trễ, Scrum Master thấy có **bottleneck** (nút thắt), PO lo mất niềm tin của stakeholder.

**Câu hỏi thực chất là:** *việc bắt đầu ngày càng nhiều mà không có việc nào xong, vậy PM xử lý nguyên nhân gốc là gì?*

### Câu trả lời đúng: D. Rà soát giới hạn work-in-progress (WIP limit) của team để xử lý các bottleneck

> D đúng vì CFD đang nói thẳng: **quá nhiều việc dang dở cùng lúc**. Cách chữa của Kanban là kiểm soát WIP, không phải thêm người hay thêm thời gian.

1. **Đọc biểu đồ trước.** Dải In Progress rộng ra = nhiều việc đã bắt đầu nhưng chưa xong. Dải Done phẳng = không có gì giao được. Hai điều này cùng chỉ về một chỗ: **WIP quá cao, dòng chảy bị kẹt**.
2. **WIP limit là công cụ đúng của Kanban.** Đặt trần số việc đang làm buộc team **hoàn thành việc cũ trước khi nhận việc mới**, và làm lộ ra chính xác chỗ bị kẹt.
3. **Xử lý nguyên nhân, không xử lý triệu chứng.** Chữa bottleneck thì Done mới tăng lại và stakeholder mới lấy lại được niềm tin.

### Câu trả lời của tôi: A. Ưu tiên và giảm bớt các backlog item, dồn nguồn lực để hoàn thành các hạng mục chính từ hai sprint trước

A nghe giống một cách "dọn dẹp" hợp lý, nhưng không đụng tới nguyên nhân:

- **Backlog không phải chỗ bị kẹt.** Backlog là việc **chưa bắt đầu**, nằm ngoài dải In Progress. Cắt bớt nó không làm dải In Progress hẹp lại.
- **Cắt phạm vi là quyết định lớn.** Giảm backlog đụng tới scope và ưu tiên, cần PO và sponsor đồng ý. Đây không phải việc PM làm đầu tiên khi mới thấy dấu hiệu nghẽn.
- **"Dồn nguồn lực" vẫn để nguyên cách làm cũ.** Nếu team vẫn nhận việc thoải mái, vài sprint sau In Progress sẽ phình lại.
- **Từ khóa lôi kéo:** "prioritize", "reduce" và "key items" nghe rất giống ngôn ngữ của người quản lý giỏi. Nhưng đề hỏi về **dòng chảy công việc đang làm**, không hỏi về danh sách việc sắp làm.

Hai đáp án còn lại cũng sai theo cách quen thuộc:

- **B (thêm nguồn lực):** thêm người vào hệ thống đang nghẽn thường làm **WIP tăng thêm**, vì có thêm người nhận thêm việc dang dở. Người mới còn cần thời gian hòa nhập.
- **C (kéo dài sprint):** phá vỡ **time-box** của sprint và chỉ che triệu chứng. Sprint dài hơn thì việc dở dang cũng nhiều hơn.

Nói gọn: A là **bớt việc chưa làm**, D là **bớt việc đang làm dở**. CFD cho thấy vấn đề nằm ở vế sau.

### Lưu ý

- Câu này anh đã chọn **D đúng ở lượt 1 và lượt 2**, lượt 3 chọn A. Đây là câu "đúng rồi quên lại" (regressed), nên cần nhớ **dấu hiệu đọc CFD**: *In Progress phình + Done phẳng = WIP quá nhiều, dùng WIP limit*.
- Mã `trap_type` ở đầu là phán đoán của tôi (đánh `@` để anh xem lại). Nếu thật ra anh chọn A vì không nhớ ý nghĩa dải In Progress của CFD thì đổi thành R3. Tag của câu này là **Kanban Method & Workflow Visualization**.
