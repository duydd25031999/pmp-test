# **Risk Response - Threats / Negative (Đối phó rủi ro tiêu cực):** 5 chiến lược: Escalate (Leo thang), Avoid (Né tránh), Mitigate (Giảm thiểu), Transfer (Chuyển giao), Accept (Chấp nhận).

## **Main Knowledge**

### 1. Threat là gì?

- **Threat (mối đe dọa)** là rủi ro **tiêu cực**: nếu xảy ra, nó làm dự án **tệ đi** (trễ hơn, tốn hơn, chất lượng kém hơn).
- Threat **chưa xảy ra** và **chưa chắc xảy ra**. Nếu đã xảy ra thì nó là **issue** (vấn đề), xử lý bằng Issue Log, không phải bằng chiến lược ứng phó rủi ro.
- Mỗi threat được đánh giá bằng **xác suất (P)** và **tác động (I)**. Các chiến lược ứng phó đều nhắm vào một hoặc cả hai yếu tố này, hoặc vào **người chịu hậu quả**.

```
                  Giảm P ──────────┐
                                   ├── Mitigate
Threat = P × I    Giảm I ──────────┘
                  P về 0 ───────────── Avoid
                  Đổi người chịu I ─── Transfer
                  Đổi người sở hữu ─── Escalate
                  Không đổi gì ─────── Accept
```

### 2. Năm chiến lược ứng phó Threat

#### 2.1. Escalate (Leo thang)

- **Ý nghĩa:** chuyển **quyền sở hữu** rủi ro lên cấp cao hơn (Sponsor, PMO, Portfolio) khi rủi ro **nằm ngoài phạm vi dự án** hoặc cách xử lý **vượt quá thẩm quyền của PM**.
- **Sau khi leo thang được chấp nhận,** người ở cấp cao chịu trách nhiệm. Dự án ghi nhận vào Risk Register để theo dõi, nhưng PM không còn là người xử lý chính.
- **Leo thang không phải đẩy trách nhiệm.** PM vẫn mang theo thông tin: rủi ro là gì, ảnh hưởng thế nào, đề xuất ra sao, để cấp trên quyết định nhanh.
- **Ví dụ:** Phòng IT toàn trường có kế hoạch nâng cấp mạng đúng tuần khai trương app căng-tin. PM không có quyền đổi lịch của phòng IT → leo thang lên Ban Giám hiệu (Sponsor).

#### 2.2. Avoid (Né tránh)

- **Ý nghĩa:** thay đổi kế hoạch để **loại bỏ hoàn toàn nguyên nhân** gây rủi ro, đưa **xác suất về 0**.
- **Cách làm:** đổi nhà cung cấp, bỏ phần phạm vi nguy hiểm, đổi công nghệ, kéo dài thời gian, làm rõ yêu cầu, tăng nguồn lực.
- **Phù hợp:** rủi ro rất nghiêm trọng, thường được làm **sớm** trong dự án vì lúc đó đổi kế hoạch còn rẻ.
- **Ví dụ:** Rủi ro mưa làm hỏng đêm nhạc ngoài trời → chuyển địa điểm vào nhà thi đấu.

#### 2.3. Mitigate (Giảm thiểu)

- **Ý nghĩa:** hành động **sớm** để **giảm xác suất và/hoặc giảm tác động** xuống mức chấp nhận được (dưới ngưỡng rủi ro).
- **Cách làm:** đào tạo team, kiểm thử nhiều hơn, làm mẫu thử (prototype), chọn nhà cung cấp ổn định hơn, thêm thiết bị dự phòng.
- **Lưu ý:** giảm thiểu **không làm rủi ro biến mất**. Phần còn lại gọi là **rủi ro dư (residual risk)**.
- **Ví dụ:** Rủi ro mất điện → thuê máy phát dự phòng (giảm tác động), kiểm tra hệ thống điện trước 1 tuần (giảm xác suất).

