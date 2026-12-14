# **Sprint Retrospective & Kaizen (Cải tiến Sprint)**

## **Main Knowledge**

### 1. Retrospective là gì và khi nào diễn ra?

* Là **sự kiện cuối cùng của một Sprint** trong Scrum, diễn ra **sau Sprint Review** và **trước Sprint Planning kế tiếp**.
* **Thời gian tối đa 3 giờ** cho Sprint dài 1 tháng (Sprint ngắn hơn thì ngắn hơn).
* Tham gia: toàn bộ Scrum Team (Developers, Scrum Master, Product Owner).
* **Mục đích:** lên kế hoạch cụ thể để nâng cao **chất lượng sản phẩm** và **hiệu quả làm việc của đội**.
* **Không chỉ ở cuối Sprint:** team có thể họp retrospective bất kỳ lúc nào cần nhìn lại cách làm, ví dụ khi chuyển sang Agile giữa chừng (xem mục 12).

### 2. Phân biệt Sprint Review và Sprint Retrospective

|  | **Sprint Review** | **Sprint Retrospective** |
|---|---|---|
| Xem xét cái gì | **Sản phẩm** (Increment đã làm) | **Cách làm việc** (quy trình, giao tiếp, công cụ, quan hệ) |
| Có ai tham dự | Scrum Team + **stakeholders / khách hàng** | **Chỉ Scrum Team** |
| Đầu ra | **Product Backlog** được cập nhật | **Action Items** (hành động cải tiến) đưa vào Sprint Backlog |
| Câu hỏi | "Ta đã làm ra gì? Tiếp theo làm gì?" | "Ta làm việc thế nào? Cải tiến gì?" |

> **Cách nhớ:** *Review = nhìn sản phẩm. Retrospective = nhìn chính mình.*

### 3. Prime Directive: Chỉ thị tối cao của Norman Kerth

Trước mỗi buổi Retrospective, cả đội cần **thực sự tin** điều này:

> *"Bất kể chúng ta phát hiện ra điều gì, chúng ta hiểu và tin rằng mọi người đã làm hết sức tốt trong khả năng của họ, với những gì họ biết, những kỹ năng và nguồn lực họ có, và hoàn cảnh lúc đó."*

**Ý nghĩa:**

* Triệt tiêu bản năng **đổ lỗi cá nhân** ("Tại Nam nên trễ deadline").
* Chuyển sang tìm **lỗi của hệ thống/quy trình** ("Vì sao quy trình để Nam nhận quá nhiều việc cùng lúc mà không ai biết?").

### 4. An toàn tâm lý (Psychological Safety)

* Là cảm giác **"mình nói ra sự thật, thừa nhận sai lầm hay không biết điều gì cũng không bị trừng phạt hay chê cười"**.
* **Không có an toàn tâm lý → mọi người im lặng, che giấu lỗi → Retrospective chỉ là buổi họp cho có.**
* Scrum Master (hoặc người điều phối) chịu trách nhiệm tạo bầu không khí này: không ngắt lời, không chỉ trích, cảm ơn người dám nêu vấn đề khó.

### 5. Đầu ra bắt buộc: Action Items

Retrospective **không phải nơi than vãn**. Kết thúc buổi họp phải có **danh sách hành động cụ thể**:

| Hành động tồi | Hành động tốt (SMART) |
|---|---|
| "Giao tiếp tốt hơn" | "Từ Sprint sau, họp Daily lúc 9:00 và mọi blocker phải nêu ngay tại đó" |
| "Cẩn thận hơn khi code" | "Mỗi PR phải có ít nhất 1 người review trước khi merge. Lan phụ trách theo dõi" |

* Hành động tốt có: **việc cụ thể, người phụ trách, thời hạn/cách kiểm tra**.
* Đưa thẳng vào **Sprint Backlog** của sprint sau để được ưu tiên làm thật.

### 6. Kaizen: cải tiến nhỏ, liên tục

* **Kaizen** (改善) là triết lý Lean của Nhật: **"thay đổi để tốt hơn"** bằng những bước nhỏ, đều đặn, do chính người làm việc tại chỗ đề xuất (tại **Gemba**, nơi công việc thực sự diễn ra).
* **Chỉ chọn 1–3 hành động cải tiến cốt lõi mỗi sprint.** Vì:
  * Ôm 15 thay đổi → không thay đổi nào được làm đến nơi đến chốn.
  * Thay đổi nhỏ dễ thực hiện, dễ kiểm chứng, dễ duy trì.
* **Vòng lặp Kaizen (PDCA):**

```
Plan (Lên kế hoạch thay đổi)
   ↓
Do (Thử trong Sprint)
   ↓
Check (Retrospective sau: có hiệu quả không?)
   ↓
Act (Giữ lại nếu tốt / điều chỉnh nếu chưa)  →  quay lại Plan
```

→ **Mỗi Sprint tốt hơn Sprint trước một chút.** Sau 20 sprint, đội đã khác hẳn.

### 7. After Action Review (AAR)

