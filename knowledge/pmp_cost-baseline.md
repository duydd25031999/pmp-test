# **Cost Baseline (Đường cơ sở chi phí): Áp dụng giá trị tiền tệ vào CPM và WBS để ra ngân sách (Cost).**

## **Main Knowledge**

### Concept

> **Cost Baseline** là **ngân sách đã được phê duyệt và phân bổ theo thời gian** (*time-phased*), **không bao gồm Management Reserve**. Nó cho biết **tiêu bao nhiêu tiền, cho phần việc nào, vào lúc nào**, và chỉ được thay đổi qua quy trình kiểm soát thay đổi chính thức.
  - Nếu WBS cho em biết *cần làm những sản phẩm gì*
  - CPM cho biết *mất bao nhiêu thời gian*
  - thì Cost Baseline cho biết *mỗi phần việc đó tốn bao nhiêu tiền và tiền được tiêu vào lúc nào*

#### Tháp cộng dồn "Bottom-Up": 5 Tầng cấu thành Cost Baseline

- Để tạo ra một **Cost Baseline** chuẩn chỉ, PM không bao giờ phán đoán con số tổng một cách cảm tính. 
- Thay vào đó, PM thực hiện kỹ thuật **Cộng dồn từ dưới lên (Cost Aggregation / Bottom-Up)** qua 5 tầng gạch:

```
[ TỔNG NGÂN SÁCH DỰ ÁN (Project Budget) ] 
       ▲
       ├── Management Reserve (Dự phòng quản lý - Unknown-Unknowns) [KHÔNG NẰM TRONG BASELINE]
       │
[ COST BASELINE (Đường cơ sở chi phí) ] ◄── (ĐÃ KHÓA CỨNG BASELINE)
       ▲
       ├── 4. Control Accounts (Tài khoản kiểm soát)
       │       ▲
       │       └── 3. Work Package Cost Estimates (Chi phí Gói công việc)
       │               ▲
       │               └── 2. Contingency Reserves (Dự phòng cho Known-Unknowns)
       │                       ▲
       │                       └── 1. Activity Cost Estimates (Chi phí ước tính từng Hoạt động)
```

1. Activity Cost Estimates (Chi phí ước tính các Hoạt động) = chi phí thô cho từng hành động nhỏ nhất
2. Contingency Reserve cho từng Hoạt động / Gói việc (Dự phòng rủi ro "Đã biết")
  - Đây là khoản tiền được trích ra để xử lý các **Known-Unknowns** – tức là những rủi ro **đã nhận diện trước và có trong Risk Register**, biết là có thể xảy ra nhưng chưa rõ mức độ tác động chính xác.
3. Work Package Cost Estimates (Chi phí Gói công việc)
  - Gom toàn bộ chi phí các hoạt động thành phần cộng với lượng **Contingency Reserve** của gói đó.
4. Tài khoản kiểm soát (Control Accounts): Gom các Gói công việc con lên các nút quản lý cao hơn trên cây WBS.
  - **(!) Control Account là điểm đo lường EVM:** tại đây **phạm vi, tiến độ và chi phí được tích hợp** để so sánh với Earned Value (xem mục "Nối Scope ↔ Cost ↔ EVM").
5. COST BASELINE (Đường cơ sở chi phí): Tổng cộng tất cả các **Control Accounts** (đã bao gồm các quỹ **Contingency Reserves**) sẽ tạo nên **Cost Baseline**. Đây là con số ngân sách chính thức được phê duyệt.

#### Bẫy thi PMP kinh điển: Mối quan hệ giữa Baseline & Dự phòng (Reserves), sự khác biệt giữa hai quỹ dự phòng