#### 2.4. Transfer (Chuyển giao)

- **Ý nghĩa:** chuyển **hậu quả tài chính** và trách nhiệm xử lý cho **bên thứ ba**.
- **Cách làm:** mua **bảo hiểm**, **bảo lãnh thực hiện**, hợp đồng **Fixed Price** (nhà thầu chịu rủi ro vượt chi phí), điều khoản **bồi hoàn**.
- **Bẫy hay gặp:** Transfer **không làm rủi ro biến mất**. Rủi ro vẫn có thể xảy ra, chỉ là người khác trả tiền. Với rủi ro **tuân thủ pháp luật** hoặc **uy tín**, Transfer không bao giờ đủ, vì trách nhiệm trước cơ quan quản lý vẫn thuộc về tổ chức mình (xem [Compliance](./pmp_compliance.md) mục 8).
- **Thường tốn tiền:** phải trả phí bảo hiểm, hoặc chấp nhận giá hợp đồng cao hơn.
- **Ví dụ:** Mua bảo hiểm thiết bị cho dàn âm thanh thuê.

#### 2.5. Accept (Chấp nhận)

- **Ý nghĩa:** thừa nhận rủi ro tồn tại nhưng **không hành động trước**. Phù hợp khi rủi ro nhỏ, hoặc chi phí xử lý lớn hơn thiệt hại có thể xảy ra, hoặc không có cách nào khác.
- **Hai dạng:**
  - **Chấp nhận chủ động (Active):** trích **Contingency Reserve** (tiền, thời gian) và có thể lập sẵn **Contingency Plan** để dùng khi rủi ro xảy ra.
  - **Chấp nhận thụ động (Passive):** chỉ ghi nhận, theo dõi định kỳ (watch list). Nếu xảy ra thì xử lý bằng **Workaround**.
- **Ví dụ:** Rủi ro 1–2 tình nguyện viên nghỉ đột xuất → chấp nhận chủ động: giữ danh sách 5 tình nguyện viên dự bị.

### 3. Sau khi chọn chiến lược: những thứ đi kèm

| Khái niệm | Ý nghĩa | Ví dụ |
|---|---|---|
| **Risk Owner** | **Một người** chịu trách nhiệm theo dõi rủi ro và thực hiện ứng phó | Trưởng ban Kỹ thuật phụ trách rủi ro mất điện |
| **Residual Risk (Rủi ro dư)** | Phần rủi ro **còn lại** sau khi đã ứng phó | Có máy phát rồi nhưng vẫn mất 2 phút để chuyển nguồn |
| **Secondary Risk (Rủi ro thứ cấp)** | Rủi ro **mới sinh ra do chính hành động ứng phó** | Máy phát gây ồn, ảnh hưởng chất lượng âm thanh |
| **Trigger** | Dấu hiệu cho biết rủi ro sắp/đang xảy ra | Điện áp dao động trong buổi tổng duyệt |

- Tất cả được ghi vào **Risk Register**. Hành động ứng phó cần tiền hoặc thời gian thì được đưa vào **kế hoạch và ngân sách** (có thể cần Change Request nếu đụng baseline).

### 4. Đối chiếu với chiến lược cho Opportunity

| Threat (tiêu cực) | Opportunity (tích cực) | Điểm chung |
|---|---|---|
| **Escalate** | **Escalate** | Chuyển lên cấp cao hơn khi vượt thẩm quyền PM |
| **Avoid** (P về 0) | **Exploit** (P lên 100%) | Hành động mạnh nhất, loại bỏ hoàn toàn sự bất định |
| **Mitigate** (giảm P, I) | **Enhance** (tăng P, I) | Tác động vào xác suất và tác động |
| **Transfer** (chuyển hậu quả) | **Share** (chia lợi ích) | Có bên thứ ba tham gia |
| **Accept** | **Accept** | Không hành động trước |

