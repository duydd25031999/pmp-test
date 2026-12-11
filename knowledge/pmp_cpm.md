# **Critical Path Method - CPM (Phương pháp Đường găng): Áp dụng lên WBS để tìm ra chuỗi công việc quyết định toàn bộ Thời gian (Time) dự án.**

## **Main Knowledge**

### 1. Đường găng (Critical Path) là gì?

- Là chuỗi hoạt động nối tiếp nhau có **tổng thời gian dài nhất** từ lúc bắt đầu đến khi kết thúc dự án.
- Nghe có vẻ ngược, nhưng chính chuỗi **dài nhất** này lại quyết định **thời gian ngắn nhất** có thể để hoàn thành dự án. Vì các việc khác có thể làm song song, còn chuỗi dài nhất thì không rút ngắn được nếu không tác động vào nó.

> Ví dụ đời thường: nấu bữa tối gồm nấu cơm (30 phút), luộc rau (10 phút), kho thịt (45 phút). Ba việc làm song song được, nên bữa tối xong sau **45 phút**, do món kho thịt quyết định. Kho thịt chính là "đường găng".

### 2. Từ WBS đến Đường găng

WBS cho biết dự án **làm ra cái gì** (WHAT). Muốn biết **khi nào** xong (WHEN), phải đi qua các bước:

```
[1. WBS → Work Packages] ➔ [2. Phân rã thành Activities] ➔ [3. Sắp thứ tự phụ thuộc] ➔ [4. Ước lượng thời gian]
                                                                                              │
                     [6. Forward & Backward Pass → tìm Đường găng] ◄── [5. Vẽ sơ đồ mạng] ◄──┘
```

### 3. Thông tin của một Activity

| Thuộc tính | Ý nghĩa | Ví dụ (Nhạc hội) |
|---|---|---|
| **Activity ID** | Mã duy nhất, không nhầm với việc khác | C |
| **Tên hoạt động** | **Động từ + Danh từ**, đọc là biết phải làm gì | "Dựng khung sân khấu" |
| **Duration** | Thời gian cần để làm xong, đã tính theo nguồn lực | 4 ngày |
| **Người thực hiện & chịu trách nhiệm** | Ai làm (R), ai chịu trách nhiệm cuối cùng (A) theo ma trận RACI | Đội thi công (R), Trưởng ban Hậu cần (A) |
| **Vật tư, thiết bị** | Cần gì để bắt tay vào làm | Khung thép, giàn giáo |
| **Predecessors / Successors** | Việc nào phải xong **trước**, việc này mở đường cho việc nào **sau** | Sau A (thuê mặt bằng), trước E (tổng duyệt) |
| **Ràng buộc & Giả định** | Giới hạn không đổi được, và điều được coi là đúng khi lập kế hoạch | Xe chở thép chỉ được vào trường 7h–11h; giả định trời nắng |

- Chi tiết về ma trận RACI xem [Stakeholder](./pmp_stakeholder.md) (mục Ma trận RACI) và [Organizational Structure](./pmp_organizational_structure.md).

### 4. Bốn mốc thời gian của mỗi Activity

| Ký hiệu | Tên | Ý nghĩa | Công thức |
|---|---|---|---|
| **ES** | Early Start | Sớm nhất có thể **bắt đầu** | Lấy từ EF của việc trước |
| **EF** | Early Finish | Sớm nhất có thể **xong** | `EF = ES + Duration` |
| **LF** | Late Finish | Muộn nhất phải **xong** để không trễ dự án | Lấy từ LS của việc sau |
| **LS** | Late Start | Muộn nhất phải **bắt đầu** | `LS = LF − Duration` |

### 5. Cách tính: Forward Pass và Backward Pass

#### 5.1. Forward Pass (quét xuôi): tìm ES, EF

- Đi từ **việc đầu tiên đến việc cuối cùng**.
- Việc đầu tiên: **ES = 0** (hoặc ngày 1, tùy quy ước). `EF = ES + Duration`.
- **Điểm hội tụ (nhiều việc cùng đổ vào một việc):** **ES = MAX(EF các việc trước)**.
  - *Lý do:* không thể bắt đầu khi vẫn còn một việc điều kiện chưa xong.
- **EF của việc cuối cùng** = thời gian hoàn thành dự án.

#### 5.2. Backward Pass (quét ngược): tìm LF, LS