* **AAR** là một dạng "mini Retrospective" ngắn, dùng ngay sau một sự kiện hoặc hoạt động cụ thể (một lần phát hành, một buổi demo, một sự cố), không nhất thiết phải chờ hết Sprint. Có nguồn gốc từ quân đội Mỹ.
* Bốn câu hỏi kinh điển:
  1. **Ta kỳ vọng điều gì sẽ xảy ra?**
  2. **Thực tế điều gì đã xảy ra?**
  3. **Vì sao có khác biệt?**
  4. **Ta học được gì / lần sau sẽ làm gì khác?**

### 8. Các định dạng Retrospective phổ biến

| Định dạng | Cách làm |
|---|---|
| **Start – Stop – Continue** | Nên *bắt đầu* làm gì? *Dừng* làm gì? *Tiếp tục* làm gì? |
| **Mad – Sad – Glad** | Điều gì làm bạn *bực*, *buồn*, *vui*? |
| **4Ls** | *Liked* (thích), *Learned* (học được), *Lacked* (thiếu), *Longed for* (mong muốn) |
| **Sailboat (Thuyền buồm)** | Gió = điều thúc đẩy, Neo = điều kéo lùi, Đá ngầm = rủi ro phía trước |

Nên **đổi định dạng** thỉnh thoảng để buổi họp không nhàm chán.

### 9. Năm giai đoạn của một buổi Retrospective (gợi ý)

1. **Mở đầu (Set the stage):** nhắc mục tiêu, nhắc Prime Directive.
2. **Thu thập dữ liệu (Gather data):** nhìn lại sự kiện, số liệu, cảm xúc của Sprint.
3. **Tạo hiểu biết (Generate insights):** vì sao điều đó xảy ra? Nguyên nhân gốc là gì?
4. **Quyết định hành động (Decide what to do):** chọn 1–3 Action Items.
5. **Kết thúc (Close):** cảm ơn, đánh giá buổi họp.

### 10. Postmortem: nhìn lại toàn bộ dự án

* **Postmortem** là buổi nhìn lại **toàn bộ dự án** (hoặc một giai đoạn lớn) **sau khi kết thúc**, để hiểu điều gì đã xảy ra, vì sao, và rút ra bài học cho các dự án sau.
* Tên gọi khác: **Project Retrospective**, **Lessons Learned Session**, **Post-Project Review**. Nhiều tổ chức tránh chữ "postmortem" (nghĩa gốc là "khám nghiệm tử thi") vì nghe nặng nề, nhưng bản chất giống nhau.
* Postmortem dùng cho **mọi dự án**, thành công hay thất bại. Nhưng nó **đặc biệt quan trọng** khi dự án **không đạt mục tiêu**, vì đó là lúc có nhiều bài học nhất và cũng là lúc dễ đổ lỗi nhất.

#### Sprint Retrospective, AAR và Postmortem khác nhau thế nào?

| | **Sprint Retrospective** | **After Action Review (AAR)** | **Postmortem** |
|---|---|---|---|
| **Phạm vi** | Một Sprint | Một sự kiện cụ thể (một lần phát hành, một sự cố) | **Toàn bộ dự án** hoặc giai đoạn |
| **Thời điểm** | Cuối mỗi Sprint | Ngay sau sự kiện | **Khi dự án/giai đoạn kết thúc** |
| **Người tham gia** | Chỉ Scrum Team | Những người liên quan đến sự kiện | Team **và stakeholder chính** (Sponsor, khách hàng, quản lý chức năng...) |
| **Câu hỏi chính** | "Sprint sau làm việc tốt hơn thế nào?" | "Lần sau gặp sự kiện này làm gì khác?" | "Vì sao dự án đạt/không đạt mục tiêu? **Dự án sau** nên làm gì khác?" |
| **Ai hưởng lợi** | Chính team đó, ngay Sprint sau | Team đó, lần sau | **Các dự án tương lai** của tổ chức |
| **Đầu ra** | 1–3 Action Items vào Sprint Backlog | Bài học ngắn | **Lessons Learned** được ghi chép và lưu trữ cho cả tổ chức |

#### Nguyên tắc vàng: Postmortem "không đổ lỗi" (Blameless Postmortem)

* **Prime Directive càng quan trọng hơn khi dự án thất bại.** Thất bại khiến ai cũng có bản năng tìm người chịu trách nhiệm. Nhưng nếu buổi nhìn lại biến thành cuộc tìm "thủ phạm", mọi người sẽ **im lặng và tự bảo vệ**, và sự thật về nguyên nhân thất bại sẽ bị che giấu.
* **Phân tích nguyên nhân gốc (Root Cause Analysis) là để tìm lỗi của hệ thống, không phải để tìm người.** Các công cụ như **5 Whys** (hỏi "vì sao" 5 lần) hay **biểu đồ xương cá** (*Fishbone / Ishikawa*) giúp đi từ triệu chứng đến nguyên nhân gốc trong quy trình, cách ước tính, cách ra quyết định...
	* ❌ *"Dự án trễ vì Nam ước tính sai."*
	* ✅ *"Dự án trễ vì quy trình ước tính chỉ do một người làm, không có ai kiểm tra lại, và không dùng dữ liệu từ dự án cũ."*
