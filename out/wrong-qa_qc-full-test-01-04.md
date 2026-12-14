# Câu sai của tag Quality Assurance vs. Quality Control — full-test-01, full-test-04

- **Tag:** `qa_qc` · Quality Assurance vs. Quality Control · `knowledge/pmp_qa_qc.md` (tag câu hỏi: QA & QC (Đảm bảo & Kiểm soát chất lượng); Quality Assurance vs. Quality Control)
- **Nguồn:** `question.md` và `wrong-answer-v*.md` của từng đề (chép nguyên văn, chỉ hạ một cấp tiêu đề và chỉnh đường dẫn ảnh); metadata từ `data/questions.csv`, `data/attempts.csv`, `data/eco_tasks.csv`
- **Sắp xếp:** số lượt sai giảm dần, rồi thời điểm lượt sai đầu tiên (cũ trước), rồi đề và số câu
- **Tạo ngày:** 14/12/2026 · 9 câu sai / 14 câu có tag trong các đề này

| # | Câu | Số lượt sai | Các lượt (ngày: chọn) | Đáp án đúng | Task |
| --- | --- | --- | --- | --- | --- |
| 1 | [full-test-01-Q35](#1-full-test-01-q35) | 2/2 | L1 24/11/2026: A ❌; L2 12/12/2026: A ❌ | D | PR7 |
| 2 | [full-test-01-Q87](#2-full-test-01-q87) | 2/2 | L1 24/11/2026: C ❌; L2 12/12/2026: C ❌ | D | PR7 |
| 3 | [full-test-01-Q88](#3-full-test-01-q88) | 2/2 | L1 24/11/2026: D ❌; L2 12/12/2026: D ❌ | C | PR6 |
| 4 | [full-test-01-Q99](#4-full-test-01-q99) | 2/2 | L1 24/11/2026: D ❌; L2 12/12/2026: D ❌ | B | BE6 |
| 5 | [full-test-01-Q117](#5-full-test-01-q117) | 2/2 | L1 24/11/2026: C ❌; L2 12/12/2026: C ❌ | A | PR4 |
| 6 | [full-test-01-Q123](#6-full-test-01-q123) | 1/2 | L1 24/11/2026: B ❌; L2 12/12/2026: D ✅ | D | PR7 |
| 7 | [full-test-04-Q86](#7-full-test-04-q86) | 1/2 | L1 06/12/2026: C ❌; L2 13/12/2026: D ✅ | D | PR7 |
| 8 | [full-test-04-Q88](#8-full-test-04-q88) | 1/2 | L1 06/12/2026: B ❌; L2 13/12/2026: C ✅ | C | PR7 |
| 9 | [full-test-01-Q69](#9-full-test-01-q69) | 1/2 | L1 24/11/2026: D ✅; L2 12/12/2026: B ❌ | D | PR7 |

---

## 1. full-test-01-Q35

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-01` · Question 35 |
| Domain | process |
| Task | PR7 — Plan and optimize quality of products/deliverables |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **D** |
| Số lượt sai | 2/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 24/11/2026 | full-test-01-r1 | 1 | mcq | A | ❌ sai | R3 | (Answer - D) scope statement | requirements management plan |
| 2 | 12/12/2026 | full-test-01-r2 | 0 | mcq | A | ❌ sai | chưa ghi | – | – |

### Đề (`full-test-01/question.md`)

A project manager is developing a **quality management plan** for a project to design a medical device. Given the nature of the product, quality will play a vital role. Additionally, the **acceptance criteria** for the **project deliverables** will have a direct impact on quality standards. The project manager wants to **gain an understanding** of the acceptance criteria. **What document** should the project manager review for this purpose?

- A. **The requirements management plan**
- B. The acceptance criteria register
- C. The project charter
- D. **The scope statement**

### Lời giải lượt 1 (24/11/2026, chọn A) · `full-test-01/wrong-answer-v1.md`

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - D) scope statement
> `why_best`: requirements management plan

#### Câu hỏi thực chất là gì?
Muốn biết **tiêu chí chấp nhận** của sản phẩm: tài liệu nào ghi?

#### Loại bẫy
Lỗi kiến thức (tài liệu nào chứa gì).

#### Câu trả lời của tôi: A. Requirements management plan
- Tài liệu này mô tả **cách quản lý yêu cầu** (lập, theo dõi, báo cáo), không chứa tiêu chí chấp nhận.

#### Vì sao đáp án đúng: D. Scope statement
- Project scope statement ghi **mô tả phạm vi, deliverable, tiêu chí chấp nhận, loại trừ, giả định, ràng buộc**.
- B (acceptance criteria register) **không có** trong PMBOK. C (project charter) chỉ có mức cao.

### Lời giải lượt 2 (12/12/2026, chọn A) · `full-test-01/wrong-answer-v2.md`

> **(Repeated)** Lượt 2 chọn lại đúng đáp án sai của lượt 1. Lời giải giữ nguyên từ `wrong-answer-v1.md`; các dòng `trap_type`, `key_phrase`, `why_best` bên dưới là phân loại anh ghi ở lượt 1, xem lại còn đúng không.

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - D) scope statement
> `why_best`: requirements management plan

#### Câu hỏi thực chất là gì?
Muốn biết **tiêu chí chấp nhận** của sản phẩm: tài liệu nào ghi?

#### Loại bẫy
Lỗi kiến thức (tài liệu nào chứa gì).

#### Câu trả lời của tôi: A. Requirements management plan
- Tài liệu này mô tả **cách quản lý yêu cầu** (lập, theo dõi, báo cáo), không chứa tiêu chí chấp nhận.

#### Vì sao đáp án đúng: D. Scope statement
- Project scope statement ghi **mô tả phạm vi, deliverable, tiêu chí chấp nhận, loại trừ, giả định, ràng buộc**.
- B (acceptance criteria register) **không có** trong PMBOK. C (project charter) chỉ có mức cao.

---

## 2. full-test-01-Q87

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-01` · Question 87 |
| Domain | process |
| Task | PR7 — Plan and optimize quality of products/deliverables |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **D** |
| Số lượt sai | 2/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 24/11/2026 | full-test-01-r1 | 1 | mcq | C | ❌ sai | R3 | (Question) 3.4 defects per million opportunities (DPMO) | Three Sigma |
| 2 | 12/12/2026 | full-test-01-r2 | 0 | mcq | C | ❌ sai | chưa ghi | – | – |

### Đề (`full-test-01/question.md`)

A project manager is executing the quality management plan of a project to manufacture a new reusable rocket to launch commercial satellites. Due to the extremely high cost of failure, the tolerances for the parts are held to a very exacting standard. The project manager has established a threshold of **no more than 3.4 defects per million opportunities (DPMO)**. What is the best approach to accomplish this goal?

- A. Perform the Plan-do-check-act process
- B. Design for X (DfX) is the most appropriate tool
- C. **Utilize the Three Sigma quality improvement technique**
- D. **Use Six Sigma as a quality improvement methodology**

### Lời giải lượt 1 (24/11/2026, chọn C) · `full-test-01/wrong-answer-v1.md`

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) 3.4 defects per million opportunities (DPMO)
> `why_best`: Three Sigma

#### Câu hỏi thực chất là gì?
Mục tiêu **3,4 lỗi trên một triệu cơ hội** là chuẩn của phương pháp nào?

#### Loại bẫy
Bẫy **từ khóa** (Three vs Six).

#### Câu trả lời của tôi: C. Three Sigma
- Three Sigma tương ứng khoảng **66.800 lỗi/triệu**, còn xa mới đạt 3,4.

#### Vì sao đáp án đúng: D. Six Sigma
- **Six Sigma = 3,4 DPMO.** Đây là kiến thức nhớ thuộc lòng.
- A (PDCA) là vòng cải tiến, không có mức lỗi. B (DfX) là thiết kế để tối ưu một thuộc tính sản phẩm.

### Lời giải lượt 2 (12/12/2026, chọn C) · `full-test-01/wrong-answer-v2.md`

> **(Repeated)** Lượt 2 chọn lại đúng đáp án sai của lượt 1. Lời giải giữ nguyên từ `wrong-answer-v1.md`; các dòng `trap_type`, `key_phrase`, `why_best` bên dưới là phân loại anh ghi ở lượt 1, xem lại còn đúng không.

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) 3.4 defects per million opportunities (DPMO)
> `why_best`: Three Sigma

#### Câu hỏi thực chất là gì?
Mục tiêu **3,4 lỗi trên một triệu cơ hội** là chuẩn của phương pháp nào?

#### Loại bẫy
Bẫy **từ khóa** (Three vs Six).

#### Câu trả lời của tôi: C. Three Sigma
- Three Sigma tương ứng khoảng **66.800 lỗi/triệu**, còn xa mới đạt 3,4.

#### Vì sao đáp án đúng: D. Six Sigma
- **Six Sigma = 3,4 DPMO.** Đây là kiến thức nhớ thuộc lòng.
- A (PDCA) là vòng cải tiến, không có mức lỗi. B (DfX) là thiết kế để tối ưu một thuộc tính sản phẩm.

---

## 3. full-test-01-Q88

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-01` · Question 88 |
| Domain | process |
| Task | PR6 — Plan and manage finance |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **C** |
| Số lượt sai | 2/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 24/11/2026 | full-test-01-r1 | 1 | mcq | D | ❌ sai | R5 | (Answer - C) root cause analysis | cost reduction analysis |
| 2 | 12/12/2026 | full-test-01-r2 | 0 | mcq | D | ❌ sai | chưa ghi | – | – |

### Đề (`full-test-01/question.md`)

A team of efficiency experts hired by your company has concluded that the **transportation costs associated with your project are excessive**. You have been requested by the sponsor to **cut the costs**. What is your best course of action?

- A. Carry out a trend analysis
- B. Use a decision tree analysis
- C. **Perform a root cause analysis**
- D. **Conduct a cost reduction analysis**

### Lời giải lượt 1 (24/11/2026, chọn D) · `full-test-01/wrong-answer-v1.md`

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - C) root cause analysis
> `why_best`: cost reduction analysis

#### Câu hỏi thực chất là gì?
Chi phí vận chuyển cao: **trước khi cắt**, phải biết **vì sao nó cao**.

#### Loại bẫy
Bẫy **từ khóa trong lựa chọn** ("cost reduction" bám theo "cut costs").

#### Câu trả lời của tôi: D. Phân tích giảm chi phí
- Chọn theo từ khóa. Đây không phải kỹ thuật chuẩn để **tìm nguyên nhân**: mới là đi tìm cách cắt mà chưa hiểu nguyên nhân.

#### Vì sao đáp án đúng: C. Phân tích nguyên nhân gốc (root cause analysis)
- Biết **vì sao chi phí vận chuyển cao** (tuyến đường, nhà cung cấp, đóng gói...) mới cắt đúng chỗ, không ảnh hưởng chất lượng hay tiến độ.
- A (trend analysis) và B (decision tree) không trả lời câu hỏi "nguyên nhân là gì".

### Lời giải lượt 2 (12/12/2026, chọn D) · `full-test-01/wrong-answer-v2.md`

> **(Repeated)** Lượt 2 chọn lại đúng đáp án sai của lượt 1. Lời giải giữ nguyên từ `wrong-answer-v1.md`; các dòng `trap_type`, `key_phrase`, `why_best` bên dưới là phân loại anh ghi ở lượt 1, xem lại còn đúng không.

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: (Answer - C) root cause analysis
> `why_best`: cost reduction analysis

#### Câu hỏi thực chất là gì?
Chi phí vận chuyển cao: **trước khi cắt**, phải biết **vì sao nó cao**.

#### Loại bẫy
Bẫy **từ khóa trong lựa chọn** ("cost reduction" bám theo "cut costs").

#### Câu trả lời của tôi: D. Phân tích giảm chi phí
- Chọn theo từ khóa. Đây không phải kỹ thuật chuẩn để **tìm nguyên nhân**: mới là đi tìm cách cắt mà chưa hiểu nguyên nhân.

#### Vì sao đáp án đúng: C. Phân tích nguyên nhân gốc (root cause analysis)
- Biết **vì sao chi phí vận chuyển cao** (tuyến đường, nhà cung cấp, đóng gói...) mới cắt đúng chỗ, không ảnh hưởng chất lượng hay tiến độ.
- A (trend analysis) và B (decision tree) không trả lời câu hỏi "nguyên nhân là gì".

---

## 4. full-test-01-Q99

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-01` · Question 99 |
| Domain | be |
| Task | BE6 — Continuous improvement |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **B** |
| Số lượt sai | 2/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 24/11/2026 | full-test-01-r1 | 1 | mcq | D | ❌ sai | R5 | Control Quality | Direct and Manage Project |
| 2 | 12/12/2026 | full-test-01-r2 | 0 | mcq | D | ❌ sai | chưa ghi | – | – |

### Đề (`full-test-01/question.md`)

You are managing a project to build 100 site towers, and you have just completed building the 50th tower. To mark the successful completion of this first significant milestone, you hold a celebration where you share the developments, challenges, and lessons learned so far on the project. In what process will you **use this information and knowledge gained so far to improve the future performance of the project**?

- A. Perform Continuous Improvement
- B. **Direct and Manage Project Work**
- C. Manage Quality
- D. **Control Quality**

### Lời giải lượt 1 (24/11/2026, chọn D) · `full-test-01/wrong-answer-v1.md`

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: Control Quality
> `why_best`: Direct and Manage Project

#### Câu hỏi thực chất là gì?
Bài học (lessons learned) đã có: **ở quy trình nào được dùng để cải thiện công việc sắp tới**?

#### Loại bẫy
Bẫy **từ khóa trong lựa chọn**.

#### Câu trả lời của tôi: D. Control Quality
- Control Quality **kiểm tra deliverable** so với yêu cầu chất lượng. Không phải nơi áp dụng bài học chung của cả dự án.

#### Vì sao đáp án đúng: B. Direct and Manage Project Work
- Lessons learned register là **đầu vào** của Direct and Manage Project Work: bài học từ giai đoạn trước được dùng cho phần việc **còn lại** để cải thiện hiệu suất.
- A (Perform Continuous Improvement) **không phải** quy trình PMBOK. C (Manage Quality) chỉ gói trong phạm vi chất lượng.

### Lời giải lượt 2 (12/12/2026, chọn D) · `full-test-01/wrong-answer-v2.md`

> **(Repeated)** Lượt 2 chọn lại đúng đáp án sai của lượt 1. Lời giải giữ nguyên từ `wrong-answer-v1.md`; các dòng `trap_type`, `key_phrase`, `why_best` bên dưới là phân loại anh ghi ở lượt 1, xem lại còn đúng không.

> `trap_type`: (R5) Bị lừa bởi từ khóa trong lựa chọn
> `key_phrase`: Control Quality
> `why_best`: Direct and Manage Project

#### Câu hỏi thực chất là gì?
Bài học (lessons learned) đã có: **ở quy trình nào được dùng để cải thiện công việc sắp tới**?

#### Loại bẫy
Bẫy **từ khóa trong lựa chọn**.

#### Câu trả lời của tôi: D. Control Quality
- Control Quality **kiểm tra deliverable** so với yêu cầu chất lượng. Không phải nơi áp dụng bài học chung của cả dự án.

#### Vì sao đáp án đúng: B. Direct and Manage Project Work
- Lessons learned register là **đầu vào** của Direct and Manage Project Work: bài học từ giai đoạn trước được dùng cho phần việc **còn lại** để cải thiện hiệu suất.
- A (Perform Continuous Improvement) **không phải** quy trình PMBOK. C (Manage Quality) chỉ gói trong phạm vi chất lượng.

---

## 5. full-test-01-Q117

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-01` · Question 117 |
| Domain | process |
| Task | PR4 — Plan and manage resources |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **A** |
| Số lượt sai | 2/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 24/11/2026 | full-test-01-r1 | 1 | mcq | C | ❌ sai | R2 | (Question) temporarily reassigned | Submit a change request |
| 2 | 12/12/2026 | full-test-01-r2 | 0 | mcq | C | ❌ sai | chưa ghi | – | – |

### Đề (`full-test-01/question.md`)

The **quality management** has been perfect for the project up to this point. Suddenly, the **quality assurance (QA) lead** who developed and performed most of the **quality activities** for the project has been **temporarily reassigned** to **help another project**. What should the project manager do?

- A. **Assign another team member to carry out the originally planned quality activities**
- B. Pause quality activities until the QA lead returns to the project
- C. **Submit a change request to adjust the cost baseline and the schedule baseline**
- D. Request the team to develop replacement quality activities

### Lời giải lượt 1 (24/11/2026, chọn C) · `full-test-01/wrong-answer-v1.md`

> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) temporarily reassigned
> `why_best`: Submit a change request

#### Câu hỏi thực chất là gì?
Chỉ **người** thay đổi, kế hoạch chất lượng vẫn tốt: giao việc cho người khác là đủ.

#### Loại bẫy
Bẫy **nhảy cóc / làm quá**.

#### Câu trả lời của tôi: C. Nộp change request chỉnh cost và schedule baseline
- Chưa có dấu hiệu nào cho thấy baseline phải đổi. Kế hoạch vẫn nguyên, chỉ thiếu một người thực hiện.

#### Vì sao đáp án đúng: A. Giao các hoạt động chất lượng đã lập cho thành viên khác
- Giữ nguyên **hoạt động chất lượng đã lên kế hoạch**, chỉ **đổi người thực hiện**.
- B (tạm dừng) làm chất lượng bị bỏ hở. D (lập hoạt động thay thế) là phát minh lại thứ đã tốt.

### Lời giải lượt 2 (12/12/2026, chọn C) · `full-test-01/wrong-answer-v2.md`

> **(Repeated)** Lượt 2 chọn lại đúng đáp án sai của lượt 1. Lời giải giữ nguyên từ `wrong-answer-v1.md`; các dòng `trap_type`, `key_phrase`, `why_best` bên dưới là phân loại anh ghi ở lượt 1, xem lại còn đúng không.

> `trap_type`: (R2) Không hiểu câu hỏi
> `key_phrase`: (Question) temporarily reassigned
> `why_best`: Submit a change request

#### Câu hỏi thực chất là gì?
Chỉ **người** thay đổi, kế hoạch chất lượng vẫn tốt: giao việc cho người khác là đủ.

#### Loại bẫy
Bẫy **nhảy cóc / làm quá**.

#### Câu trả lời của tôi: C. Nộp change request chỉnh cost và schedule baseline
- Chưa có dấu hiệu nào cho thấy baseline phải đổi. Kế hoạch vẫn nguyên, chỉ thiếu một người thực hiện.

#### Vì sao đáp án đúng: A. Giao các hoạt động chất lượng đã lập cho thành viên khác
- Giữ nguyên **hoạt động chất lượng đã lên kế hoạch**, chỉ **đổi người thực hiện**.
- B (tạm dừng) làm chất lượng bị bỏ hở. D (lập hoạt động thay thế) là phát minh lại thứ đã tốt.

---

## 6. full-test-01-Q123

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-01` · Question 123 |
| Domain | process |
| Task | PR7 — Plan and optimize quality of products/deliverables |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **D** |
| Số lượt sai | 1/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 24/11/2026 | full-test-01-r1 | 1 | mcq | B | ❌ sai | R3 | (Question) breaks down the causes ... into discrete branches | Tornado |
| 2 | 12/12/2026 | full-test-01-r2 | 0 | mcq | D | ✅ đúng | – | – | – |

### Đề (`full-test-01/question.md`)

A project manager is leading an agile research and development project. The project team is using a diagram, which **breaks down the causes of an identified problem into discrete branches** to determine the main cause of the problem. Which diagram might the project team be using in this situation?

- A. Pareto diagram
- B. **Tornado diagram**
- C. Matrix diagram
- D. **Ishikawa diagram**

### Lời giải lượt 1 (24/11/2026, chọn B) · `full-test-01/wrong-answer-v1.md`

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) breaks down the causes ... into discrete branches
> `why_best`: Tornado

#### Câu hỏi thực chất là gì?
Sơ đồ chia **nguyên nhân thành các nhánh**: đó là **xương cá (Ishikawa/fishbone)**.

#### Loại bẫy
Lỗi kiến thức (tên sơ đồ).

#### Câu trả lời của tôi: B. Tornado diagram
- Tornado dùng trong **phân tích độ nhạy** của rủi ro (biến nào ảnh hưởng nhiều nhất), không phải tìm nguyên nhân.

#### Vì sao đáp án đúng: D. Ishikawa diagram
- Ishikawa (cause-and-effect/fishbone): **vấn đề ở "đầu cá", nguyên nhân tách thành các nhánh** (con người, quy trình, công cụ...).
- A (Pareto): biểu đồ cột tần suất, tìm vài nguyên nhân chiếm đa số. C (matrix diagram): quan hệ giữa các nhóm dữ liệu.

---

## 7. full-test-04-Q86

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-04` · Question 86 |
| Domain | process |
| Task | PR7 — Plan and optimize quality of products/deliverables |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **D** |
| Số lượt sai | 1/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 06/12/2026 | full-test-04-r1 | 1 | mcq | C | ❌ sai | R3 | (Question) something needs to be changed in the production line | Affinity |
| 2 | 13/12/2026 | full-test-04-r2 | 0 | mcq | D | ✅ đúng | – | – | – |

### Đề (`full-test-04/question.md`)

A skincare company reports **growing customer complaints** about an **underweight product**. A project manager needs to determine if **something needs to be changed in the production line**.Which **tool or technique** can the project manager use for this task?

- A. Scatter diagram
- B. Histogram
- C. **Affinity diagram**
- D. **Control chart**

### Lời giải lượt 1 (06/12/2026, chọn C) · `full-test-04/wrong-answer-v1.md`

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) something needs to be changed in the production line
> `why_best`: Affinity

#### Câu hỏi thực chất là gì?
Cần biết quy trình sản xuất có còn **trong tầm kiểm soát** hay đã lệch, để quyết định có chỉnh dây chuyền không.

#### Loại bẫy
Lỗi kiến thức (chọn công cụ chất lượng).

#### Câu trả lời của tôi: C. Affinity diagram
- Affinity diagram nhóm các ý tưởng hoặc dữ liệu định tính. Nó không đo biến động của quy trình.

#### Vì sao đáp án đúng: D. Control chart
- Control chart vẽ dữ liệu quy trình **theo thời gian** với giới hạn trên và dưới. Điểm vượt giới hạn hoặc xu hướng bất thường cho biết cần chỉnh dây chuyền.
- A (scatter) cho thấy quan hệ giữa hai biến. B (histogram) cho phân bố nhưng không cho thấy diễn biến theo thời gian.

---

## 8. full-test-04-Q88

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-04` · Question 88 |
| Domain | process |
| Task | PR7 — Plan and optimize quality of products/deliverables |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **C** |
| Số lượt sai | 1/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 06/12/2026 | full-test-04-r1 | 1 | mcq | B | ❌ sai | R3 | (Question) randomly chooses 100 products | assurance |
| 2 | 13/12/2026 | full-test-04-r2 | 0 | mcq | C | ✅ đúng | – | – | – |

### Đề (`full-test-04/question.md`)

A project is in the **execution stage**. Based on the originally approved blueprint, **1,000 products were developed**. The project team **randomly chooses 100 products** to **evaluate against the quality plan**. What is the project team undertaking?

- A. Control procurement
- B. **Quality assurance**
- C. **Statistical sampling**
- D. Process audit

### Lời giải lượt 1 (06/12/2026, chọn B) · `full-test-04/wrong-answer-v1.md`

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Question) randomly chooses 100 products
> `why_best`: assurance

#### Câu hỏi thực chất là gì?
Chọn ngẫu nhiên 100 trong 1.000 sản phẩm để kiểm tra: đó là **lấy mẫu thống kê**.

#### Loại bẫy
Bẫy **nhầm quality assurance với quality control**.

#### Câu trả lời của tôi: B. Quality assurance
- Quality assurance kiểm tra **quy trình** có được tuân thủ và cải tiến không. Ở đây team kiểm tra **sản phẩm** theo mẫu.

#### Vì sao đáp án đúng: C. Statistical sampling (lấy mẫu thống kê)
- Chọn một phần mẫu đại diện để đánh giá thay vì kiểm tra hết là kỹ thuật của Control Quality.
- A (Control procurement) là quản lý hợp đồng. D (Process audit) là rà soát quy trình.

---

## 9. full-test-01-Q69

### Metadata

| Trường | Giá trị |
| --- | --- |
| Bài test | `full-test-01` · Question 69 |
| Domain | process |
| Task | PR7 — Plan and optimize quality of products/deliverables |
| Tags | Quality Assurance vs. Quality Control |
| Số đáp án phải chọn | 1 |
| Đáp án đúng | **D** |
| Số lượt sai | 1/2 |

| Lượt | Ngày | Session | Lượt đầu | Dạng | Chọn | Kết quả | trap_type | key_phrase | why_best |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 24/11/2026 | full-test-01-r1 | 1 | mcq | D | ✅ đúng | – | – | – |
| 2 | 12/12/2026 | full-test-01-r2 | 0 | mcq | B | ❌ sai | chưa ghi | – | – |

### Đề (`full-test-01/question.md`)

As you execute the quality management plan for a project to develop a new autopilot feature for a vehicle, you have created the diagram below, which **compares the vehicle speed with uncommanded lane departures**. What can be said about this diagram?

![Question](../question-bank/full-test-01/images/image5.jpeg)

- A. Scatter diagram, which shows a weak correlation between the speed and lane departures
- B. **Affinity diagram**, which shows a strong correlation between the speed and lane departures
- C. Affinity diagram, which shows a weak correlation between the speed and lane departures
- D. **Scatter diagram**, which shows a **strong correlation** between the speed and lane departures

### Lời giải lượt 2 (12/12/2026, chọn B) · `full-test-01/wrong-answer-v2.md`

> **Lượt 2:** lượt 1 anh làm đúng câu này, lần này đổi sang đáp án khác.

> `trap_type`: (R3) Không nắm rõ kiến thức của Tag
> `key_phrase`: (Answer - B) Affinity diagram
> `why_best`: Scatter diagram, strong correlation

#### Câu hỏi thực chất là gì?
Nhận diện **tên** biểu đồ (hai trục số, các điểm dữ liệu) và **mức độ tương quan** (các điểm nằm sát đường thẳng).

#### Loại bẫy
Lỗi kiến thức (tên sơ đồ).

#### Câu trả lời của tôi: B. Affinity diagram, tương quan mạnh
- Phần "tương quan mạnh" đúng, nhưng tên sai. **Affinity diagram** là sơ đồ **gom ý tưởng thành nhóm** (như dán giấy note theo chủ đề), không có trục và không có điểm dữ liệu, nên không thể hiện tương quan.

#### Vì sao đáp án đúng: D. Scatter diagram, tương quan mạnh
- **Scatter diagram** vẽ quan hệ giữa hai biến: trục ngang là tốc độ, trục dọc là số lần lệch làn.
- Các điểm bám **sát đường xu hướng** đi lên, nên tương quan **mạnh** (dương): tốc độ càng cao, lệch làn càng nhiều. Điểm tản ra xa đường thì mới là tương quan yếu.
- Cách nhớ: *scatter* = các điểm "rải" trên hai trục; *affinity* = "họ hàng", gom theo nhóm.
