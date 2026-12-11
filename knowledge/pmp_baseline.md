# **Baseline (Đường cơ sở): Phiên bản Kế hoạch đã được phê duyệt chốt, dùng để so sánh với thực tế.**

## **Main Knowledge**

### Concept

- **Baseline** là **phiên bản đã được phê duyệt chính thức** của một sản phẩm công việc hoặc kế hoạch (phạm vi, tiến độ, chi phí). Baseline có 2 đặc điểm cốt lõi:
	1. **Chỉ có thể bị thay đổi thông qua quy trình kiểm soát thay đổi chính thức** (Change Request ➔ [Perform ICC](./pmp_icc.md)).
	2. **Được dùng làm mốc so sánh với thực tế** để đánh giá dự án đang chạy nhanh hay chậm, lời hay lỗ, làm thừa hay làm thiếu.
- **Thước đo hiệu suất:** Baseline là mốc tham chiếu để so sánh **kế hoạch đã duyệt** với **dữ liệu thực tế** (*Actuals*), từ đó tính ra **độ lệch** (*variance*).
- **Trọng tài khi có tranh chấp:** Khi các bên bất đồng ("làm thiếu" hay "làm đủ", "vượt chi" hay "đúng ngân sách"), câu trả lời nằm ở **baseline đã được chính các bên phê duyệt**, không nằm ở ý kiến của bên nào.
- **Bảo toàn lịch sử quá khứ:** Khi tái thiết lập đường cơ sở (*re-baselining*) do có thay đổi lớn được duyệt, các điều chỉnh **chỉ áp dụng từ thời điểm hiện tại trở đi**. Hiệu suất quá khứ **tuyệt đối không được sửa** để bảo vệ tính toàn vẹn của dữ liệu lịch sử.
- **Liên kết với EVM:** Bộ ba baseline tích hợp (PMB, xem mục C) tạo ra đường **Planned Value (PV)** hình chữ S, là nền tảng để chạy **Earned Value Management (EVM)**.

#### A. Thước đo hiệu suất thực tế (Performance Measurement)

- Một con số thực tế đứng một mình **không nói lên điều gì**. Chỉ khi đặt cạnh baseline, nó mới trở thành thông tin để ra quyết định:

| Dữ liệu thực tế | Đối chiếu baseline | Kết luận |
|---|---|---|
| Đã tiêu 30 triệu | Cost Baseline cho phần việc này: 25 triệu | Vượt chi 5 triệu |
| Dựng xong sân khấu ngày thứ 4 | Schedule Baseline: ngày thứ 2 | Trễ 2 ngày |
| Sản phẩm có 8 tính năng | Scope Baseline: 10 tính năng | Thiếu 2 tính năng (hoặc 2 tính năng kia chưa bao giờ được cam kết, phải kiểm tra) |

- Không có baseline, PM **không biết dự án đang tốt hay xấu**, không tính được variance, không dự báo được và không có căn cứ để báo cáo với stakeholder.

#### B. Bức tường thép chống "Sửa kế hoạch tùy tiện" (Protection via ICC)

- **Kế hoạch được duyệt sẽ trở thành Baseline và bị khóa cứng (Baseline Freeze).**
	- Trước khi được duyệt, PM có thể sửa bản thảo kế hoạch bao nhiêu lần cũng được. Nhưng **một khi Sponsor đã ký duyệt**, mọi lần sửa đều phải đi qua quy trình kiểm soát thay đổi.
- Muốn điều chỉnh baseline (*re-baselining*), bắt buộc phải lập **Change Request** đi qua quy trình **Perform Integrated Change Control (ICC)** và được người có thẩm quyền chấp thuận.
	- **Ai duyệt?** Do **Change Management Plan** quy định. Thay đổi đụng đến baseline thường do **CCB** hoặc **Sponsor** quyết định. PM chỉ tự duyệt được những thay đổi nhỏ trong ngưỡng quyền hạn và **không đụng đến baseline**.
- **Những gì KHÔNG được làm:**
	- Tự ý sửa baseline cho "khớp" với thực tế để che giấu việc làm chậm hoặc vượt chi.
	- Tự ý cắt hay thêm phạm vi (scope) khi chưa có CR được duyệt, dù là theo yêu cầu của Sponsor hay của khách hàng.
	- Trì hoãn báo cáo độ lệch với hy vọng "sau này sẽ bù lại được".