* **Người điều phối trung lập:** Với dự án thất bại nặng hoặc nhạy cảm, nên nhờ một người **không trực tiếp tham gia dự án** (ví dụ: người từ PMO) điều phối, để mọi người dễ nói thật hơn.

#### Postmortem phân tích những gì?

1. **So sánh mục tiêu với kết quả thực tế:** phạm vi, tiến độ, chi phí, chất lượng, và **lợi ích** (*benefits*) dự án hứa mang lại. So với **baseline** và **Business Case** ban đầu.
2. **Điều gì làm tốt** (để lặp lại) và **điều gì chưa tốt** (để tránh). Không chỉ nhìn vào cái sai: dự án thất bại vẫn có những điều đáng giữ lại.
3. **Nguyên nhân gốc** của từng vấn đề lớn, theo từng mảng: yêu cầu và phạm vi, ước tính, quản lý rủi ro, stakeholder và giao tiếp, nhà cung cấp, nguồn lực.
4. **Khuyến nghị cụ thể** cho các dự án sau.

#### Quy trình thực hiện Postmortem

```
[1. Chuẩn bị dữ liệu] ➔ [2. Thu thập góc nhìn] ➔ [3. Dựng lại dòng thời gian] ➔ [4. Phân tích nguyên nhân gốc] ➔ [5. Ghi lại bài học] ➔ [6. Chia sẻ & biến thành hành động]
```

1. **Chuẩn bị dữ liệu:** Baseline so với thực tế, **Change Log**, **Issue Log**, **Risk Register**, các báo cáo hiệu suất. Dữ liệu giúp buổi nhìn lại dựa trên **sự thật**, không chỉ dựa trên trí nhớ và cảm xúc.
2. **Thu thập góc nhìn:** Khảo sát trước buổi họp (có thể ẩn danh) để mọi người, kể cả người ít nói, đều đóng góp được. Khảo sát là **đầu vào**, chưa phải kết luận.
3. **Dựng lại dòng thời gian:** Các mốc quan trọng, các quyết định lớn, các sự cố, theo thứ tự thời gian. Giúp cả nhóm thấy chuỗi sự kiện dẫn đến kết quả.
4. **Phân tích nguyên nhân gốc:** Dùng 5 Whys hoặc Fishbone, tập trung vào hệ thống và quy trình.
5. **Ghi lại bài học:** Mỗi bài học gồm: *chuyện gì đã xảy ra*, *ảnh hưởng ra sao*, *nguyên nhân gốc*, *khuyến nghị cho lần sau*.
6. **Chia sẻ & biến thành hành động:** Lưu vào **kho bài học của tổ chức** (*lessons learned repository*, một phần của OPA), và cập nhật các mẫu, checklist, quy trình chuẩn để dự án sau **thật sự dùng** đến.

#### Lessons Learned không đợi đến cuối dự án

* Trong PMBOK, **Lessons Learned Register** được tạo **từ sớm** và cập nhật **liên tục trong suốt dự án** (qua quy trình *Manage Project Knowledge*). Các buổi Retrospective và AAR trong quá trình làm cũng góp bài học vào đây.
* Khi **đóng dự án hoặc giai đoạn** (*Close Project or Phase*), PM tổng hợp lần cuối và **lưu trữ** vào kho bài học của tổ chức (xem mục 11).
* Postmortem là buổi **tổng kết lớn nhất**, nhưng không phải lần duy nhất ghi nhận bài học. Đợi đến cuối mới nhìn lại thì nhiều chi tiết đã bị quên.

### 11. Khi đóng dự án: cập nhật Lessons Learned và Quality Repository

> **Cải tiến chỉ nằm trong dự án sẽ biến mất khi team giải tán.** Vì vậy, khi đóng dự án, PM chuyển bài học và tài liệu hữu ích thành **tài sản quy trình của tổ chức** (*OPA*), để **mọi dự án sau** đều tìm thấy và dùng được.

* **Đây là một phần của việc đóng dự án**, nằm trong quy trình *Close Project or Phase*, không phải việc làm thêm sau khi dự án đã đóng xong. PM nên làm **trước khi thả team**, vì lúc đó vẫn còn người hiểu rõ tài liệu để hoàn thiện nó.

#### Cái gì lưu ở đâu?

| | **Lessons Learned Register** | **Lessons Learned Repository** | **Quality Repository** |
|---|---|---|---|
| **Là gì** | Sổ bài học **của riêng dự án** | Kho bài học **của tổ chức** | Kho tài liệu chất lượng **của tổ chức** |
| **Thuộc loại** | Tài liệu dự án | OPA | OPA |
| **Lưu gì** | Bài học ghi nhận trong suốt dự án | Bài học đã tổng hợp từ nhiều dự án | **Checklist**, biểu mẫu, tiêu chuẩn, số liệu chất lượng dùng chung |
| **Cập nhật khi nào** | **Liên tục** trong dự án | Khi **đóng dự án hoặc giai đoạn** | Khi có tài liệu **đã chứng minh hiệu quả** |
| **Ai dùng** | Team hiện tại | Mọi dự án sau | Mọi dự án sau |