| Tiêu chí | Contingency Reserve (Dự phòng rủi ro) | Management Reserve (Dự phòng quản lý) |
| :--- | :--- | :--- |
| **Loại rủi ro** | **Known-Unknowns:** Rủi ro *đã nhận diện*, có trong Risk Register. | **Unknown-Unknowns:** Rủi ro *chưa được nhận diện*, không ai lường trước. |
| **Vị trí** | **NẰM TRONG Cost Baseline**. | **NẰM NGOÀI Cost Baseline** (Nằm phía trên Baseline). |
| **Thẩm quyền** | **PM được sử dụng** khi rủi ro đã nhận diện xảy ra, theo quy định trong kế hoạch quản lý rủi ro / chi phí. | **PM không được tự ý dùng**; bắt buộc phải nộp Change Request trình Sponsor duyệt. |
| **Khi được sử dụng** | Không làm thay đổi Cost Baseline (vì đã nằm sẵn bên trong). | Khoản được duyệt **được cộng vào Cost Baseline** (re-baseline). |
| **Trong EVM** | Là một phần của PV / BAC. | **Không** tính vào EVM. |

👉 **Công thức tài chính tối cao:**

> Project Budget (Tổng ngân sách dự án) = Cost Baseline + Management Reserve

---

#### Đường cong chữ S (S-Curve) – Hình hài của Cost Baseline

> Biểu diễn **Cost Baseline** theo các mốc thời gian (Time-phased / dòng thời gian thực tế) luôn có dạng **Đường cong chữ S (S-curve)**

- **Giai đoạn đầu (Đáy chữ S):** Chi tiêu ít do mới khởi động, họp hành, chuẩn bị giấy phép.

- **Giai đoạn giữa (Thân chữ S dốc đứng):** Chi tiêu tăng vọt do tập trung thi công.

- **Giai đoạn cuối (Đỉnh chữ S tiệm cận nằm ngang):** Chi tiêu chậm lại, chỉ còn thanh toán nốt chi phí dọn dẹp và đóng dự án.

- Đường S-curve này chính là đường **Planned Value (PV)**: giá trị công việc **lẽ ra phải hoàn thành** tính đến từng thời điểm theo kế hoạch. Điểm cuối của đường chính là **BAC** (*Budget at Completion* – tổng Cost Baseline).
- **(!) Lưu ý:** So **AC với PV** chỉ cho biết dự án **tiêu tiền** nhanh hay chậm hơn kế hoạch, **không** cho biết làm việc có hiệu quả hay đúng tiến độ không. Muốn biết điều đó phải có thêm **EV** (xem mục đo lường bên dưới).

### Management Reserves

- Chi phí dự phòng cho rủi ro chưa biết - Unknown-Unknown
  - Thuộc quyền kiểm soát của Sponsor và nằm ngoài Cost Baseline
- **Cost Baseline = "Ví tiền của PM":** Bao gồm chi phí công việc + Contingency Reserve. PM được chủ động dùng "ví" này để giải quyết công việc theo kế hoạch đã duyệt.
- **Management Reserve = "Két sắt của Sponsor":** PM **không có thẩm quyền** tự ý chi tiêu khoản này. 
  - Nếu muốn dùng, PM bắt buộc phải làm Yêu cầu thay đổi (Change Request) trình lên Sponsor và Stakeholder phê duyệt thông qua quy trình **Integrated Change Control (ICC)**.
```
TỔNG NGÂN SÁCH DỰ ÁN (Project Budget) = COST BASELINE (Gồm Chi phí Công việc + Contingency Reserves, Của PM) + MANAGEMENT RESERVES (Của Sponsor)
```

### Bảo vệ và đo lường sống còn của **Cost Baseline (Đường cơ sở chi phí)**

#### 1. Cơ chế bảo vệ thay đổi: "Chiếc két sắt đã khóa cứng"

- Sau khi kế hoạch ngân sách Sponsor duyệt, con số này không còn là một bản thảo để thích sửa lúc nào cũng được. Nó chính thức trở thành **Cost Baseline** - một cấu trúc bị **khóa cứng (Baseline Freeze)**.
  - Nếu cứ thấy thiếu tiền là tự nâng ngân sách lên, hoặc tự ý duyệt thêm tiền, dự án sẽ lập tức rơi vào cảnh **vỡ quỹ (Cost Overrun)** và mất kiểm soát tài chính.