#### C. Bộ ba "Đường cơ sở đo lường hiệu suất" (Performance Measurement Baseline - PMB)

Trong một dự án chuẩn PMP, PM không chỉ quản lý một baseline đơn lẻ mà quản lý **bộ ba baseline tích hợp**, gọi chung là **PMB**:

```
                      ┌── 1. Scope Baseline    (Phạm vi: Scope Statement + WBS + WBS Dictionary)
PMB (Bộ ba Baseline) ─┼── 2. Schedule Baseline (Tiến độ: Lịch trình đã chốt)
                      └── 3. Cost Baseline     (Chi phí: Ngân sách theo thời gian, đường S-curve)
```

* **Scope Baseline (Phạm vi):** chốt **"CÁI GÌ"** cần bàn giao.
* **Schedule Baseline (Tiến độ):** chốt **"KHI NÀO"** xong.
* **Cost Baseline (Chi phí):** chốt **"BAO NHIÊU TIỀN"**.

- **Ba baseline gắn chặt với nhau.** Đổi một cái thì gần như luôn kéo theo hai cái còn lại:
	- Cắt scope ➔ giảm chi phí, rút ngắn thời gian, nhưng có thể **mất lợi ích** và **giảm chất lượng**.
	- Thêm scope ➔ tăng chi phí và kéo dài thời gian.
	- Rút ngắn thời gian (crashing) ➔ tăng chi phí.
	- Vì vậy khi phân tích một thay đổi hoặc một độ lệch, PM phải xem **cả bộ ba cùng lúc**, không chỉ nhìn một mảnh.
- **Baseline là một phần của Project Management Plan**, không phải toàn bộ PM Plan. PM Plan còn gồm các kế hoạch con (Scope Management Plan, Risk Management Plan, Change Management Plan...).

### Scope Baseline

- **Scope Baseline là "bản hợp đồng cam kết đã được khóa cứng"**, mô tả chính xác **100% những sản phẩm và kết quả bàn giao mà dự án phải hoàn thành**. Nó gồm 3 thành phần:

| Thành phần | Nội dung chính |
|---|---|
| **Project Scope Statement** | Mô tả phạm vi sản phẩm, các deliverable, **tiêu chí nghiệm thu** (*acceptance criteria*), và **những gì KHÔNG nằm trong phạm vi** (*exclusions*) |
| **WBS** | Sơ đồ cây phân rã toàn bộ công việc thành các **Work Package** (xem [WBS](./pmp_wbs.md)) |
| **WBS Dictionary** | Mô tả chi tiết từng Work Package: làm gì, ai làm, tiêu chí hoàn thành |

- **Lưu ý:** Scope Baseline **không chỉ là một sơ đồ cây WBS**. Phần *exclusions* trong Scope Statement rất quan trọng: nó ghi rõ những gì dự án **không cam kết làm**, giúp giải quyết tranh chấp "tưởng là có".
- **Hành động:** PM đóng gói bộ ba tài liệu (**Scope Statement + WBS + WBS Dictionary**) và trình Sponsor hoặc hội đồng phê duyệt.
- **Sau khi phê duyệt:** Bộ ba này chính thức trở thành **Scope Baseline**. Từ thời điểm này, mọi bổ sung hay cắt giảm trên WBS **không được tự ý sửa chui**, mà bắt buộc phải lập Change Request đi qua **Perform ICC**.

#### Tài liệu yêu cầu (Requirements Documentation) KHÁC Scope Baseline

- **Requirements Documentation** ghi lại **mong muốn và nhu cầu** của stakeholder. Đây là **đầu vào** để xây dựng phạm vi.
- **Scope Baseline** là **cam kết đã được chọn lọc và phê duyệt**. Không phải yêu cầu nào cũng được đưa vào: có yêu cầu bị loại vì vượt ngân sách, có yêu cầu bị dời sang giai đoạn sau.
- **Requirements Traceability Matrix (Ma trận truy vết yêu cầu)** nối mỗi yêu cầu với deliverable tương ứng trong WBS. Đây là công cụ để kiểm tra nhanh *"yêu cầu này đã được đưa vào baseline chưa, và đang nằm ở deliverable nào?"*.
- ➔ Khi có tranh chấp về phạm vi, **mốc đối chiếu là Scope Baseline**, không phải tài liệu yêu cầu hay lời nhớ của bất kỳ ai.

### Schedule Baseline