- Đi **ngược từ việc cuối cùng về đầu**.
- Việc cuối cùng: **LF = ngày kết thúc dự án** (EF tìm được ở Forward Pass). `LS = LF − Duration`.
- **Điểm tách (một việc mở đường cho nhiều việc):** **LF = MIN(LS các việc sau)**.
  - *Lý do:* nếu xong muộn hơn LS nhỏ nhất, ít nhất một việc phía sau sẽ phải bắt đầu trễ.

#### 5.3. Tính Float (thời gian dự phòng)

```
Total Float = LS − ES = LF − EF
```

### 6. Float / Slack: "khoảng thở" của công việc

| Loại | Ý nghĩa | Ví dụ |
|---|---|---|
| **Total Float** | Trễ tối đa bao lâu mà **không làm trễ ngày kết thúc dự án** | In băng rôn có Total Float 1 ngày: nhà in giao chậm 1 ngày, đêm nhạc vẫn đúng hẹn |
| **Free Float** | Trễ tối đa bao lâu mà **không làm trễ việc ngay sau nó** | Khảo sát sảnh có Free Float 1 ngày: khảo sát muộn 1 ngày, đội thiết kế vẫn bắt đầu vẽ đúng lịch |

- **Float = 0** → việc nằm trên **đường găng**. **Trễ 1 ngày ở việc găng = dự án trễ 1 ngày** (nguyên lý 1:1).
- **Float > 0** → còn "đệm", trễ trong phạm vi float thì dự án chưa bị ảnh hưởng.

### 7. Đường găng dùng để làm gì?

#### 7.1. Biết chỗ cần giám sát kỹ nhất

- Dự án có hàng trăm việc. PM không thể theo dõi mọi việc như nhau. Đường găng chỉ ra **nhóm việc không có dự phòng**, nơi PM phải để mắt nhiều nhất.
- Ví dụ: "Dựng khung sân khấu" (găng) thì PM theo sát từng giờ; "Treo băng rôn" (float 1 ngày) thì trễ vài giờ cũng không sao.

#### 7.2. Khi một việc có nguy cơ trễ: đánh giá trước khi hành động

> Khi nghe tin một việc bị trễ (nhà cung cấp giao chậm, thành viên nghỉ đột xuất), việc **đầu tiên** là **đánh giá ảnh hưởng lên tiến độ**: việc đó có nằm trên đường găng không? Còn float bao nhiêu? Ảnh hưởng tới những việc nào phía sau?

| Kết quả đánh giá | Hành động tiếp theo |
|---|---|
| Việc trễ **nằm trong float** | Theo dõi; có thể không cần báo động rộng |
| Việc trễ **vượt float** hoặc **nằm trên đường găng** | Tìm phương án: sắp lại thứ tự, Crashing, Fast-tracking; báo stakeholder kèm phân tích |
| Không thể bù trong baseline | Lập **Change Request** (xem [ICC](./pmp_icc.md)) |

- **Sai thứ tự hay gặp:** thông báo ngay cho tất cả stakeholder, hoặc điều chỉnh lịch ngay, **khi chưa biết** việc trễ có ảnh hưởng dự án hay không.

#### 7.3. Nén tiến độ: chỉ nén việc trên đường găng

> ⚠️ **Quy tắc vàng:** Muốn rút ngắn dự án, **phải nén việc nằm trên đường găng**. Bỏ thêm tiền, người vào việc không găng thì ngày kết thúc **không đổi**, chỉ tốn tiền.

| Kỹ thuật | Cách làm | Cái giá phải trả | Ví dụ |
|---|---|---|---|
| **Crashing** | Thêm người, thêm tiền, tăng ca cho việc găng | **Tăng chi phí** | Thuê thêm 2 thợ để dựng sân khấu 4 ngày còn 3 ngày |
| **Fast-tracking** | Cho các việc găng vốn làm tuần tự được **chạy gối đầu/song song** | **Tăng rủi ro, có thể phải làm lại** | Vừa dựng xong chân đế đã căng bạt; nếu khung phía trên phải chỉnh, bạt có thể rách |

### 8. Nhiều đường găng cùng lúc (Multiple Critical Paths)

- Bình thường dự án có 1 đường găng. Nhưng trong dự án phức tạp (hoặc sau khi nén tiến độ), có thể có **2 hay nhiều đường găng song song**. Điều này rất nguy hiểm:

1. **Rủi ro trễ nhân lên:** Với 1 đường găng, chỉ cần chuỗi đó đúng hạn. Với 2 đường găng, **cả hai** phải đúng hạn. Mỗi chuỗi có 80% khả năng đúng hạn thì cả hai cùng đúng hạn chỉ còn khoảng 0,8 × 0,8 = **64%**.
2. **Không thể "mượn" người:** Với 1 đường găng, PM có thể rút người từ chuỗi không găng (còn float) sang hỗ trợ. Với nhiều đường găng, **chuỗi nào cũng không có float**, rút người bên này thì bên kia trễ.

**PM nên làm gì?**
- **Không nén ồ ạt:** nén quá tay sẽ biến các chuỗi phụ thành đường găng mới.
- **Tạo lại float** cho đường găng ít quan trọng hơn (thêm nguồn lực, đổi thứ tự) để quay về 1 đường găng.
- **Theo dõi chuỗi gần găng (near-critical path):** chuỗi có float rất nhỏ (ví dụ 1 ngày) dễ thành đường găng chỉ sau một sự cố nhỏ.

### 9. Critical Path Drag (DRAG)

- **DRAG** của một việc găng = **số ngày dự án thật sự ngắn đi được** nếu rút ngắn việc đó, **trước khi một chuỗi khác trở thành đường găng**.
- **Cách tính đơn giản:** DRAG = MIN(Duration của việc găng, Total Float của chuỗi song song với nó).
- **Ý nghĩa:** cho PM biết **nên chi tiền nén đến đâu thì dừng**. Nén quá DRAG là phí tiền, vì dự án không ngắn thêm.
- Xem ví dụ tính DRAG ở cuối file.

## **Additional**

### **Điều kiện phụ thuộc**

> [WBS](./pmp_wbs.md), [Resource Allocation](./pmp_resource.md) (cần danh sách công việc và nguồn lực để ước lượng thời gian và tìm đường găng)

Xem thêm: [Cost Baseline](./pmp_cost-baseline.md), [Integrated Change Control](./pmp_icc.md) (khi trễ không bù được trong baseline), [Contingency Plan & Fallback Plan](./pmp_contingency_fallback.md).

### **Ví dụ tính đường găng: "Đại nhạc hội Chào tân sinh viên"**

#### 1. Từ WBS đến Activities

| WBS (Work Package) | Activity | Duration | Phụ thuộc |
|---|---|---|---|
| 1.1.1 Mặt bằng & khung sân khấu | **A.** Khảo sát & thuê mặt bằng | 2 ngày | Không |
| 2.1.1 Băng rôn & quảng bá | **B.** Thiết kế & in băng rôn | 3 ngày | Không (song song với A) |
| 1.1.1 Mặt bằng & khung sân khấu | **C.** Dựng khung sân khấu | 4 ngày | Sau A |
| 2.1.1 Băng rôn & quảng bá | **D.** Treo băng rôn quanh trường | 2 ngày | Sau B |
| 3.1.1 Tổng duyệt | **E.** Tổng duyệt chương trình | 1 ngày | Sau **cả C và D** |

```
        ┌── A (2) ──► C (4) ──┐
Bắt đầu ┤                     ├──► E (1) ──► Kết thúc
        └── B (3) ──► D (2) ──┘
```

#### 2. Forward Pass (ES, EF)

- **A:** ES = 0, EF = 0 + 2 = **2**
- **B:** ES = 0, EF = 0 + 3 = **3**
- **C:** sau A → ES = 2, EF = 2 + 4 = **6**
- **D:** sau B → ES = 3, EF = 3 + 2 = **5**
- **E (hội tụ C và D):** ES = MAX(6, 5) = **6**, EF = 6 + 1 = **7**

→ Dự án kết thúc ngày **7**.

#### 3. Backward Pass (LF, LS)

- **E:** LF = 7, LS = 7 − 1 = **6**
- **C:** trước E → LF = 6, LS = 6 − 4 = **2**
- **D:** trước E → LF = 6, LS = 6 − 2 = **4**
- **A:** trước C → LF = 2, LS = 2 − 2 = **0**
- **B:** trước D → LF = 4, LS = 4 − 3 = **1**

#### 4. Bảng tổng hợp