- Muốn thay đổi Cost Baseline thì bắt buộc phải đi qua quy trình **Kiểm soát thay đổi tích hợp (Perform ICC)** (chi tiết: `pmp_icc.md`):
  1. **Phân tích tác động** (lên chi phí, tiến độ, phạm vi, rủi ro...)
  2. **Xác định phương án** và chọn phương án khuyến nghị
  3. **Lập & nộp Change Request (CR)**
  4. **Chờ Hội đồng duyệt (CCB / Sponsor)**
  5. **Cập nhật Baseline (Re-baselining)** và thông báo

---

#### 2. Nối Scope ↔ Cost ↔ EVM: Phạm vi phải "đo được"

- **Performance Measurement Baseline (PMB):** Là **Scope Baseline + Schedule Baseline + Cost Baseline tích hợp với nhau**, dùng làm thước đo cho EVM. *(Kiến thức PMP chung)*
- **(!) Muốn đo được giá trị, phạm vi phải được định lượng ngay từ khi lập kế hoạch:**
	- Mỗi hạng mục phạm vi (deliverable / work package trong WBS) được gán **một phần giá trị** của tổng ngân sách, thường biểu diễn bằng **tỷ lệ phần trăm** của BAC.
	- Khi hạng mục đó hoàn thành một phần, ta tính được ngay **giá trị đã đạt được (EV)**.
	- Một scope statement **mô tả chi tiết bằng chữ** giúp phạm vi **rõ ràng** (biết làm gì, tránh Scope Creep), nhưng **chưa làm phạm vi đo được**. Đề hỏi về *"expected value"*, *"performance indices"* ➔ cần phạm vi **định lượng**.

```
EV = % hoàn thành × Ngân sách của hạng mục        (cộng dồn tất cả hạng mục ➔ EV của dự án)
```

*Ví dụ ở Nhạc hội (BAC = 15 triệu):*

| Hạng mục phạm vi | Tỷ lệ giá trị | % hoàn thành | EV |
|---|---|---|---|
| Hệ thống âm thanh | 20% (3 triệu) | 100% | 3 triệu |
| Sân khấu & ánh sáng | 50% (7,5 triệu) | 40% | 3 triệu |
| Truyền thông & in ấn | 30% (4,5 triệu) | 0% | 0 |
| **Tổng** | 100% | | **EV = 6 triệu** |

---

#### 3. Vai trò đo lường: "Chiếc thước đo tài chính khách quan" (EVM)

> Để biết sức khỏe thực sự của dự án, PM dùng **Cost Baseline** làm "chiếc thước đo chuẩn" và đối chiếu **BA chỉ số** của **Earned Value Management (EVM)**:

| Chỉ số | Câu hỏi nó trả lời | Lấy từ đâu |
|---|---|---|
| **PV (Planned Value)** | *Theo kế hoạch, đến giờ **lẽ ra** phải làm xong khối lượng trị giá bao nhiêu?* | Đường S-Curve của Cost Baseline |
| **EV (Earned Value)** | *Thực tế **đã làm xong** khối lượng trị giá bao nhiêu?* | % hoàn thành × ngân sách |
| **AC (Actual Cost)** | *Thực tế **đã tiêu** bao nhiêu tiền?* | Sổ sách tài chính |

> **(!) EV là "trung tâm":** mọi công thức đều so **EV** với một thứ khác. Không có EV thì không tính được chỉ số hiệu suất nào.

##### Công thức hiệu suất