- **Schedule Baseline** là **phiên bản đã được phê duyệt chính thức của mô hình tiến độ (schedule model)**.
- Bản đường cơ sở tiến độ gồm 3 thành phần cốt lõi:
	1. **Ngày bắt đầu và ngày kết thúc đã chốt (Baseline Start & Finish dates)** cho từng hoạt động.
	2. **Các mốc sự kiện quan trọng (Milestone dates):** các trạm kiểm soát bàn giao lớn (ví dụ: ngày xong sân khấu, ngày tổng duyệt, ngày diễn).
	3. **Trình tự logic và quan hệ phụ thuộc (Sequenced dependencies):** việc nào phải làm trước, việc nào làm sau.

#### A. Quy trình tạo ra Schedule Baseline

```
[ WBS (Work Packages) ] ➔ [ 1. Phân rã thành Hoạt động (Activities) ]
                        ➔ [ 2. Sắp thứ tự & Ước lượng thời gian ]
                        ➔ [ 3. Chạy CPM ➔ Phê duyệt ➔ Khóa Schedule Baseline ]
```

1. **Phân rã Work Package thành Hoạt động (Define Activities):** Chia nhỏ các Work Package trên WBS thành các nhiệm vụ chi tiết có thể đo được thời gian.
2. **Sắp xếp thứ tự & Ước lượng thời lượng (Sequence Activities & Estimate Durations):** Đặt quan hệ trước-sau (Predecessors/Successors) và ước lượng số ngày cho từng việc.
3. **Chạy CPM & Trình phê duyệt (Develop Schedule):** Dùng **Phương pháp Đường găng (CPM - Forward & Backward Pass)** để tính thời gian ngắn nhất hoàn thành dự án (xem [CPM](./pmp_cpm.md)). Khi lịch trình được Sponsor ký duyệt, nó trở thành **Schedule Baseline**.

#### B. Thước đo hiệu suất trong EVM & Control Schedule

Trong quá trình theo dõi (Control Schedule), PM so sánh ngày thực tế (Actual dates) với ngày trên **Schedule Baseline** để kiểm tra độ lệch. Khi chạy **EVM**, baseline cung cấp **PV** để tính:
* **Schedule Variance (SV):** SV = EV - PV (Âm nghĩa là đang chậm tiến độ).
* **Schedule Performance Index (SPI):** SPI = EV / PV (Nhỏ hơn 1.0 nghĩa là tốc độ làm việc chậm hơn kế hoạch).

> ⚠️ **SV tính bằng tiền, không tính bằng ngày.** SV = -5 triệu nghĩa là *"giá trị công việc làm được ít hơn kế hoạch 5 triệu"*, không phải "trễ 5 ngày". Muốn biết trễ bao nhiêu ngày thì so ngày thực tế với ngày trên Schedule Baseline. Ngoài ra SPI tính trên **toàn dự án**, nên có thể vẫn gần 1.0 dù một việc trên **đường găng** đang trễ. PM luôn phải kiểm tra thêm critical path.

#### C. Bức tường thép bảo vệ lịch trình (Cơ chế ICC)

Một khi Schedule Baseline đã được khóa, **không ai được tự ý kéo dài deadline hay sửa ngày hoàn thành chui**. Mọi xê dịch mốc thời gian ảnh hưởng đến baseline đều phải đệ trình Change Request đi qua **Perform ICC**.

### Cost Baseline

- **Cost Baseline** là **ngân sách đã được phê duyệt và phân bổ theo thời gian** (*time-phased budget*), vẽ thành đường **S-curve**. Chi tiết xem [Cost Baseline](./pmp_cost-baseline.md).
- **Cách tính (cộng dồn từ dưới lên):**

```
Activity Cost Estimates
  + Contingency Reserve (dự phòng cho rủi ro đã nhận diện)
  = Work Package ➔ Control Accounts
  = COST BASELINE                       ◄── PM quản lý, dùng để đo EVM
  + Management Reserve (dự phòng cho rủi ro chưa biết)
  = PROJECT BUDGET (Tổng ngân sách)     ◄── Sponsor kiểm soát phần Management Reserve
```

- **Cost Baseline bao gồm** [Contingency Reserve](./pmp_contingency-reserve.md), **nhưng KHÔNG bao gồm** [Management Reserve](./pmp_management-reserve.md).
	- Dùng Contingency Reserve cho một rủi ro đã nhận diện ➔ **không** làm thay đổi Cost Baseline (vì nó đã nằm sẵn trong baseline).
	- Dùng Management Reserve ➔ phải có **CR được duyệt**, và Cost Baseline **tăng lên** tương ứng.