* **Cách nhớ:** Register là **sổ tay cá nhân**. Repository là **thư viện của trường**.
* **Bài học** cho biết *"lần sau nên làm gì"*. **Checklist, biểu mẫu** giúp người khác *làm được ngay*. Khi đóng dự án nên cập nhật **cả hai**.

#### Bốn bước đưa cải tiến vào kho của tổ chức

1. **Chọn thứ đáng giữ:** ưu tiên thứ có **bằng chứng hiệu quả**, ví dụ checklist giúp giảm lỗi hồ sơ.
2. **Hoàn thiện cho người khác dùng được:** bỏ chi tiết chỉ đúng với dự án này, ghi rõ *khi nào dùng* và *cách dùng*, kèm kết quả đã đạt được.
3. **Đưa vào đúng kho, đúng quy trình:** gửi cho bên quản lý kho, thường là **PMO** hoặc **bộ phận chất lượng**. PM **đề xuất và chuẩn bị**, không tự ý đổi chuẩn của tổ chức (xem [PMO](./pmp_pmo.md)).
4. **Báo cho người cần biết:** thông báo cho PMO và các PM liên quan để tài liệu được dùng thật, tránh tình trạng *"documented but not learned"* (có ghi lại nhưng không ai học theo).

#### Vì sao các cách khác chưa đủ?

| Cách làm | Vì sao chưa đủ |
|---|---|
| Lưu trong **kho của dự án** | Chỉ team hiện tại biết. Dự án đóng lại thì không ai tìm đến |
| **Chia sẻ miệng** với vài đồng nghiệp | Không bền vững. Chỉ vài người biết, và không ai quản lý phiên bản |
| Chỉ **xin Sponsor duyệt** | Sponsor tài trợ cho dự án, thường không quản lý chuẩn của tổ chức. Duyệt xong mà không có trong kho chung thì PM khác vẫn không tìm thấy |

### 12. Chuyển sang Agile giữa chừng: cuộc họp đầu tiên là Retrospective

> Đề hay hỏi: *Team đã làm việc một thời gian mà không có quy trình rõ ràng (hoặc đang gặp trục trặc). PM muốn đưa dự án sang Agile. Nên tổ chức cuộc họp nào trước để xem lại việc tồn đọng và bàn kế hoạch thay đổi quy trình?*

* **Câu hỏi thực chất là gì?** Team cần **nhìn lại cách làm việc** từ trước tới giờ (cái gì ổn, cái gì không, việc gì đang dở) rồi **cùng thống nhất cách làm mới**. Đó chính là mục đích của Retrospective: soi lại **quy trình** để cải tiến (mục 2: *Retrospective = nhìn chính mình*).
* **Đáp án:** tổ chức một buổi **Retrospective**. Đề có thể gọi là *iteration retrospective*, *project retrospective* hoặc *lessons learned meeting*.
* **Không cần đợi hết Sprint.** Scrum Guide đặt Sprint Retrospective ở cuối mỗi Sprint, nhưng Agile Practice Guide coi retrospective là thực hành quan trọng nhất và cho phép tổ chức **bất kỳ lúc nào** cần nhìn lại: sau một bản phát hành, khi team bị kẹt, khi đã lâu chưa nhìn lại, hoặc sau một mốc quan trọng. Một giai đoạn làm việc không có quy trình cũng là lúc cần nhìn lại như vậy.
* **Team cùng quyết, PM không áp đặt.** Buổi họp giúp team tự tổ chức (*self-organizing*), tự chọn cách làm hợp với mình, đúng tinh thần [Project Tailoring](./pmp_project-tailoring.md). PM đóng vai người điều phối (*facilitator*, xem [Coaching & Facilitation](./pmp_coaching.md)) và nhắc Prime Directive (mục 3), để buổi nhìn lại giai đoạn "lộn xộn" vừa qua không biến thành buổi đổ lỗi.

#### Buổi Retrospective đầu tiên bàn gì?

Ví dụ: câu lạc bộ làm website cho trường đã 2 tháng, không ai giao việc rõ ràng, nhiều trang đang làm dở.

| Câu hỏi | Ví dụ câu trả lời | Đầu ra |
|---|---|---|
| Việc gì đang chạy tốt? | Thiết kế giao diện nhanh, cả nhóm hiểu yêu cầu của trường | Giữ lại |
| Việc gì đang dở hoặc bị kẹt, và vì sao? | 6 trang làm dở vì không biết ai duyệt nội dung; 2 bạn cùng sửa một trang mà không biết | **Danh sách việc tồn đọng**, đầu vào cho Product Backlog |
| Từ tuần sau thử đổi gì? | Dùng bảng Kanban, họp 15 phút mỗi sáng, chia Sprint 2 tuần, thống nhất thế nào là "xong" (*Definition of Done*) | **1–3 thay đổi đầu tiên** (mục 6: Kaizen) và *working agreement* (quy ước làm việc chung) |

