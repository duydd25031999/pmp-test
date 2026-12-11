# **Kanban Method & Workflow Visualization (Phương pháp Kanban & Trực quan hóa luồng công việc)**

## **Main Knowledge**

### 1. "Kanban" nghĩa là gì?

* **Kanban** (看板) tiếng Nhật nghĩa là **"tấm bảng"** hoặc **"tín hiệu thị giác" (visual sign)**.
* Do **Toyota** phát minh trong sản xuất: khi công đoạn phía sau (downstream) còn chỗ trống, nó gửi **một tấm thẻ tín hiệu** cho công đoạn phía trước (upstream) → công đoạn trước **bắt đầu làm thêm**. Không có thẻ → không làm.
* Sau này được áp dụng cho phần mềm và quản trị dự án.

### 2. Nguyên tắc "Làm cho công việc vô hình trở nên hữu hình"

Công việc trí óc (code, thiết kế, viết báo cáo) **vô hình**: nhìn vào máy tính không thấy được tiến độ. Bảng Kanban **biến nó thành hữu hình**:

```
┌───────────┬─────────────┬───────────┬──────────┐
│  To Do    │ In Progress │  In Test  │   Done   │
│  (Cần làm)│ (Đang làm)  │ (Kiểm tra)│  (Xong)  │
├───────────┼─────────────┼───────────┼──────────┤
│ [Thẻ 7]   │ [Thẻ 4]     │ [Thẻ 3]   │ [Thẻ 1]  │
│ [Thẻ 8]   │ [Thẻ 5]     │           │ [Thẻ 2]  │
│ [Thẻ 9]   │             │           │ [Thẻ 6]  │
└───────────┴─────────────┴───────────┴──────────┘
```

* Bảng là một **Information Radiator** (bảng thông tin "tỏa" thông tin ra mọi người): treo ở nơi dễ thấy hoặc là bảng online, **cả đội và các stakeholder** cùng xem mà không cần hỏi "làm đến đâu rồi?".
* Lợi ích: phát hiện nhanh **việc kẹt**, **việc quá tải**, **ai đang rảnh**.

#### Đánh dấu việc bị chặn (Blocked Items)

* Khi một thẻ **không thể đi tiếp** vì lý do nằm ngoài tầm tay người làm (đợi khách hàng trả lời, thiếu môi trường test, chờ team khác...), team gắn lên thẻ một **dấu hiệu "Blocked"** (sticker đỏ, nhãn "Blocked" trên Jira/Trello), kèm **lý do** và **ngày bắt đầu bị chặn**.
* Nhờ vậy, ai nhìn vào bảng cũng thấy ngay **việc nào đang kẹt** và **kẹt bao lâu rồi**, không cần hỏi từng người.
* **Blocked ≠ Bottleneck (điểm nghẽn):**

| | **Blocked item (Việc bị chặn)** | **Bottleneck (Điểm nghẽn)** |
|---|---|---|
| Là gì | **Một thẻ cụ thể** không đi tiếp được | **Một cột/công đoạn** không xử lý kịp |
| Nguyên nhân | Thường do **phụ thuộc bên ngoài** (người khác, hệ thống khác) | Do **năng lực** của công đoạn đó không đủ |
| Dấu hiệu trên bảng | Thẻ có nhãn "Blocked" nằm im nhiều ngày | Thẻ dồn ứ ở một cột, chạm WIP limit |
| Ví dụ | Thẻ 5 đợi khách hàng gửi dữ liệu mẫu | Cột "In Test" luôn đầy vì chỉ có 1 tester |

### 3. Pull System (Hệ thống kéo) vs. Push System (Hệ thống đẩy)

|  | **Push (Đẩy)** | **Pull (Kéo)** |
|---|---|---|
| Cách làm | Giao việc từ trên xuống, **bất chấp** người nhận đang bận thế nào | Người làm **tự kéo** việc mới khi đã xong việc cũ và còn chỗ |
| Hệ quả | Tồn đọng, quá tải, lỗi tăng, người kiệt sức | Công việc chảy đều, không ai bị dồn việc |
| Hình ảnh | Thả liên tục hàng vào cái phễu đã đầy | Tự lấy phần ăn khi còn đói |

Ví dụ: Bạn đang làm 3 việc dở dang. Với Push, sếp giao thêm việc thứ 4. Với Pull, bạn chỉ **kéo** thẻ mới sang cột "In Progress" **sau khi** xong một việc.

### 4. Explicit Policies (Chính sách luồng công việc tường minh)

* Mỗi cột trên bảng có **"luật chơi" được viết rõ ràng**, ai cũng thấy và hiểu giống nhau.
* Ví dụ:

| Cột | Điều kiện để thẻ **vào** cột | Điều kiện để thẻ **ra** khỏi cột |
|---|---|---|
| In Progress | Có người nhận, đã hiểu yêu cầu | Code xong, tự test xong |
| In Test | Code đã qua review | Pass 100% test case |
| Done | Đạt Definition of Done | (Kết thúc) |

