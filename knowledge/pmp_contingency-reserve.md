# **Contingency Reserve (Dự phòng rủi ro đã biết):** Ngân sách/thời gian nằm trong Cost/Schedule Baseline xử lý Known-Unknowns. 

## **Main Knowledge**

### 1. Known-Unknowns: "biết là có, chưa biết mức độ"

Trong quản trị rủi ro có hai loại bất định:

| Loại | Nghĩa | Ví dụ | Dự phòng bằng |
|---|---|---|---|
| **Known-Unknowns** *(biết là có thể xảy ra, chưa rõ mức độ)* | Rủi ro **đã nhận diện** và ghi vào Risk Register | "Nhà cung cấp có thể giao trễ" | **Contingency Reserve** |
| **Unknown-Unknowns** *(không ngờ tới)* | Rủi ro **chưa ai nghĩ ra** | Quy định pháp luật bất ngờ thay đổi | [**Management Reserve**](./pmp_management-reserve.md) |

Contingency Reserve chỉ dành cho loại đầu tiên: rủi ro **đã có tên trong Risk Register**.

### 2. Nằm ở đâu trong kế hoạch?

* Nằm **bên trong Cost Baseline** (đường cơ sở chi phí) và **Performance Measurement Baseline (PMB)**.
* Được cộng dồn **từ dưới lên (bottom-up)**: dự phòng ở mỗi hoạt động → gộp thành Work Package → gộp thành Control Account.

```
Cost Baseline = Ước tính chi phí các hoạt động/Work Package
              + Contingency Reserve
```

* Cũng có thể áp dụng cho **thời gian** (Schedule Contingency): thêm vài ngày đệm cho công việc có rủi ro.

### 3. Tính con số dự phòng thế nào? Dùng EMV

Không được lấy con số theo cảm tính ("cứ thêm 10% cho chắc"). Phải rút ra từ **phân tích định lượng**: dùng **EMV (Expected Monetary Value – Giá trị tiền tệ kỳ vọng)**:

$$EMV = P \times I$$

*(P = xác suất xảy ra, I = tác động bằng tiền)*

**Ví dụ:**

| Rủi ro | Xác suất (P) | Tác động (I) | EMV = P × I |
|---|---|---|---|
| A: Máy chủ cần nâng cấp | 20% | 10.000.000đ | 2.000.000đ |
| B: Freelancer làm chậm, phải thuê thêm người | 50% | 4.000.000đ | 2.000.000đ |
| C: Phải làm lại một chức năng lớn | 10% | 30.000.000đ | 3.000.000đ |
| **Tổng EMV (các rủi ro chủ động chấp nhận)** | | | **7.000.000đ** → Contingency Reserve |

* Với **cơ hội** (rủi ro tích cực), EMV mang dấu **âm** (tiết kiệm được tiền). Khi cộng tổng, có thể trừ bớt ra.
* Với dự án lớn, người ta còn dùng **mô phỏng Monte Carlo** để chọn mức dự phòng theo độ tin cậy mong muốn (ví dụ 80%).

### 4. Ai có quyền dùng? PM tự quyết

* PM có **toàn quyền đơn phương** quyết định dùng quỹ này **ngay khi rủi ro kích hoạt (trigger)**.
* **Không cần nộp Change Request**, không cần xin phê duyệt cấp trên.
* Lý do: khoản tiền đã nằm trong baseline được phê duyệt từ trước, và việc xử lý nhanh quan trọng hơn thủ tục.

### 5. Dùng đến đâu, theo dõi đến đó (Reserve Analysis)

* PM phải theo dõi liên tục xem **quỹ còn bao nhiêu** so với **rủi ro còn lại** → kỹ thuật này gọi là **Reserve Analysis**.
* Nếu một rủi ro **đã qua mà không xảy ra**, hoặc **không còn khả năng xảy ra**, PM phải **giải phóng phần dự phòng tương ứng** để trả tài nguyên về cho tổ chức, không giữ lại "phòng khi cần".

> Giống như chuyến bay đã hạ cánh mà không bị đổi lịch: khoản 500k dự phòng phí đổi vé không còn cần giữ nữa.

### 6. Mối quan hệ với Contingency Plan và Fallback Plan

| | **Contingency Reserve** | **Contingency Plan (Plan B)** | **Fallback Plan (Plan C)** |
|---|---|---|---|
| Là gì | **Tiền/thời gian** dự phòng | **Kế hoạch hành động** khi rủi ro xảy ra | Kế hoạch cứu nguy khi Plan B **thất bại** |
| Dùng cho | Rủi ro đã nhận diện | Rủi ro đã nhận diện | Rủi ro đã nhận diện |
| Kích hoạt khi | Rủi ro xảy ra (trigger) | Trigger xuất hiện | Plan B không hiệu quả |

→ Contingency Reserve là **ngân sách trả cho** Plan B và Plan C.

### 7. So sánh với Management Reserve (rất hay ra thi)

| | **Contingency Reserve** | **Management Reserve** |
|---|---|---|
| Cho loại rủi ro | **Known-Unknowns** (đã nhận diện) | **Unknown-Unknowns** (chưa ai ngờ tới) |
| Nằm ở đâu | **Trong** Cost Baseline | **Ngoài** Cost Baseline (nhưng trong tổng ngân sách) |
| Tính bằng | EMV, Monte Carlo (có căn cứ) | Kinh nghiệm tổ chức, thường 5–10% |
| Ai quyết định dùng | **PM tự quyết** | **Sponsor/CCB** phê duyệt qua Change Request |
| Quản lý bằng | Contingency Plan | Workaround |

## **Additional**

### **Điều kiện phụ thuộc**

> [Quantitative Risk Analysis](./pmp_quantitative-risk.md) (đặc biệt là công thức EMV), Contingency Plan & Fallback Plan

Xem thêm: [Cost Baseline](./pmp_cost-baseline.md), [Risk Register](./pmp_risk-register.md), [Management Reserve](./pmp_management-reserve.md).

### **Lỗi thường gặp**

| Sai | Đúng |
|---|---|
| "Cứ thêm 15% cho chắc" | Tính từ EMV hoặc Monte Carlo, có căn cứ rõ ràng |
| Dùng quỹ cho rủi ro chưa ai ghi vào Risk Register | Rủi ro chưa nhận diện dùng Management Reserve |
| Rủi ro đã qua nhưng PM vẫn giữ quỹ | Phải giải phóng quỹ trả về tổ chức |
| Cho rằng PM phải xin phê duyệt mỗi lần dùng quỹ | PM có toàn quyền dùng Contingency Reserve khi có trigger |

### **Câu hỏi để bạn tự ôn**

1. Contingency Reserve dành cho loại rủi ro nào? Nằm trong hay ngoài Cost Baseline?
2. Tính tổng EMV cho 3 rủi ro: (30%, 5 triệu), (10%, 20 triệu), (60%, 1 triệu).
3. Rủi ro đã tránh được hoàn toàn. PM nên làm gì với phần dự phòng của rủi ro đó?
4. PM có cần nộp Change Request để dùng Contingency Reserve không? Còn với Management Reserve?
5. Vì sao không nên dùng con số dự phòng "cảm tính"?