#### Thứ tự các cuộc họp sau đó

```
[1. Retrospective] ➔ [2. Backlog Refinement] ➔ [3. Sprint Planning] ➔ [4. Nhịp Sprint: Daily, Review, Retrospective]
```

1. **Retrospective:** nhìn lại giai đoạn chưa có quy trình, liệt kê việc tồn đọng, thống nhất quy trình mới và working agreement.
2. **Backlog Refinement** (cùng Product Owner): đưa việc tồn đọng vào Product Backlog, sắp thứ tự ưu tiên, ước lượng (xem [Product Backlog & Scrum Artifacts](./pmp_scrum-artifact.md)).
3. **Sprint Planning:** chọn việc cho Sprint đầu tiên.
4. Sau đó chạy theo nhịp: Daily Standup, Sprint Review, rồi Retrospective cuối mỗi Sprint để kiểm tra các thay đổi có hiệu quả không (vòng PDCA ở mục 6).

#### Vì sao các cuộc họp khác sai thời điểm

| Cuộc họp | Dùng để làm gì | Vì sao chưa phải cuộc họp đầu tiên |
|---|---|---|
| Sprint Planning | Chọn việc cho Sprint | Chưa có backlog, chưa thống nhất quy trình thì chưa lập kế hoạch Sprint được |
| Backlog Refinement | Làm rõ **sản phẩm** (làm cái gì) | Không bàn **cách làm việc** (làm thế nào) |
| Daily Standup | Đồng bộ việc trong ngày, 15 phút | Quá ngắn và sai mục đích để bàn đổi quy trình |
| Sprint Review | Demo Increment, lấy phản hồi về sản phẩm | Chưa có Increment nào để demo |
| Change Control Meeting | Duyệt hoặc từ chối change request so với baseline (predictive) | Không phải nơi team tự cải tiến cách làm |

#### Phân biệt theo trọng tâm của đề

* Đề nói về **quy trình, cách làm việc, cải tiến, rút kinh nghiệm, nhìn lại** ➔ **Retrospective**.
* Đề chỉ nói về **sắp xếp, làm rõ, ước lượng việc** trong backlog ➔ **Backlog Refinement**.
* Đề nhấn mạnh **team chưa biết Agile** ➔ đáp án thường là **đào tạo hoặc coaching** trước, chưa phải họp (xem [Coaching & Facilitation](./pmp_coaching.md)).
* **Bẫy từ khóa trong lựa chọn (R5):** chữ "kế hoạch" dễ kéo sang **Sprint Planning**, chữ "tồn đọng" (*backlog*) dễ kéo sang **Backlog Refinement**. Đọc lại câu hỏi: mục tiêu chính là **đổi quy trình**, nên chọn Retrospective.

#### Retrospective có mời stakeholder được không?

* Theo Scrum Guide, **Sprint Retrospective chỉ có Scrum Team** (mục 2).
* Nhưng trong đề PMP, *retrospective* thường được hiểu rộng là **buổi nhìn lại để cải tiến**. Khi dự án gặp trục trặc giữa chừng và PM muốn giải tỏa lo ngại của stakeholder, đề vẫn có thể chọn *iteration retrospective* có mời stakeholder chủ chốt (full-test-01 Q5, xem phần "Bài học từ đề thi" bên dưới).
* Mời stakeholder để **lắng nghe và minh bạch** khác với việc sếp ngồi dự để **chấm điểm** team (xem bảng "Lỗi thường gặp").
* **Cách xử lý:** đừng loại retrospective chỉ vì đề nhắc tới stakeholder. Hỏi xem trong các lựa chọn, buổi nào có mục đích **nhìn lại và cải tiến** ở **đúng thời điểm** của đề.

## **Additional**

### **Điều kiện phụ thuộc**

> Scrum Events & Iteration Cadence (Retrospective là một trong 5 sự kiện của Scrum), Sprint Review, Lean Thinking (Kaizen)

Xem thêm: [Iterative & Incremental Delivery](./pmp_iterative-incremental.md), [Agile Metrics](./pmp_agile-metrics.md) (số liệu giúp Retrospective có căn cứ), [Project Tailoring](./pmp_project-tailoring.md) (Retrospective là chỗ điều chỉnh quy trình liên tục).

### **Ví dụ thực tế: dự án nhóm sinh viên**

**Sprint 3** của nhóm làm app đặt món bị trễ 2 ngày.

* **Thu thập:** 3 tính năng không kịp demo. Lan bị kẹt vì chờ Nam review code 3 ngày.
* **Tìm nguyên nhân hệ thống (không đổ lỗi):** Nam là người duy nhất biết module thanh toán → tất cả review đều dồn vào Nam.
* **Action Items (chỉ 2 việc):**
  1. Nam dành thứ Hai hướng dẫn Phúc và Mai cách review module thanh toán. *(hạn: thứ Tư tuần sau)*
  2. Mọi PR được nhận review trong vòng 1 ngày làm việc, nếu quá hạn thì nhắc trên nhóm. *(Mai theo dõi)*
* **Sprint 4:** kiểm tra lại hai việc này ở Retrospective tiếp theo.