- **Chỉ số EVM về chi phí:**
	* **Cost Variance (CV):** CV = EV - AC (Âm nghĩa là đang vượt chi).
	* **Cost Performance Index (CPI):** CPI = EV / AC (Nhỏ hơn 1.0 nghĩa là mỗi đồng bỏ ra thu về ít hơn một đồng giá trị).

> 💡 **"Vượt chi" phải so với giá trị công việc đã làm (EV), không phải so với tổng tiền dự kiến (PV).** Đã tiêu 60 triệu (AC) trong khi kế hoạch đến hôm nay là 50 triệu (PV) chưa chắc là vượt chi, có thể team đang làm **nhanh hơn** kế hoạch. Phải xem EV: nếu công việc đã làm chỉ đáng 50 triệu thì CV = 50 - 60 = -10 triệu, đó mới là vượt chi.

### Khi nào giữ baseline, khi nào re-baseline?

**Không phải cứ lệch baseline là sửa baseline.** Đây là điểm đề thi PMP rất hay bẫy:

| Tình huống | Hành động đúng | Baseline |
|---|---|---|
| Lệch **nhỏ**, trong ngưỡng cho phép (*variance threshold*) | Theo dõi, ghi nhận | **Giữ nguyên** |
| Lệch **vượt ngưỡng** nhưng vẫn có thể kéo về được | **Phân tích nguyên nhân** ➔ **Corrective Action** (crashing, fast-tracking, điều chỉnh nguồn lực...) | **Giữ nguyên**, cố đưa dự án về đúng baseline |
| Rủi ro đã nhận diện xảy ra, nằm trong Contingency Reserve | Thực hiện kế hoạch ứng phó, dùng Contingency Reserve | **Giữ nguyên** |
| Có **thay đổi được duyệt** (thêm/bớt scope, yêu cầu pháp lý mới...) | CR ➔ ICC ➔ được duyệt | **Cập nhật** baseline |
| Lệch **quá lớn**, baseline cũ **không còn thực tế** để làm mốc so sánh | Cùng stakeholder lập kế hoạch khắc phục ➔ CR **re-baseline** ➔ ICC ➔ được duyệt | **Re-baseline**, dữ liệu quá khứ giữ nguyên |

- **Re-baselining là biện pháp cuối cùng, không phải lối thoát.** Nếu cứ lệch là sửa baseline thì baseline mất ý nghĩa làm thước đo. Mục đích của re-baseline là **có lại một mốc so sánh thực tế** cho phần còn lại của dự án, **không phải** để báo cáo trông đẹp hơn.
- **Khi re-baseline, phải bảo vệ lợi ích cốt lõi.** Điều chỉnh scope, schedule, cost thế nào thì vẫn phải giữ những **lợi ích quan trọng** mà dự án được lập ra để mang lại (xem [Benefits Management](./pmp_benefits-management.md)).

### Baseline trong môi trường Agile

- Dự án **predictive** khóa chặt cả ba baseline ngay từ đầu.
- Dự án **adaptive (Agile)** thường cố định **thời gian và chi phí** (mỗi sprint, mỗi release), còn **phạm vi linh hoạt** qua Product Backlog. Thay đổi phạm vi được đón nhận qua việc sắp xếp lại backlog, không cần CR cho từng thay đổi.
- Agile vẫn có mốc để so sánh: **Release Plan**, **Sprint Goal**, và các chỉ số như velocity, burndown/burnup (xem [Agile Metrics](./pmp_agile-metrics.md)).

## **Bài học từ đề thi**

### Tình huống 1: Lệch baseline lớn, mỗi stakeholder kéo một hướng

> *Chi phí thực tế vượt baseline 20%. Sponsor muốn cắt scope, QA lead cảnh báo sẽ tăng lỗi, Finance manager đề nghị reset baseline, Client đòi giữ toàn bộ lợi ích.*