* Lợi ích: **đội tự quản lý**, không cần PM đứng canh từng thẻ; giảm tranh cãi "thế nào mới là xong".

### 5. WIP Limit (Giới hạn việc đang làm): chốt chặn quan trọng

* Mỗi cột có **số thẻ tối đa**. Ví dụ "In Progress ≤ 3".
* Khi cột đã đầy → **không được kéo thêm**, buộc đội phải **dọn việc cũ trước**.
* Khẩu hiệu: **"Stop Starting, Start Finishing"** (đừng bắt đầu thêm, hãy hoàn thành đi).
* Lý do: làm nhiều việc cùng lúc gây **context-switching** (mất công "chuyển đầu óc" giữa các việc), việc nào cũng dang dở, lâu mới xong cái nào.
* Kanban còn là **công cụ chẩn đoán**: nếu cột "In Test" đã đầy (chạm WIP limit), thẻ ở "In Progress" làm xong cũng không chuyển sang được. Lập trình viên phải **dừng code để giúp tester**, và cả team thấy ngay điểm nghẽn của hệ thống.

> ⚠️ **WIP limit là một QUY TẮC (policy), không phải một CHỈ SỐ (metric).**
> - WIP limit **điều khiển** dòng chảy: "cột này tối đa 3 thẻ". Nó là một loại **Explicit Policy**.
> - Muốn **đo** dòng chảy thì dùng các chỉ số riêng (xem [Agile Metrics](./pmp_agile-metrics.md)):
>   - **Cycle Time:** thời gian từ lúc bắt đầu làm đến lúc xong một thẻ.
>   - **Lead Time:** thời gian từ lúc yêu cầu được đưa vào bảng đến lúc xong.
>   - **Throughput:** số thẻ hoàn thành trong một khoảng thời gian.
>   - **Cumulative Flow Diagram (CFD):** biểu đồ cho thấy số thẻ ở từng cột theo thời gian. Dải nào phình to là dải đó đang tắc.
> - Kể cả chỉ số cũng chỉ cho biết **ở đâu** và **bao nhiêu**, không cho biết **vì sao**. Muốn biết vì sao một việc bị kẹt thì phải **hỏi team**.

### 6. Sáu thực hành cốt lõi của Kanban Method

1. **Visualize** (Trực quan hóa) công việc.
2. **Limit WIP** (Giới hạn công việc dở dang).
3. **Manage Flow** (Quản lý dòng chảy): theo dõi việc có chảy đều không.
4. **Make Policies Explicit** (Làm rõ chính sách).
5. **Implement Feedback Loops** (Vòng phản hồi): họp, review định kỳ.
6. **Improve Collaboratively, Evolve Experimentally** (Cải tiến cùng nhau, thử nghiệm dần).

#### Các buổi họp phản hồi (Kanban Cadences)

Kanban **không bắt buộc** các sự kiện cố định như Scrum, nhưng Kanban Method gợi ý một số buổi họp định kỳ (*cadences*). Các buổi hay gặp nhất:

| Buổi họp | Tần suất | Mục đích |
|---|---|---|
| **Daily Kanban Meeting** (họp điều phối hằng ngày) | Hằng ngày, khoảng 15 phút | Cả team đứng trước bảng, xem dòng chảy, **tập trung vào việc bị chặn và việc chậm** |
| **Replenishment Meeting** (họp bổ sung việc) | Hằng tuần hoặc khi cần | Chọn việc mới từ backlog đưa vào cột "To Do" |
| **Delivery Planning Meeting** (họp kế hoạch bàn giao) | Trước mỗi lần bàn giao | Lên kế hoạch cho các lần giao hàng, milestone |
| **Service Delivery Review** (review dịch vụ) | Hai tuần hoặc hằng tháng | Xem team có giao hàng đúng kỳ vọng của khách hàng không (dựa trên Lead Time, Throughput...) |

**Daily Kanban Meeting khác Daily Scrum ở đâu?**

* **Daily Scrum** thường đi **theo từng người**: "Hôm qua tôi làm gì, hôm nay làm gì, có gì cản trở không?".
* **Daily Kanban Meeting** đi **theo từng thẻ**, đọc bảng **từ phải sang trái** (từ "gần Done" ngược về "To Do"). Câu hỏi chính là: *"Thẻ nào đang kẹt? Cần gì để nó đi tiếp?"*.
* Lý do đọc từ phải sang trái: những thẻ **gần xong nhất** mang lại giá trị sớm nhất, nên gỡ kẹt cho chúng trước (đúng tinh thần *"Stop Starting, Start Finishing"*).

### 7. Kanban so với Scrum

