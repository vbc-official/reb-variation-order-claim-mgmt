# Quản lý phát sinh khối lượng (Variation Order) và gia hạn tiến độ (EOT)

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-variation-order-claim-mgmt` | **Giấy phép:** MIT

Thiết lập quy trình kiểm soát, định giá và phê duyệt các phát sinh thay đổi khối lượng/thiết kế (Variation Order - VO) cũng như lập hồ sơ khiếu nại gia hạn tiến độ (Extension of Time - EOT) và chi phí kéo dài (Prolongation Cost).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Quản lý phát sinh khối lượng (Variation Order) và gia hạn tiến độ (EOT)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi chủ đầu tư thay đổi thiết kế, bổ sung hạng mục hoặc thay đổi chủng loại vật tư so với hợp đồng gốc.
- Khi nhà thầu gặp sự kiện chậm trễ không do lỗi của mình (chậm bàn giao mặt bằng, thay đổi thiết kế, thời tiết bất thường, bất khả kháng) cần xin gia hạn tiến độ (EOT).
- Khi phát sinh tranh chấp về đơn giá mới cho hạng mục ngoài BOQ hợp đồng hoặc chi phí phát sinh do kéo dài thời gian thi công.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-variation-order-claim-mgmt` để thực hiện: Quản lý phát sinh khối lượng (Variation Order) và gia hạn tiến độ (EOT)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Quản lý phát sinh khối lượng (Variation Order) và gia hạn tiến độ (EOT)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Quản lý phát sinh khối lượng (Variation Order) và gia hạn tiến độ (EOT)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 37/2015/NĐ-CP và Nghị định 50/2021/NĐ-CP (quy định về điều chỉnh khối lượng, tiến độ và giá hợp đồng xây dựng).
- Thông tư 02/2023/TT-BXD hướng dẫn một số nội dung về hợp đồng xây dựng.
- Nguyên tắc phân tích đường găng (Critical Path Method - CPM) và thông lệ FIDIC (Điều 8.4 về EOT và Điều 13 về Variations).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Hợp đồng gốc và bảng BOQ** | Hình thức giá hợp đồng (trọn gói hay đơn giá), quy định về ngưỡng phát sinh, thời hạn thông báo sự kiện (Notice of Claim) và quy tắc định giá mới. |
| **Tài liệu chứng minh nguồn gốc phát sinh** | Chỉ thị công trường (Site Instruction), bản vẽ thiết kế điều chỉnh, biên bản hiện trường hoặc công văn chậm bàn giao mặt bằng. |
| **Tiến độ thi công được duyệt (Baseline Schedule)** | Biểu đồ tiến độ đường găng (MS Project / Primavera P6) đã được Chủ đầu tư/TVGS phê duyệt ban đầu. |
| **Báo giá và chứng từ chi phí** | Chiết tính đơn giá mới, báo giá 3 nhà cung cấp (nếu cần), bảng chấm công nhân sự và nhật ký thiết bị trong thời gian bị đình trệ. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Hợp đồng gốc và bảng BOQ": "<Hình thức giá hợp đồng (trọn gói hay đơn giá), q>",
  "Tài liệu chứng minh nguồn gốc phát sinh": "<Chỉ thị công trường (Site Instruction), bản vẽ t>",
  "Tiến độ thi công được duyệt (Baseline Schedule)": "<Biểu đồ tiến độ đường găng (MS Project / Primave>",
  "Báo giá và chứng từ chi phí": "<Chiết tính đơn giá mới, báo giá 3 nhà cung cấp (>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Gửi Thông báo phát sinh/khiếu nại đúng thời hạn hợp đồng (Notice)
  - Ngay khi nhận chỉ thị thay đổi hoặc xảy ra sự kiện gây chậm trễ, phát hành Thông báo bằng văn bản (Notice of Variation / Notice of Delay) trong thời hạn quy định của hợp đồng (thường 7-28 ngày).
  - Lưu giữ bằng chứng gửi nhận văn bản để tránh mất quyền khiếu nại do quá hạn (Time-bar).