Xem chi tiết chiến lược cho cơ hội: [Risk Response - Opportunities](./pmp_opportunity.md).

## **Bài học từ đề thi**

> **LMS Business Q9:** *Team chưa hoàn thành một task quan trọng, iteration bị trễ. Hành động cần thiết để giải quyết nằm ngoài thẩm quyền của team. PM nên làm gì?*

- **Đáp án đúng:** *Leo thang (escalate) lên sponsor để quyết định bước tiếp theo.*
- **Sai:** *"Mời team họp swarming tìm giải pháp"*: swarming là kỹ thuật tốt, nhưng team **không có quyền** thực hiện giải pháp, họp xong vẫn phải leo thang.
- **Từ khóa:** *"outside the team's authority"*, *"beyond the PM's authority"* → **Escalate**.

## **Additional**

### **Điều kiện phụ thuộc**

> [Qualitative Risk Analysis](./pmp_qualitative-risk.md) (biết rủi ro nào ưu tiên xử lý), [Quantitative Risk Analysis](./pmp_quantitative-risk.md) (biết tiền dự phòng cần bao nhiêu)

Xem thêm: [Contingency Plan & Fallback Plan](./pmp_contingency_fallback.md), [Contingency Reserve](./pmp_contingency-reserve.md), [Procurement & Contract Types](./pmp_contract.md) (Fixed Price là công cụ Transfer).

### **Ví dụ: 5 chiến lược cho cùng một dự án "Đại nhạc hội Chào tân sinh viên"**

| Rủi ro | Chiến lược | Hành động |
|---|---|---|
| Nhà trường có thể đổi lịch thi giữa kỳ trùng ngày diễn (PM không quyết được) | **Escalate** | Báo Thầy Bí thư Đoàn (Sponsor) làm việc với Phòng Đào tạo |
| Sân trường ngập khi mưa lớn | **Avoid** | Chuyển địa điểm vào nhà thi đấu |
| Dàn âm thanh trục trặc | **Mitigate** | Tổng duyệt kỹ thuật trước 1 ngày, thuê kỹ thuật viên trực |
| Hư hỏng thiết bị thuê đắt tiền | **Transfer** | Mua bảo hiểm thiết bị, hợp đồng ghi rõ trách nhiệm bên cho thuê |
| Vài tình nguyện viên nghỉ đột xuất | **Accept (chủ động)** | Danh sách tình nguyện viên dự bị |

### **Mẹo làm bài thi**

| Đề nhắc... | Chiến lược |
|---|---|
| "Ngoài phạm vi dự án", "vượt thẩm quyền PM" | **Escalate** |
| "Loại bỏ hoàn toàn", "đổi kế hoạch để rủi ro không còn" | **Avoid** |
| "Giảm khả năng", "giảm thiệt hại", "làm sớm để phòng ngừa" | **Mitigate** |
| "Bảo hiểm", "hợp đồng trọn gói", "bên thứ ba chịu" | **Transfer** |
| "Rủi ro nhỏ", "chi phí xử lý cao hơn thiệt hại", "lập quỹ dự phòng" | **Accept** |

Cặp dễ nhầm: **Avoid và Mitigate** (xác suất về 0 hay chỉ giảm bớt); **Transfer và Escalate** (chuyển hậu quả cho bên thứ ba bằng hợp đồng, hay chuyển quyền sở hữu lên cấp trên trong tổ chức).

### **Câu hỏi để bạn tự ôn**

1. Khác biệt giữa Avoid và Mitigate là gì? Cho ví dụ cùng một rủi ro với hai cách xử lý.
2. Vì sao Transfer không làm rủi ro biến mất? Vì sao Transfer không đủ cho rủi ro tuân thủ?
3. Chấp nhận chủ động và chấp nhận thụ động khác nhau thế nào?
4. Residual risk và secondary risk khác nhau ở đâu?
5. Khi nào PM nên Escalate thay vì tự xử lý?
