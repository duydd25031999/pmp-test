# **Agile Quality & Engineering Practices (Chất lượng & Kỹ thuật XP):** XP (eXtreme Programming) 10 Practices, Test-Driven Development (TDD), Pair Programming, Refactoring, Technical Debt, Definition of Ready (DoR) & Definition of Done (DoD), Poka-Yoke, Giảm thiểu Gold Plating, MVP & Prototyping. 

## **Main Knowledge**

### **Định nghĩa hoàn thành (Definition of Done - DoD)** 

- Biên bản cam kết chất lượng dạng nhị phân (Đạt hoặc Không đạt), quy định các checkpoint bắt buộc (như viết unit test đạt 80% coverage, code review, quét bảo mật) để một Product Backlog Item được công nhận là một Increment hữu dụng. 
*   **Chất lượng không được giảm (No reduction in quality):** Scrum Guide nhấn mạnh chất lượng là thứ không bao giờ được phép thương lượng hay cắt giảm trong Sprint để chạy đua tiến độ.

### eXtreme Programming

- **Vòng lặp TDD (eXtreme Programming):** Test-Driven Development đảo ngược tư duy code truyền thống bằng cách viết test trước rồi mới viết code. 
- Vận hành qua 3 pha: 
1. **Red**; viết test và chạy tạch
2. **Green** viết code tối giản để test pass
3. **Refactor**: dọn dẹp mã nguồn, tối ưu cấu trúc mà không đổi hành vi.

### **Nợ kỹ thuật (Technical Debt):** 

- Là hệ quả của việc code ẩu, bỏ qua refactoring để ép tiến độ nhanh. 
= Nợ kỹ thuật tích tụ sẽ làm mục rữa kiến trúc phần mềm, khiến chi phí thay đổi tăng theo cấp số nhân và cuối cùng kéo sập hoàn toàn tốc độ bàn giao của đội ngũ.


### Definition of Ready (DoR)

- **Cánh cổng chất lượng đầu vào (Input Quality Gate):** DoR là một bộ checklist các tiêu chí mà đội ngũ phát triển (Developers) và Product Owner cùng thống nhất. 
	- Một User Story/yêu cầu chỉ được phép kéo từ Product Backlog vào Sprint Planning khi và chỉ khi nó thỏa mãn 100% tiêu chí DoR.
- **"Lá chắn" chống phình phạm vi & ách tắc (Shield against Scope Creep & Blockers):** DoR đóng vai trò như một bộ lọc ngăn chặn những yêu cầu mập mờ, thiếu thông tin hoặc còn vướng phụ thuộc bên ngoài gia nhập vào Sprint, giúp đội ngũ không bị kẹt việc giữa chừng.
- **Bộ tiêu chí chuẩn của một DoR:**
  1. Thỏa mãn đầy đủ **6 tiêu chí INVEST** (*Independent - Negotiable - Valuable - Estimable - Small - Testable*).
  2. Đã được làm rõ tiêu chí nghiệm thu (**Acceptance Criteria**) qua các buổi thảo luận "Three Amigos" (BA + Dev + QA) .
  3. Đã được ước lượng dung lượng công việc (*Story Points*).
  4. Đã giải quyết hoặc loại bỏ các rào cản phụ thuộc bên ngoài (*External Dependencies*).

> Sự khác biệt cốt lõi: DoR vs. DoD

| Tiêu chí so sánh | Definition of Ready (DoR) | Definition of Done (DoD) |
| :--- | :--- | :--- |
| **Bản chất** | **Tiêu chuẩn ĐẦU VÀO** (*Input Gate*) [cite: 398] | **Tiêu chuẩn ĐẦU RA** (*Output Gate*) |
| **Thời điểm áp dụng** | **Đầu Sprint** (trong buổi *Sprint Planning* hoặc *Backlog Refinement*) | **Xuyên suốt & Cuối Sprint** (khi hoàn tất phát triển/kiểm thử để đóng ticket)  |
| **Câu hỏi cốt lõi** | *"Yêu cầu này đã đủ rõ ràng, đủ nhỏ và sẵn sàng để team BẮT ĐẦU làm chưa?"* | *"Sản phẩm này đã đạt chuẩn chất lượng, chạy mượt mà và sẵn sàng BÀN GIAO chưa?"*  |
| **Đối tượng bảo vệ** | Bảo vệ **Đội ngũ kỹ thuật (Developers)** không bị kéo việc ẩu/mập mờ vào Sprint. | Bảo vệ **Khách hàng / Người dùng cuối** không nhận phải sản phẩm lỗi hay kém chất lượng . |
| **Ví dụ ví von** | **Nguyên liệu đã sơ chế xong**, thịt rửa sạch, rau thái nhỏ, gia vị sẵn sàng mới cho vào chảo. | **Món ăn đã chín hoàn hảo**, trang trí đẹp mắt, nêm nếm vừa miệng mới dọn lên bàn cho khách ăn. |
