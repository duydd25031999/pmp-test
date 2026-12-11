# **Risk Appetite & Thresholds (Khẩu vị rủi ro & Ngưỡng chấp nhận):** Mức độ rủi ro mà tổ chức sẵn sàng chấp nhận để theo đuổi mục tiêu.

## **Main Knowledge**

### 1. Ba khái niệm, ba cấp độ

Ba khái niệm này hay bị dùng lẫn lộn, nhưng mỗi cái nằm ở một cấp độ khác nhau:

| | **Risk Appetite** (Khẩu vị rủi ro) | **Risk Tolerance** (Khả năng chịu đựng) | **Risk Threshold** (Ngưỡng rủi ro) |
|---|---|---|---|
| **Cấp độ** | **Chiến lược** (lãnh đạo, tổ chức) | **Chiến thuật** (chương trình, dự án) | **Vận hành** (hằng ngày) |
| **Trả lời câu hỏi** | "Tổ chức **sẵn sàng** chấp nhận bao nhiêu bất định để đạt mục tiêu?" | "Độ lệch **bao nhiêu** quanh mục tiêu thì vẫn chịu được?" | "Đến **con số nào** thì phải hành động hoặc báo cáo?" |
| **Dạng** | Định tính, chủ quan | Khoảng đo được | **Con số cụ thể** |
| **Ai đặt** | Ban lãnh đạo, dựa trên văn hóa doanh nghiệp | Sponsor, PMO, PM | PM cùng stakeholder |
| **Ví dụ** | "Ta chấp nhận thử nghiệm công nghệ mới để dẫn đầu thị trường, nhưng **không** chấp nhận rủi ro về an toàn dữ liệu" | "Ngân sách được phép lệch **±10%**" | "Chi phí vượt **8%** → báo Sponsor trong 24 giờ" |

**Cách nhớ bằng ví dụ đi xe máy:**
- **Appetite:** "Tôi là người lái **an toàn**, không thích mạo hiểm."
- **Tolerance:** "Tôi chấp nhận chạy **trong khoảng 40–60 km/h**."
- **Threshold:** "Kim đồng hồ chạm **60 km/h** thì tôi **phải** nhả ga."

### 2. Vì sao Threshold quan trọng nhất với PM?

- Appetite là câu nói chung chung của lãnh đạo. Team kỹ thuật **không thể ra quyết định hằng ngày** dựa trên câu "chúng ta thận trọng".
- Nhiệm vụ của PM là **chuyển Appetite (định tính) thành Threshold (con số)** để ai cũng biết **khi nào phải hành động**.
- **Vượt ngưỡng = kích hoạt hành động** đã thống nhất: báo cáo, leo thang, dùng dự phòng, hoặc lập Change Request.

```
Appetite (lãnh đạo nói)  ➔  Tolerance (khoảng chấp nhận)  ➔  Threshold (con số kích hoạt)  ➔  Hành động khi chạm ngưỡng
"Không chấp nhận trễ          "Trễ tối đa 5 ngày"              "Trễ 3 ngày ở mốc kiểm thử"      "Báo Sponsor, đề xuất
 hạn cơ quan quản lý"                                                                              phương án bù"
```

### 3. Thiết lập ngưỡng như thế nào cho đúng?

1. **Bắt đầu từ Appetite của tổ chức** và các yêu cầu bắt buộc (pháp luật, hợp đồng).
2. **Chọn KPI đo được** cho các mục tiêu quan trọng: chi phí, tiến độ, chất lượng, tuân thủ.
3. **Đặt giới hạn chấp nhận được** cho từng KPI, sao cho **cảnh báo trước khi** đến điểm không thể cứu.
4. **Quy định hành động** khi chạm ngưỡng: ai được báo, trong bao lâu, ai quyết định.
5. **Ghi vào Risk Management Plan / Governance Plan** và thống nhất với stakeholder.

- **Ngưỡng phải thực tế.** Ngưỡng quá chặt thì báo động liên tục, mọi người bỏ qua. Ngưỡng quá lỏng thì khi báo động đã muộn.
- **Ngưỡng dùng để báo trước, không phải để xem lại sau.** Đo hiệu suất **sau khi** đã vượt ngưỡng (ví dụ dùng EVM để "theo dõi kết quả sau khi vượt") là quá muộn.
- **Với yêu cầu tuân thủ,** appetite gần như **bằng 0**: ngưỡng phải đặt sao cho dự án **không bao giờ** đi tới chỗ vi phạm.

### 4. Nguyên nhân thất bại hay gặp