### Bước 2: Xác nhận khối lượng phát sinh và lập đơn giá (VO Pricing)
  - Tách rõ khối lượng tăng/giảm so với hợp đồng gốc có ký xác nhận hiện trường giữa Nhà thầu và TVGS.
  - Áp dụng quy tắc định giá theo thứ tự: (1) Đơn giá giống hệt trong BOQ -> (2) Đơn giá tương tự nội suy từ BOQ -> (3) Chiết tính đơn giá mới dựa trên định mức và báo giá thị trường tại thời điểm phát sinh.

### Bước 3: Phân tích ảnh hưởng đường găng để tính số ngày EOT
  - Đưa sự kiện chậm trễ vào Tiến độ cơ sở (Baseline Schedule) bằng phương pháp Time Impact Analysis (TIA) để chứng minh sự kiện tác động trực tiếp lên đường găng (Critical Path).
  - Loại trừ các khoảng thời gian chậm trễ đồng thời do lỗi của chính nhà thầu (Concurrent Delay).

### Bước 4: Tính toán chi phí kéo dài thời gian (Prolongation Cost - nếu được phép)
  - Phân biệt sự kiện EOT được hưởng chi phí (do lỗi Chủ đầu tư như chậm mặt bằng, chậm bản vẽ) và sự kiện EOT không hưởng chi phí (thời tiết cực đoan, bất khả kháng).
  - Tổng hợp chi phí thực tế hợp lý phát sinh thêm: lương ban chỉ huy công trường, chi phí thuê cẩu/vận thăng, gia hạn bảo lãnh và bảo hiểm.

### Bước 5: Thẩm tra, đàm phán và ký Phụ lục hợp đồng (Addendum)
  - Đóng bộ hồ sơ VO/EOT gồm: Tờ trình, Cơ sở pháp lý hợp đồng, Bản vẽ/Chỉ thị, Bảng tính khối lượng/giá, Phân tích tiến độ TIA.
  - Ký Phụ lục điều chỉnh giá trị hợp đồng và mốc tiến độ hoàn thành trước khi đưa vào kỳ thanh toán kế tiếp.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc định giá phát sinh (VO): Giá trị VO = (Khối lượng tăng x Đơn giá áp dụng) - (Khối lượng cắt giảm x Đơn giá BOQ gốc).
- Với hợp đồng Trọn gói (Lump Sum): Chỉ điều chỉnh giá khi Chủ đầu tư thay đổi phạm vi công việc ngoài thiết kế ban đầu hoặc trường hợp bất khả kháng theo quy định hợp đồng.
- Chỉ sự kiện làm dịch chuyển ngày hoàn thành trên Đường găng (Critical Path) mới làm phát sinh quyền xin EOT; các công việc có thời gian dự trữ (Total Float) đủ lớn sẽ không được tính EOT.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Thi công phần phát sinh trước khi có xác nhận bằng văn bản của Chủ đầu tư/TVGS, dẫn đến bị từ chối thanh toán khi quyết toán.
- [!] Quên gửi Notice of Delay trong thời hạn hợp đồng (ví dụ 14 hoặc 28 ngày) dẫn đến mất quyền xin gia hạn tiến độ và bị phạt chậm tiến độ.
- [!] Xin EOT bằng cách cộng dồn số ngày mưa hoặc số ngày chờ bản vẽ mà không chứng minh tác động lên đường găng (Critical Path).

### Checklist đầu ra bắt buộc
- [ ] Sổ theo dõi Danh mục phát sinh (Variation Order Log / Register).
- [ ] Mẫu Thông báo phát sinh & Thông báo chậm trễ đúng hạn (Notice Templates).
- [ ] Hồ sơ đề xuất giá phát sinh (VO Proposal) kèm bảng phân tích đơn giá.
- [ ] Báo cáo phân tích tác động tiến độ (Time Impact Analysis) đề xuất EOT và Phụ lục hợp đồng.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-variation-order-claim-mgmt.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-variation-order-claim-mgmt` (Windows) hoặc `~/.gemini/config/plugins/reb-variation-order-claim-mgmt` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-variation-order-claim-mgmt/` vào `.agents/skills/reb-variation-order-claim-mgmt` hoặc `.claude/skills/reb-variation-order-claim-mgmt`.

### Cấu trúc tệp trong Repository
```text
reb-variation-order-claim-mgmt/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-variation-order-claim-mgmt/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