### **Ví dụ Postmortem: "Đại nhạc hội Chào tân sinh viên" không đạt mục tiêu**

* **Mục tiêu ban đầu:** 1.000 tân sinh viên tham dự, ngân sách 20 triệu, khảo sát hài lòng đạt 80%.
* **Kết quả thực tế:** 450 sinh viên tham dự, chi 24 triệu, hài lòng 55%.
* **Cách sai:** Thầy Bí thư họp BTC và hỏi: *"Ban nào làm hỏng?"*. Ban Truyền thông đổ cho Ban Hậu cần, Ban Hậu cần đổ cho thời tiết. Không ai học được gì, năm sau lặp lại.
* **Cách đúng (Postmortem không đổ lỗi):**
  1. **Mở đầu:** Nhờ một anh chị khóa trên (không tham gia BTC năm nay) điều phối. Nhắc Prime Directive.
  2. **Dữ liệu:** Kế hoạch so với thực tế, Change Log (5 lần đổi lịch tập), Issue Log (mất điện 20 phút), kết quả khảo sát.
  3. **Dòng thời gian:** Truyền thông bắt đầu muộn 1 tuần ➔ trùng lịch thi giữa kỳ của khối Kinh tế ➔ chương trình bị lùi 30 phút vì mất điện ➔ nhiều bạn về sớm.
  4. **Nguyên nhân gốc (5 Whys):** *Vì sao ít người đến?* Vì nhiều bạn không biết. *Vì sao không biết?* Vì truyền thông bắt đầu muộn. *Vì sao muộn?* Vì phải đợi chốt ca sĩ mới có nội dung đăng. *Vì sao đợi lâu?* Vì không ai được giao quyền chốt ca sĩ, mọi quyết định đều chờ họp toàn BTC. ➔ **Lỗi ở quy trình ra quyết định**, không phải ở Ban Truyền thông.
  5. **Điều làm tốt (giữ lại):** Âm thanh ánh sáng được khen, đội an ninh phân luồng tốt.
  6. **Bài học ghi lại:**
     * *"Giao cho Trưởng ban Nội dung quyền chốt ca sĩ trong ngân sách cho phép, hạn chót 6 tuần trước sự kiện."*
     * *"Kiểm tra lịch thi của các khoa trước khi chốt ngày diễn."*
     * *"Thuê máy phát điện dự phòng cho mọi sự kiện ngoài trời."*
  7. **Lưu trữ:** Đưa vào thư mục "Bài học kinh nghiệm" của Đoàn trường và thêm 3 mục trên vào checklist tổ chức sự kiện cho năm sau.

### **Ví dụ: đưa checklist quyết toán của Nhạc hội vào kho chung**

* **Tình huống:** Ban Tài chính tự làm một **checklist hồ sơ quyết toán**. Năm ngoái hồ sơ bị trả lại 6 lần, năm nay chỉ 1 lần. Nhạc hội sắp đóng dự án, và checklist này mới chỉ nằm trong thư mục của Ban Tài chính.
* **Cách chưa đủ:** Lưu trong Drive của BTC, hoặc gửi riêng cho Trưởng ban Hội thao. Năm sau đổi BTC thì không ai biết checklist này tồn tại.
* **Cách đúng:**
  1. **Hoàn thiện:** bỏ các khoản riêng của Nhạc hội, thêm hướng dẫn dùng cho mọi sự kiện, ghi kết quả *"giảm từ 6 lần xuống 1 lần"*.
  2. **Đưa vào kho:** gửi Văn phòng Đoàn (đóng vai PMO) để đưa vào **kho biểu mẫu chung**.
  3. **Ghi bài học:** thêm vào kho bài học của Đoàn trường: *"Dùng checklist quyết toán ngay từ đầu sự kiện, không đợi đến lúc nộp hồ sơ."*
  4. **Thông báo:** báo cho các Trưởng ban của Hội thao và Ngày hội việc làm.

### **Lỗi thường gặp**

| Sai | Hệ quả | Cách khắc phục |
|---|---|---|
| Biến buổi họp thành "đấu tố" cá nhân | Mất an toàn tâm lý, mọi người im lặng | Nhắc Prime Directive, tập trung vào quy trình |
| Chỉ than vãn, không có Action Item | Sprint sau lại lặp lại vấn đề cũ | Kết thúc phải có việc cụ thể, có người phụ trách |
| Chọn quá nhiều hành động | Không việc nào làm xong | Tối đa 1–3 hành động |
| Bỏ qua Retrospective vì "bận" | Đội không bao giờ cải thiện | Giữ nó như sự kiện bắt buộc |
| Quản lý/sếp ngồi dự để chấm điểm | Mọi người e dè | Chỉ Scrum Team tham gia |
| Postmortem để tìm người chịu trách nhiệm | Mọi người che giấu, không tìm ra nguyên nhân thật | Phân tích nguyên nhân gốc để tìm lỗi hệ thống, nhờ người điều phối trung lập |
| Ghi bài học vào tài liệu rồi để đó | "Documented but not learned": dự án sau vẫn lặp lại lỗi cũ | Biến bài học thành checklist, mẫu, quy trình chuẩn mà dự án sau bắt buộc dùng |
| Đợi đến cuối dự án mới ghi bài học | Nhiều chi tiết bị quên | Cập nhật Lessons Learned Register liên tục trong suốt dự án |
| Để tài liệu tốt nằm trong kho của dự án | Dự án đóng lại, dự án sau phải làm lại từ đầu | Hoàn thiện rồi đưa vào **kho của tổ chức** (OPA) khi đóng dự án |
| Chuyển sang Agile mà bắt đầu ngay bằng Sprint Planning | Team chưa thống nhất cách làm, việc tồn đọng chưa vào backlog, Sprint đầu lại rối như cũ | Họp Retrospective trước, rồi Backlog Refinement, rồi mới Sprint Planning (mục 12) |