**Cách xử lý đúng:**
1. **Ghi nhận và báo cáo trung thực độ lệch.** Không che giấu, không trì hoãn.
2. **Phân tích tác động lên cả bộ ba baseline** (scope, schedule, cost), không chỉ một mảnh.
3. **Cùng các stakeholder lập kế hoạch khắc phục.** Lắng nghe tất cả các bên, kể cả bên cảnh báo rủi ro (QA lead).
4. Nếu baseline cũ không còn thực tế ➔ lập **CR re-baseline** ➔ đi qua **ICC** ➔ chờ phê duyệt.
5. **Bảo vệ các lợi ích quan trọng** của dự án trong phương án mới.
6. Sau khi re-baseline, **dữ liệu vượt chi 20% trong quá khứ vẫn được giữ nguyên**.

**Bẫy thường gặp:**

| Đáp án sai | Vì sao sai |
|---|---|
| Cắt scope và giảm testing **ngay** để tiết kiệm | Sửa baseline chui, không qua ICC. Hy sinh chất lượng và lợi ích |
| **Trì hoãn báo cáo** vì "sau này sẽ tiết kiệm lại" | Che giấu độ lệch, vi phạm tính minh bạch |
| **Giải thích** rằng cắt scope "ít hậu quả" | Không phải hành động khắc phục. Bỏ qua cảnh báo của QA và yêu cầu của client |

### Tình huống 2: Tranh chấp "làm thiếu hay làm đủ"

> *Demo prototype giữa dự án, customer nói thiếu nhiều tính năng quan trọng và leo thang. Sponsor nói dự án đúng kế hoạch, team nói đã làm đúng Scope Baseline và WBS. PM được giao làm rõ lo ngại của customer có đúng không.*

**Cách xử lý đúng: dùng baseline làm trọng tài.**

```
Customer: "Thiếu tính năng X!"
        │
        ▼
[ BƯỚC 1: Kiểm tra Scope Baseline ]  (Scope Statement + exclusions, WBS, WBS Dictionary, Traceability Matrix)
        │
        ├── X CÓ trong baseline ➔ Team làm thiếu thật ➔ Tìm nguyên nhân ➔ Corrective Action / Defect Repair
        │
        └── X KHÔNG có trong baseline ➔ Đây là yêu cầu MỚI ➔ Muốn thêm thì lập CR ➔ ICC ➔ Chờ phê duyệt
```

- **Xác minh sự thật trước, giải pháp sau.** Chưa biết ai đúng thì chưa thể chọn hướng đi.
- **Đối chiếu với Scope Baseline, không phải tài liệu yêu cầu.** Một yêu cầu có trong Requirements Documentation chưa chắc đã được đưa vào baseline.
- **Kiểm tra baseline giúp bảo vệ quan hệ stakeholder.** Cuộc tranh cãi chuyển từ "ai nói đúng" sang "tài liệu mà chính các bên đã duyệt nói gì". Không ai bị đổ lỗi khi chưa có bằng chứng.
- **Demo prototype sớm là việc tốt.** Nó giúp phát hiện khoảng cách giữa **kỳ vọng** của customer và **baseline** ngay giữa dự án, thay vì đến lúc nghiệm thu cuối cùng.

**Bẫy thường gặp:**

| Đáp án sai | Vì sao sai |
|---|---|
| Điều tra **vì sao** team không làm tính năng | Mặc định customer đúng khi chưa xác minh. Là bước thứ hai, chỉ làm khi đã biết tính năng có trong baseline |
| Xin thêm **budget/contingency** để làm tính năng | Mặc định phải làm, trong khi chưa biết tính năng có thuộc phạm vi hay không |
| Lập **kế hoạch thay đổi** để thêm tính năng | Nhảy thẳng đến giải pháp. Nếu tính năng đã có trong baseline thì đây không phải "thay đổi" mà là sửa lỗi |

### Bảng từ khóa nhanh

| Đề thi nói... | Nghĩ ngay đến... |
|---|---|
| *"exceeds the baseline"*, *"variance"*, *"off track"* | Phân tích nguyên nhân ➔ Corrective Action. Chưa vội re-baseline |
| *"baseline reset"*, *"re-baseline"*, *"realign"* | CR ➔ ICC ➔ phê duyệt. Dữ liệu quá khứ giữ nguyên |
| *"customer claims missing features"*, *"disputed scope"* | Kiểm tra **Scope Baseline** trước |
| *"reduce scope to save money"* | Cắt scope = đổi Scope Baseline ➔ phải qua ICC, xem tác động lên lợi ích và chất lượng |
| *"delay reporting"*, *"savings will appear later"* | Luôn sai. Báo cáo trung thực và kịp thời |