| Activity | Duration | ES | EF | LS | LF | Total Float | Trạng thái |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **A** Thuê mặt bằng | 2 | 0 | 2 | 0 | 2 | **0** | **Găng** |
| **B** Thiết kế & in | 3 | 0 | 3 | 1 | 4 | **1** | Không găng |
| **C** Dựng sân khấu | 4 | 2 | 6 | 2 | 6 | **0** | **Găng** |
| **D** Treo băng rôn | 2 | 3 | 5 | 4 | 6 | **1** | Không găng |
| **E** Tổng duyệt | 1 | 6 | 7 | 6 | 7 | **0** | **Găng** |

- **Đường găng:** **A → C → E**, dự án ngắn nhất **7 ngày**.
- **Chuỗi B → D** có float 1 ngày: nhà in giao trễ 1 ngày thì dự án vẫn xong ngày 7.

#### 5. Tình huống: nhà in báo giao trễ 2 ngày (việc B)

1. **Đánh giá:** B có float 1 ngày, trễ 2 ngày → vượt float 1 ngày → dự án sẽ trễ **1 ngày** (EF của D thành 7, E bắt đầu ngày 7, xong ngày 8).
2. **Phương án:** Đổi nhà in khác giao kịp (tốn thêm 500 nghìn); hoặc treo băng rôn song song với tổng duyệt (Fast-tracking D và E, rủi ro thấp vì hai việc không phụ thuộc kỹ thuật).
3. **Báo cáo:** PM báo Thầy Bí thư **kèm phân tích và khuyến nghị**, không chỉ báo "nhà in trễ".

#### 6. Ví dụ DRAG

- Việc **C** (găng, 4 ngày) chạy song song với chuỗi **B → D** có float 1 ngày.
- **DRAG của C = MIN(4, 1) = 1 ngày.**
- Nghĩa là: thuê thêm thợ để rút C từ 4 xuống 3 ngày → dự án ngắn đi 1 ngày (còn 6 ngày). Nhưng rút C xuống 2 ngày thì dự án **vẫn 6 ngày**, vì lúc đó chuỗi B → D (3 + 2 = 5 ngày, cộng E = 6) trở thành đường găng. Chi tiền nén ngày thứ hai là **lãng phí**.

### **Câu hỏi để bạn tự ôn**

1. Vì sao chuỗi việc **dài nhất** lại quyết định thời gian **ngắn nhất** của dự án?
2. Ở điểm hội tụ, ES được tính bằng MAX hay MIN của các EF trước? Vì sao?
3. Total Float và Free Float khác nhau thế nào?
4. Một việc không găng bị trễ. Dự án có chắc chắn bị trễ không? PM nên làm gì đầu tiên?
5. Crashing và Fast-tracking đánh đổi cái gì?
6. Vì sao có hai đường găng song song lại nguy hiểm hơn một đường găng?
7. Trong ví dụ trên, nếu D bị trễ 1 ngày thì dự án có trễ không?

### **Bài học từ đề thi**

> **LMS Business Q14:** *Sắp tới hạn chót quan trọng, một thành viên chuyên môn đặc biệt sẽ vắng 2 tuần, chỉ còn 3 ngày làm việc. Agile PM nên làm gì đầu tiên?*

- **Đáp án đúng:** *Xác định các công việc quan trọng và các phụ thuộc có thể bị ảnh hưởng.*
- **Sai:** *"Điều chỉnh kế hoạch và tiến độ"* (chưa phân tích thì chưa biết chỉnh gì, và mặc định phải lùi hạn); *"Đưa người thay thế vào"*, *"Bảo người đó làm nhanh nhất có thể"* (hành động khi chưa biết việc nào quan trọng).

> **LMS Business Q21:** *Nhà cung cấp hoãn bản nâng cấp, việc cài hệ điều hành bị chậm, có thể ảnh hưởng các hoạt động sau.*

- **Đáp án đúng:** *Đánh giá việc chậm ảnh hưởng thế nào đến tiến độ và sản phẩm bàn giao.*
- **Sai:** *"Thông báo ngay cho tất cả stakeholder"*: chưa có thông tin để báo; nếu việc chậm nằm trong float thì báo động là thừa.
- **Mẹo:** với câu hỏi *first*, đáp án **"đánh giá / xác định ảnh hưởng"** thường đứng trước **"thông báo / điều chỉnh / thay thế"**.