### **Câu hỏi để bạn tự ôn**

1. Sprint Review và Sprint Retrospective khác nhau thế nào? Ai tham dự mỗi buổi?
2. Prime Directive để làm gì? Nếu thiếu nó, buổi họp có thể trở thành gì?
3. Vì sao nên chọn tối đa 1–3 Action Items thay vì liệt kê hết mọi vấn đề?
4. "Họp nhóm tốt hơn" có phải Action Item tốt không? Hãy viết lại cho cụ thể hơn.
5. Kaizen khác với việc đại tu quy trình một lần (re-engineering) ở điểm nào?
6. Postmortem khác Sprint Retrospective ở những điểm nào (phạm vi, người tham gia, ai hưởng lợi)?
7. Viết lại câu *"Dự án thất bại vì Lan quản lý nhà cung cấp kém"* theo tinh thần postmortem không đổ lỗi.
8. Vì sao không nên đợi đến cuối dự án mới ghi nhận Lessons Learned?
9. Lessons Learned Register khác Lessons Learned Repository thế nào? Một checklist giúp giảm lỗi nên được đưa vào đâu khi đóng dự án?
10. Team đã làm 2 tháng mà không có quy trình, PM muốn chuyển sang Agile. Nên họp gì đầu tiên? Vì sao không phải Sprint Planning hay Backlog Refinement?

### Bẫy thường gặp trong đề thi

> Đề hay hỏi: *"The project failed / did not meet its objectives. What should the project manager do next?"*

| Đáp án sai | Vì sao sai |
|---|---|
| Phân tích nguyên nhân gốc **để quy trách nhiệm** | Kỹ thuật đúng nhưng mục đích sai. Đổ lỗi làm mọi người im lặng, không tìm được nguyên nhân thật |
| Chỉ **khảo sát ý kiến** stakeholder về thất bại rồi chia sẻ với team | Ý kiến chỉ là **đầu vào**, chưa phải phân tích. Thiếu bước tìm nguyên nhân gốc và ghi lại bài học cho tổ chức |
| Quyết định **dự án sau nhỏ hơn, đơn giản hơn** | Đưa ra kết luận khi **chưa phân tích** vì sao thất bại. Nguyên nhân có thể không nằm ở quy mô |
| Bỏ qua việc nhìn lại vì dự án đã thất bại hoặc team đã giải tán | Mất đi bài học giá trị nhất. Thất bại là lúc cần nhìn lại nhất |

* **Đáp án đúng thường có dạng:** *"Conduct a postmortem / lessons learned session and document the findings to improve future projects."*

#### Bài học từ đề thi

> *Stakeholder chính kết luận một dự án phức tạp không đạt mục tiêu. PM phải tìm ra lý do thất bại. PM nên làm gì tiếp theo?*

* **Đáp án đúng:** *Thực hiện postmortem và ghi lại kết quả để giúp cải thiện các dự án sau.* Đáp án này có đủ 3 yếu tố: **nhìn lại toàn bộ dự án**, **ghi lại** bài học, và **hướng về tương lai**.
* **Vì sao không chọn "root cause analysis để quy trách nhiệm":** Phân tích nguyên nhân gốc là đúng, nhưng mục đích *"assign responsibility"* vi phạm Prime Directive. Khi mọi người biết mục đích là tìm người chịu lỗi, họ sẽ che giấu, và PM không tìm ra lý do thật.

---

> *Khi kết thúc một dự án tuân thủ, team đã làm ra checklist mới cho hồ sơ pháp lý, giúp giảm lỗi đáng kể. Checklist này chưa có trong bộ tài liệu chuẩn của tổ chức. PM phải đảm bảo cải tiến này mang lại lợi ích cho các dự án sau. PM nên làm gì?* (Question 61, LMS Domain Business)

* **Đáp án đúng:** *Cập nhật checklist tuân thủ để đưa vào kho chất lượng (quality repository) của tổ chức.* Kho chung là nơi các dự án sau tìm đến, và *"update"* giúp checklist dùng được cho cả dự án khác.