## **Additional**

### **Điều kiện phụ thuộc**:

> *Project Management Plan* (Các baseline là **thành phần** của Project Management Plan, được chốt lại để làm thước đo. PM Plan còn chứa các kế hoạch con khác)
> *Perform ICC, Change Request* (Cánh cổng duy nhất để thay đổi baseline)

### Ví dụ

* Khi PM tiêu hết **30 triệu VNĐ**, con số đó vô nghĩa nếu không đối chiếu với **Cost Baseline (25 triệu VNĐ)** để biết mình đang tiêu lố tiền.
* Khi bạn Nam dựng xong sân khấu vào **Ngày thứ 4**, con số đó vô nghĩa nếu không đối chiếu với **Schedule Baseline (Ngày thứ 2)** để biết bạn ấy đang làm trễ 2 ngày.

#### "Đại nhạc hội Chào tân sinh viên" - Ví dụ 1: Thay đổi lớn ➔ Re-baseline

* **Baseline ban đầu:** Sân khấu 100m², dựng trong 5 ngày, ngân sách 50 triệu VNĐ, đêm diễn ngày **20/11**.
* **Tình huống phát sinh:** Vào ngày thứ 3, bão lớn làm hỏng bộ khung thép. Ban Hậu cần báo cần mua bộ khung mới đắt hơn và mất thêm 2 ngày thi công, khiến đêm diễn không thể giữ ngày 20/11.
* **Xử lý chuẩn Baseline:**
  1. PM **KHÔNG ĐƯỢC** tự ý sửa ngày diễn trên lịch từ 20/11 sang 22/11.
  2. PM kiểm tra Risk Register: nếu rủi ro thời tiết đã được nhận diện và có **Contingency Reserve**, phần tiền mua khung mới lấy từ đó trước (không đổi Cost Baseline).
  3. Việc **dời ngày diễn** chắc chắn đụng đến Schedule Baseline ➔ PM lập **Change Request**, phân tích tác động tài chính và tiến độ, gửi Thầy Bí thư (Sponsor).
  4. Thầy Bí thư phê duyệt ➔ Baseline mới chính thức được cập nhật (**Schedule Baseline mới: dựng 7 ngày, đêm diễn 22/11**).
  5. **Bảo tồn lịch sử:** Dữ liệu của 3 ngày đã qua vẫn giữ nguyên. Baseline mới chỉ áp dụng từ thời điểm phê duyệt trở đi.

#### "Đại nhạc hội Chào tân sinh viên" - Ví dụ 2: Lệch tiến độ ➔ Giữ baseline, dùng Corrective Action

* **Schedule Baseline được duyệt:**
  * *Ngày 10/10:* Thuê xong mặt bằng.
  * *Ngày 15/10:* Dựng xong khung sân khấu chính.
  * *Ngày 20/10 (Milestone):* Khai mạc Đêm nhạc.
* **Thực tế diễn ra:** Đến hết ngày 17/10 đội hậu cần mới dựng xong sân khấu (chậm 2 ngày so với Baseline).
* **Xử lý của PM:**
  1. So với Schedule Baseline, PM thấy mốc 15/10 **trễ 2 ngày**, và chỉ số **SV âm** xác nhận giá trị công việc làm được đang ít hơn kế hoạch.
  2. PM kiểm tra thấy việc dựng sân khấu nằm trên **Đường găng (Critical Path)** ➔ nếu không xử lý, ngày khai mạc 20/10 sẽ bị trễ theo.
  3. Ngày khai mạc không thể dời (đã in vé, đã mời ca sĩ) ➔ PM **giữ nguyên baseline** và chọn **Corrective Action**:
     * **Crashing:** bổ sung tiền thuê thợ chuyên nghiệp làm tăng ca ➔ kịp tiến độ nhưng **tăng chi phí**.
     * **Fast-tracking:** cho khâu trang trí chạy song song với khâu hoàn thiện sân khấu ➔ không tốn thêm tiền nhưng **tăng rủi ro phải làm lại**.
  4. Nếu Corrective Action cần thêm tiền vượt quá quyền hạn của PM ➔ lập CR trình Sponsor.

* **So sánh 2 ví dụ:** Ví dụ 1 là thay đổi lớn làm baseline cũ **không còn khả thi** ➔ re-baseline. Ví dụ 2 là độ lệch **vẫn kéo về được** ➔ giữ baseline và khắc phục.