| Công thức | Ý nghĩa | Đọc kết quả |
|---|---|---|
| **CV = EV − AC** | Chênh lệch chi phí (*Cost Variance*) | **< 0**: vượt chi phí; **> 0**: dưới chi phí |
| **SV = EV − PV** | Chênh lệch tiến độ (*Schedule Variance*) | **< 0**: chậm tiến độ; **> 0**: vượt tiến độ |
| **CPI = EV / AC** | Hiệu suất chi phí: 1 đồng tiêu ra làm được bao nhiêu giá trị | **< 1**: vượt chi phí so với giá trị làm được; **> 1**: tiết kiệm |
| **SPI = EV / PV** | Hiệu suất tiến độ: làm được bao nhiêu so với kế hoạch | **< 1**: chậm tiến độ; **> 1**: nhanh hơn kế hoạch |

- **CPI < 1 KHÔNG có nghĩa là "dự án đang lỗ"** theo nghĩa kinh doanh. Nó nghĩa là **mỗi đồng tiêu ra tạo được ít hơn một đồng giá trị công việc** theo kế hoạch (VD: CPI = 0,8 ➔ tiêu 1 đồng chỉ làm được 0,8 đồng giá trị). Lỗ hay lãi là chuyện của Business Case.
- **Mẹo nhớ:**
	- **C** (Cost) đi với **AC** (tiền đã tiêu) ➔ hỏi về **chi phí / hiệu quả tiêu tiền** thì dùng CV, CPI.
	- **S** (Schedule) đi với **PV** (kế hoạch) ➔ hỏi về **tiến độ / "as originally planned"** thì dùng SV, SPI.
	- **Variance (V)** dùng phép **trừ** ➔ kết quả là **tiền**; **Index (I)** dùng phép **chia** ➔ kết quả là **tỷ lệ**.
	- Kết quả **âm** (hoặc **< 1**) luôn là **xấu**.

##### Dự báo (Forecasting) *(Kiến thức PMP chung)*

| Công thức | Ý nghĩa |
|---|---|
| **EAC = BAC / CPI** | *Estimate at Completion*: dự báo tổng chi phí khi hoàn thành (nếu hiệu suất chi phí giữ nguyên) |
| **ETC = EAC − AC** | *Estimate to Complete*: cần **thêm** bao nhiêu tiền để làm xong phần còn lại |
| **VAC = BAC − EAC** | *Variance at Completion*: cuối dự án sẽ dư (+) hay thiếu (−) bao nhiêu so với ngân sách |

- ETC / EAC trả lời câu hỏi về **tương lai** (*"còn cần bao nhiêu tiền?"*), **không** trả lời câu hỏi *"hiện tại có đúng kế hoạch không?"*.

##### Câu hỏi nào ➔ chỉ số nào?

| Đề hỏi / lo ngại | Chỉ số cần xem |
|---|---|
| *"Behind schedule?"*, *"delivered as originally planned?"* | **SV, SPI** |
| *"Over budget?"*, *"cost efficiency?"* | **CV, CPI** |
| *"How much more money is needed?"* | **ETC** |
| *"What will the total cost be?"* | **EAC** |
| *"Will we finish within budget?"* | **VAC** |
| *"How much work has actually been accomplished?"* | **EV** |

---

## **Additional**

### **Điều kiện phụ thuộc**

> *WBS, CPM, Resource Allocation* (Phải có khối lượng công việc, nguồn lực và tiến độ thì mới tính toán được ngân sách phân bổ theo thời gian).

### Ví dụ

#### Tháp cộng dồn "Bottom-Up"

1. Activity Cost Estimates (Chi phí ước tính các Hoạt động)
  - *Ví dụ ở Nhạc hội:*
    - Act 1: Thuê 2 loa công suất lớn = 2 triệu VNĐ.
    - Act 2: Mua 10 cuộn dây cáp điện = 500k VNĐ.
2. Contingency Reserve cho từng Hoạt động / Gói việc
  - *Ví dụ ở Nhạc hội:* Giá dây điện có thể biến động tăng 10%, hoặc trời mưa nhỏ sát giờ diễn cần mua thêm bạt phủ loa. PM tính toán dự phòng thêm **200k VNĐ** cho gói việc này.