| Đáp án sai | Vì sao sai |
|---|---|
| Xin **Sponsor duyệt** để dùng trong các dự án tương tự | Sponsor thường không quản lý chuẩn của tổ chức. Duyệt xong mà không có trong kho chung thì PM khác vẫn không tìm thấy |
| Giữ trong **kho của dự án** để team tiện tra cứu | Chỉ team hiện tại dùng được, trong khi đề yêu cầu **các dự án sau** được lợi |
| **Chia sẻ không chính thức** với đồng nghiệp sắp làm dự án tương tự | Chỉ vài người biết, không lưu lại lâu dài |

* **Từ khóa nhận diện:** *"at the close"*, *"not yet part of the organization's standard resources"*, *"benefits future projects"* ➔ đưa vào **kho của tổ chức** (*organizational repository, OPA*).

---

> *Dự án phần mềm dùng Agile có velocity đang giảm, team gặp một số trục trặc. PM muốn ghi nhận và phân tích lessons learned từ đầu dự án tới giờ để cải tiến quy trình về sau. Cách tốt nhất là gì?* (Question 25, full-test-01)

* **Đáp án đúng:** *Conduct an iteration retrospective.* Retrospective chính là cách Agile ghi nhận bài học và cải tiến quy trình ngay trong lúc làm.
* **Kết quả:** chọn đúng ở cả lượt 1 (24/11/2026) và lượt 2 (12/12/2026).

| Đáp án sai | Vì sao sai |
|---|---|
| Sprint Planning | Lên kế hoạch việc cho Sprint tới, không phân tích bài học |
| "Dự án Agile không dùng lessons learned" | Sai: Agile ghi nhận bài học qua retrospective, và làm thường xuyên hơn predictive |
| Sprint Review | Xem **sản phẩm** cùng stakeholder, không xem **quy trình** |

* **Từ khóa nhận diện:** *"capture and analyze lessons learned so far"*, *"improve the process going forward"* ➔ **Retrospective**.

---

> *Dự án đi được nửa chặng và gặp nhiều trục trặc ngoài dự kiến. Phản hồi gần đây cho thấy sự ủng hộ của các stakeholder chủ chốt đang giảm. PM muốn mời họ họp để giải quyết lo ngại và lấy lại sự ủng hộ cho dự án. Cuộc họp nào có lợi nhất cho các stakeholder chủ chốt?* (Question 5, full-test-01)

* **Đáp án đúng:** *Iteration retrospective.* Đây là buổi nhìn lại điều đã làm tốt, điều trục trặc và việc cần cải tiến tiếp theo. Mời stakeholder chủ chốt dự là cách minh bạch để lấy lại niềm tin.
* **Kết quả:** chọn *Change control meeting* ở cả lượt 1 (24/11/2026) và lượt 2 (12/12/2026), cùng một đáp án sai. Nguyên nhân đã ghi: R4, bị lừa bởi cụm *"stakeholders together for a meeting to address any concerns"*.

| Đáp án sai | Vì sao sai |
|---|---|
| Change control meeting | Chỉ để duyệt hoặc từ chối change request. Giải tỏa lo ngại và xây lại niềm tin không nằm trong chức năng đó |
| Celebration meeting | Không hợp khi dự án đang gặp trục trặc |
| Customer wrap-up meeting | Họp tổng kết cuối dự án, mà dự án mới đi được nửa chặng |

* **Từ khóa nhận diện:** *"halfway"*, *"setbacks"*, *"address any concerns"*, *"rebuild support"* ➔ cần buổi **nhìn lại và cải tiến** giữa dự án ➔ **Retrospective**, không phải Change control. Câu này cùng kiểu với tình huống ở mục 12: đề nói về "nhìn lại và giải quyết vấn đề" thì nghĩ tới Retrospective trước.

### Question Bank

| Câu | Lượt | Ngày | Chọn → Đúng | Task | Nguyên nhân |
| --- | --- | --- | --- | --- | --- |
| domain-business-Q60 | 1 | 20/11/2026 | A → C | BE6 | R3 |
| domain-business-Q60 | 2 | 01/12/2026 | A → C | BE6 | R3 |
| domain-business-Q61 | 1 | 20/11/2026 | A → D | BE6 | R3 |
| domain-people-Q34 | 1 | 19/11/2026 | C → A | PE7 | R5 |
| domain-people-Q45 | 1 | 19/11/2026 | C → A | PE7 | R2 |
| domain-people-Q80 | 1 | 19/11/2026 | D → B | PE7 | R3 |
| domain-process-Q30 | 1 | 20/11/2026 | B → A | PR10 | R5 |
| domain-process-Q30 | 2 | 29/11/2026 | B → A | PR10 | chưa ghi |
| full-test-01-Q103 | 1 | 24/11/2026 | B → A | PE7 | chưa ghi |
| full-test-01-Q106 | 1 | 24/11/2026 | C → D | BE6 | chưa ghi |
| full-test-01-Q116 | 1 | 24/11/2026 | C → A | BE6 | chưa ghi |
| full-test-01-Q175 | 1 | 24/11/2026 | C → D | BE4 | chưa ghi |
| full-test-01-Q176 | 1 | 24/11/2026 | B → C | BE6 | chưa ghi |