| | **Scrum** | **Kanban** |
|---|---|---|
| Nhịp làm việc | Chia **Sprint** cố định | **Liên tục**, không có Sprint |
| Khi nào nhận việc mới | Đầu Sprint (khi lập kế hoạch) | **Bất cứ lúc nào** còn chỗ (kéo) |
| Giới hạn | Số việc trong Sprint | **WIP limit** từng cột |
| Vai trò | Bắt buộc: Product Owner, Scrum Master, Developers | **Không bắt buộc** vai trò mới, giữ nguyên vai trò hiện có |
| Họp | Sự kiện bắt buộc: Sprint Planning, Daily Scrum, Review, Retrospective | **Không bắt buộc**, có các buổi họp định kỳ gợi ý (Daily Kanban Meeting, Replenishment...) |
| Đo lường chính | Velocity, Burndown | **Cycle Time, Lead Time, Throughput, CFD** |
| Phù hợp | Phát triển sản phẩm có mục tiêu theo chu kỳ | Bảo trì, hỗ trợ, việc phát sinh ngẫu nhiên |

Hai cách này có thể kết hợp: **Scrumban** (giữ họp Daily/Retrospective của Scrum nhưng làm theo dòng chảy Kanban).

### 8. Kanban trong dự án Hybrid

* Kanban đóng vai trò **"xương sống"** trong dự án lai (Hybrid): nó có thể vẽ dòng chảy từ giai đoạn **thiết kế theo Waterfall** → qua các **Sprint Agile** của lập trình → đến khâu **triển khai (deploy)** của đội vận hành.
* Nhờ vậy các nhóm làm theo các phương pháp khác nhau vẫn **nhìn chung một tấm bảng**, không còn bị cô lập trong "silo" riêng.

### 9. Đánh giá và gỡ trở ngại (Roadblocks) trong Kanban

Khi PM muốn biết **điều gì đang cản trở** team hoàn thành công việc, cách làm chuẩn Kanban là:

```
[1. Nhìn bảng: thẻ nào có nhãn Blocked? cột nào đang ứ?]
        │
        ▼
[2. Daily Kanban Meeting: cùng team xem từng thẻ bị chặn, hỏi "vì sao kẹt, cần gì để đi tiếp?"]
        │
        ▼
[3. Gỡ trở ngại: team tự gỡ, hoặc swarming cả nhóm cùng làm, hoặc PM gỡ những việc vượt tầm team]
        │
        ▼
[4. Ngăn tái diễn: nếu một loại trở ngại lặp lại nhiều lần ➔ điều chỉnh Explicit Policy hoặc WIP limit]
```

* **Dùng công cụ đã có trước khi tạo công cụ mới.** Bảng Kanban và buổi họp hằng ngày đã có sẵn thông tin về việc bị chặn. Không cần thiết kế thêm chỉ số hay báo cáo mới.
* **Hỏi cả team, không hỏi riêng một người.** Người làm thẻ đó hiểu rõ nhất vì sao nó kẹt, và cả team cùng nghe thì có thể giúp ngay (ai rảnh thì nhận phần việc liên quan).
* **PM là người dọn chướng ngại (Servant Leader):** Trở ngại nào team tự gỡ được thì để team gỡ. Trở ngại nào vượt tầm team (chờ phòng ban khác, chờ khách hàng, thiếu quyền truy cập) thì PM đứng ra giải quyết.
* **Trước milestone lớn:** Ưu tiên gỡ kẹt cho những thẻ **gần Done** nhất, hạn chế mở việc mới.

## **Additional**

### **Điều kiện phụ thuộc**

> Lean Thinking, TPS & House of Lean (Kanban sinh ra từ Toyota Production System), Hybrid Frameworks

Xem thêm: [Hybrid Framework](./pmp_hybrid_framework.md), [Agile Metrics](./pmp_agile-metrics.md) (CFD, Lead/Cycle Time đo dòng chảy), [Iterative & Incremental Delivery](./pmp_iterative-incremental.md).

### **Ví dụ thực tế: bài tập nhóm 5 người**

Nhóm dùng Trello với 4 cột và WIP Limit "Đang làm ≤ 4" (5 người nhưng chỉ cho tối đa 4 việc cùng lúc).

* Thứ Hai: 4 thẻ đã ở "Đang làm", không thể kéo thêm thẻ nào. Nam đã xong phần của mình nên giúp Lan review thay vì mở thêm việc mới.
* Thứ Tư: Cột "Đang kiểm tra" tích 3 thẻ, chưa ai review. Nhóm thấy ngay **điểm nghẽn** và dành chiều nay để review hết.
* Kết quả: số việc "xong" mỗi tuần tăng dù không ai làm thêm giờ.

### **Câu hỏi để bạn tự ôn**

1. Giải thích hệ thống "Kéo" và "Đẩy" bằng ví dụ ở nhà hàng hoặc nhóm bạn.
2. Vì sao giới hạn WIP lại giúp việc xong **nhanh hơn** thay vì chậm hơn?
3. "Explicit Policies" là gì? Viết ra điều kiện để một thẻ chuyển từ "Đang làm" sang "Kiểm tra" trong nhóm bạn.
4. Cột "In Test" luôn đầy còn "In Progress" luôn trống. Bảng Kanban đang nói gì với bạn?
5. Khi nào chọn Kanban thay vì Scrum?