3. Work Package Cost Estimates (Chi phí Gói công việc)
  * *Ví dụ:* Gói việc *"Hệ thống Âm thanh hoàn thiện"* = 2.5 triệu + 200k (Contingency) = **2.7 triệu VNĐ**.
4. Tài khoản kiểm soát (Control Accounts)
  - *Ví dụ:* Control Account *"Phân khu Sân khấu & Kỹ thuật"* (gom cả Âm thanh, Ánh sáng và Dựng khung thép) = **10 triệu VNĐ**.
5. Project Budget
  - *Ví dụ thực tế:* Nếu Thầy Bí thư (Sponsor) duyệt Cost Baseline cho Nhạc hội là **15 triệu VNĐ** và giữ riêng **2 triệu VNĐ** Management Reserve (phòng trường hợp Trạm biến áp toàn trường bị nổ):
    - **Cost Baseline của PM:** Đúng **15 triệu VNĐ** (dùng để chạy Earned Value Management).
    - **Project Budget:** **17 triệu VNĐ**.

#### S-Curve

Dự án Đại nhạc hội với ngân sách 50 triệu VNĐ, quá trình tiêu tiền trong 6 tuần của bạn sẽ diễn ra như sau:

- **Tuần 1 - 2 (Khởi động - Chậm):** Bạn chỉ tốn một chút tiền trà nước để họp ý tưởng và in một vài giấy tờ xin phép nhà trường (Chi phí: 5 triệu).
- **Tuần 3 - 4 (Thực thi - Tăng tốc mạnh):** Bạn phải đồng loạt đặt cọc catse cho Ca sĩ VIP, thanh toán hợp đồng thuê loa đài, sân khấu và in ấn băng rôn. Đây là lúc tiền vơi đi nhanh nhất (Chi phí cộng dồn vọt lên 35 triệu).
- **Tuần 5 - 6 (Đóng dự án - Chậm dần):** Sự kiện diễn ra, bạn chỉ chi nốt số tiền lặt vặt cho nước uống tình nguyện viên và dọn dẹp hậu trường. Đường chi phí đi ngang và chạm mốc 50 triệu.

```mermaid
xychart-beta
    title "Đồ thị S-Curve: Ngân sách Nhạc hội Chào Tân Sinh viên"
    x-axis "Thời gian (Tuần)" ["Tuần 1", "Tuần 2", "Tuần 3", "Tuần 4", "Tuần 5", "Tuần 6"]
    y-axis "Chi phí tích lũy (Triệu VNĐ)" 0 --> 50
    line "Đường Kế hoạch (PV)" [2, 5, 15, 35, 45, 50]
    bar "Chi phí phát sinh từng tuần" [2, 3, 10, 20, 10, 5]

```

#### (!) Bẫy: "Tiêu đúng ngân sách" ≠ "Đúng tiến độ"

*Ví dụ ở Nhạc hội, cuối Tuần 4*

| Chỉ số | Giá trị | Ý nghĩa |
|---|---|---|
| **PV** | 35 triệu | Đến tuần 4 lẽ ra phải làm xong khối lượng trị giá 35 triệu |
| **EV** | 25 triệu | Thực tế mới làm xong khối lượng trị giá 25 triệu |
| **AC** | 25 triệu | Đã tiêu 25 triệu |
| **CPI = 25 / 25** | **1,0** ✅ | Chi phí "hoàn hảo": làm được bao nhiêu thì tiêu đúng bấy nhiêu |
| **SV = 25 − 35** | **−10 triệu** ❌ | **Chậm tiến độ** khối lượng trị giá 10 triệu (SPI = 0,71) |

➔ CPI đẹp **không** chứng minh được dự án đúng tiến độ. Khi stakeholder lo **"behind schedule"** dù **"costs are in line with the budget"**, PM phải xem **SV / SPI**, không phải CPI.