- Thất bại trong quản lý rủi ro ít khi do không nhận diện được nguy hiểm, mà thường do **không phân định rõ** Appetite, Tolerance và Threshold:
  - Lãnh đạo nói "thận trọng" nhưng không ai biết "thận trọng" là bao nhiêu.
  - Có số liệu vượt nhưng không có quy định phải báo ai.
  - Mỗi bên hiểu một ngưỡng khác nhau.

## **Bài học từ đề thi**

> **LMS Business Q20:** *Dự án app y tế phải tuân thủ quy định nghiêm ngặt và hạn ra mắt do cơ quan quản lý đặt. PM biết ngưỡng quản trị là cần thiết; nếu ngưỡng không thực tế thì có thể bị phạt và mất uy tín.*

- **Đáp án đúng:** *Xác định các KPI và đặt giới hạn chấp nhận được đáp ứng yêu cầu tuân thủ.* Biến "ngưỡng" thành **con số đo được** gắn với **tuân thủ**.
- **Sai:**
  - *"Dùng EVM để theo dõi kết quả sau khi đã vượt ngưỡng"*: ngưỡng là để **báo trước**; chờ vượt rồi mới theo dõi thì đã bị phạt.
  - *"Tham chiếu khẩu vị rủi ro của tổ chức và ghi vào kế hoạch quản lý rủi ro"*: chỉ dừng ở Appetite, chưa chuyển thành con số.
  - *"Mời stakeholder xem các giới hạn mà không gắn với chỉ số đo được"*: giới hạn không đo được thì không dùng được.

> **LMS Business Q43:** *Chênh lệch chi phí và tiến độ vượt ngưỡng leo thang trong kế hoạch quản trị, do giá vật liệu tăng và giấy phép bị chậm.*

- **Vượt ngưỡng nghĩa là đã ra ngoài quyền tự xử lý của PM** → phải đi kênh chính thức: **Change Request** để điều chỉnh baseline, quyết định ở cấp có thẩm quyền. Tự sửa kế hoạch rồi báo cáo thường xuyên là sai.

## **Additional**

### **Điều kiện phụ thuộc**

> [Risk (Rủi ro)](./pmp_risk.md)

Xem thêm: [Qualitative Risk Analysis](./pmp_qualitative-risk.md) (dùng ngưỡng để phân vùng đỏ/vàng/xanh), [Compliance](./pmp_compliance.md) (appetite về tuân thủ gần như bằng 0), [Stewardship & Governance](./pmp_stewardship.md) (đường leo thang).

### **Ví dụ: "Đại nhạc hội Chào tân sinh viên"**

| | Nội dung |
|---|---|
| **Appetite** (Thầy Bí thư Đoàn) | "Có thể thử hình thức mới để thu hút sinh viên, nhưng **tuyệt đối không** để xảy ra mất an toàn." |
| **Tolerance** (BTC thống nhất) | Ngân sách lệch tối đa ±10% (18–22 triệu). Số người tham dự tối thiểu 700. |
| **Threshold** (PM đặt) | (1) Chi vượt **1,5 triệu** so với kế hoạch tuần → báo Thầy Bí thư. (2) 7 ngày trước đêm diễn, đăng ký **< 500** → kích hoạt chiến dịch truyền thông bổ sung. (3) Số người trong khu vực sân khấu **> 1.200** → đóng cổng, phân luồng. |

➔ Ngưỡng (3) liên quan an toàn, nên được đặt **chặt hơn hẳn**: an toàn nằm ngoài "khẩu vị" của tổ chức.

### **Lỗi thường gặp**

| Sai | Đúng |
|---|---|
| Dùng Appetite, Tolerance, Threshold như nhau | Phân biệt rõ ba cấp: chiến lược, chiến thuật, vận hành |
| Ngưỡng là câu chữ ("vượt nhiều thì báo") | Ngưỡng là **con số** ("vượt 8% thì báo") |
| Đặt ngưỡng rồi không quy định hành động | Mỗi ngưỡng đi kèm: báo ai, trong bao lâu, ai quyết |
| Đo lại sau khi đã vượt ngưỡng | Ngưỡng dùng để **cảnh báo sớm** |

### **Câu hỏi để bạn tự ôn**

1. Phân biệt Appetite, Tolerance và Threshold bằng một ví dụ trong cuộc sống của bạn.
2. Vì sao PM phải chuyển Appetite thành Threshold?
3. Một ngưỡng được đặt quá chặt sẽ gây ra vấn đề gì? Quá lỏng thì sao?
4. Khi chi phí vượt ngưỡng leo thang, PM có được tự điều chỉnh baseline không?
