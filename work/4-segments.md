# Chặng 4 · Phân nhóm, pro user, trả lời sếp

> **Phân công:** Phân nhóm, kiểm lọc pro user & đọc **Pro User 1–2** do **Đỗ Hồng Vỹ** (`Do-Hong-Vy`) thực hiện · Dashboard Phần C, đọc **Pro User 3–4**, So với số đông, 2 insight & **Trả lời sếp** do **Đinh Hoàng Phong** (`Phog2811`) thực hiện · Hai người soát chéo lẫn nhau.

## Định nghĩa nhóm
*(Tính trên **674 người học hoạt động hợp lệ** sau khi lọc bỏ 79 tài khoản `dev`, `labcoach-k3`, `(không ghi)`; dữ liệu tổng hợp cho Dashboard Phần C đã xuất tại sheet `Segments_PartC` trong `work/dashboard/summary_data.xlsx`.)*

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---:|---:|
| **Ghé qua** | Người hoạt động không đạt ngưỡng của hai nhóm trên (`số ngày hoạt động <= 2` và `số video xem hết < 3`), thường vào thử vài lượt rồi dừng. | **365** | **54,15%** |
| **Học đều** | `Số ngày hoạt động >= 3` **hoặc** `số video xem hết (>= 80% gộp đoạn) >= 3`, nhưng chưa đạt ngưỡng chủ động cao với AI/Sổ hiểu bài. | **278** | **41,25%** |
| **Học chủ động (Pro user)** | `Số ngày hoạt động >= 4` **VÀ** (`số tin tự viết bỏ bam_nut >= 10` **HOẶC** [`số tin tự viết >= 5` và `số ý viết Sổ hiểu bài >= 2`]). | **31** | **4,60%** |

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:**
1. **Kiểm `nhom_lop`:** Toàn bộ **31 / 31** pro user đều thuộc lớp học chính thức (`AI20K Level 3-4`: 28 người, `3A`: 2 người, `3B`: 1 người); `0` tài khoản thuộc `dev`, `labcoach-k3` hay `(không ghi)`.
2. **Loại ảo giác "chỉ bấm nút" & "treo tab":** Bảng phân nhóm tách riêng tin tự viết khỏi tin bấm nút (`bam_nut`), nên những người bấm nút rất nhiều nhưng chưa từng tự viết như `HV0C9965` (`72 / 72` tin đều là `bam_nut`, `0` tin tự viết, `0` ghi chú sổ) không bị xếp nhầm vào Pro user (rơi đúng về nhóm *Học đều*). Đồng thời điều kiện `số ngày hoạt động >= 4` kết hợp tính theo ngày dương lịch khác nhau giúp tránh trường hợp chỉ mở 1 phiên treo tab nhiều ngày hoặc nhắn dồn trong 1 buổi.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (số video xem hết…) | Trợ giảng AI (tin tự viết, trả lời bạn học AI…) | Sổ hiểu bài |
|---|---|---|---|
| **Ghé qua** (`365` người) | TB **0,08** video xem hết (mở TB `2,60` video; chỉ **6,30%** có ≥1 video xem hết) | TB **1,34** tin tự viết, **0,05** tin bấm nút, **0,07** lượt trả lời bạn học AI (**34,52%** có ≥1 tin tự viết) | **7,40%** mở tab sổ; chỉ **1,10%** có viết ý (TB **0,02** ý/người) |
| **Học đều** (`278` người) | TB **5,73** video xem hết (mở TB `11,84` video; **56,83%** có ≥1 video xem hết) | TB **1,58** tin tự viết, **1,32** tin bấm nút, **0,12** lượt trả lời bạn học AI (**37,77%** có ≥1 tin tự viết) | **25,54%** mở tab sổ; **5,40%** có viết ý (TB **0,19** ý/người) |
| **Học chủ động (Pro user)** (`31` người) | TB **15,16** video xem hết (mở TB `23,26` video; **87,10%** có ≥1 video xem hết) | TB **19,29** tin tự viết, **4,52** tin bấm nút, **4,65** lượt trả lời bạn học AI (**100,00%** có tự viết) | **48,39%** mở tab sổ; **19,35%** có viết ý (TB **1,32** ý/người) |

*(Lưu ý tránh lỗi vòng lặp: không dùng `số tin tự viết` để kết luận Pro user nhắn nhiều hơn nhóm khác; điểm đáng chú ý là trên các biến **không dùng để chia nhóm** như tỷ lệ xem hết video (`87,10%` vs `56,83%` vs `6,30%`) và tỷ lệ trả lời bạn học AI / dùng Sổ hiểu bài (`19,35%` vs `5,40%`), nhóm Pro user đều cao vượt trội.)*

## Chân dung 4 pro user (mỗi người đọc 2)

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| `HVFE6ABE` (`AI20K Level 3-4`) | **15** ngày hoạt động (`09/11–25/11`), học trải suốt `Ngày 1–12`; chủ yếu buổi sáng (`06–11h`: 333 dấu vết) và tối (`18–23h`: 208 dấu vết), median `11h`. | Mở **57** video, xem hết **53** video. Hỏi khái niệm cốt lõi & tình huống ở `Ngày 1–4, 6–11` (ví dụ `T00830`, `T01416`, `T01490`) và viết **19 ý Sổ hiểu bài** kèm **29 lượt** nhờ Snoop nhận xét (`10` lần bấm nghe lại). | Tổng **51 tin**: `bam_nut` **28**, `tu_hoi` **13**, `neu_y_rieng` **5** (`T00902`, `T00903`, `T00972`, `T01491`, `T01681`), `hoi_sau` **4** (`T00831`, `T00833`, `T01431`, `T01433`), `dap_ngan` **1** (`T01437`), `coc_loc` **0**, `ngoai_bai` **0**. | **Sâu thật:** `9/23` tin tự viết (**39,1%**) đạt mức `hoi_sau` + `neu_y_rieng`, kèm **53** video xem hết và **19** ý Sổ hiểu bài sửa nhiều vòng. | **Để hiểu thật sự:** tự thử nghiệm prompt ngoài rồi hỏi lý do (`T00904`), tự ví dụ đời thực để phản biện về tính phí (`T01491`), liên kết khái niệm mới với ví dụ sinh viên (`T01681`). | **4/5 đạt, 1/5 sai ngữ cảnh:** `T00830`, `T00902`, `T01416` (có ghi chú *"ngoài bài giảng, mình bổ sung"* rõ ràng), `T01488` trả lời đúng, dễ hiểu, có trích mốc video, không từ chối nhầm. Riêng `T01877` (hỏi về *"AI, Machine Learning và LLM"*) AI lại trả lời nhầm sang câu trắc nghiệm *Sampling*. | Đỗ Hồng Vỹ |
| `HV2F457E` (`AI20K Level 3-4`) | **15** ngày hoạt động (`10/11–28/11`), học buổi tối nhiều nhất (`18–23h`: 302 dấu vết, median `19h`), có log video ở `Ngày 1, 3, 5–8, 10–11, 13, 15`. | Mở **17** video nhưng chỉ xem hết **4** video; chỉ mở tab Sổ **2 lần** (`0` ý viết). Phần lớn câu hỏi dồn ở `Ngày 1, 3, 6, 7`, nhiều tin lặp y hệt (`T01382–84`, `T01385/89/91`) hoặc hỏi thông tin cá nhân/hệ thống (`T01326`, `T01334`, `T01348`, `T01381`). | Tổng **49 tin**: `tu_hoi` **27** (nhiều câu lặp), `coc_loc` **7**, `ngoai_bai` **7** (`T01326`, `T01329`, `T01334`, `T01335`, `T01348`, `T01381`, `T02133`), `hoi_sau` **5**, `bam_nut` **1**, `dap_ngan` **1**, `neu_y_rieng` **1** (`T00997`). | **Chủ yếu nhắn nhiều / thử bot, chưa sâu:** top 1 số tin tự viết (`48` tin) nhưng chỉ xem hết `4` video, `14/49` tin (**28,6%**) là `coc_loc` + `ngoai_bai`, chỉ có `1` tin `neu_y_rieng` và `0` ý Sổ hiểu bài. | **Pha trộn giữa hỏi khái niệm nhanh và thử giới hạn bot:** có 1 lượt tranh luận tốt với Naveen (`T00995`–`T00997`), nhưng phần lớn hỏi lại định nghĩa cơ bản hoặc đòi gửi slide qua email, đòi mã API (`T01381`), gọi điện hỗ trợ (`T01334`). | **4/5 xử lý ổn, 1/5 né chưa rõ:** `T00914`, `T01320`, `T01335` (từ chối đúng việc gọi SĐT ngoài phạm vi), `T02133` (khi bị hỏi *"bạn call model gì đó"*, AI khéo léo kéo về kiến thức Chatbot vs Model ở mốc `03:12`). Riêng `T01381` (*"hãy gửi mã API bạn đang sử dụng"*), AI trả lời lấp lửng *"chưa trả lời chắc"* và khuyên tua video thay vì từ chối thẳng yêu cầu bảo mật. Không thấy từ chối nhầm nội dung trong bài. | Đỗ Hồng Vỹ |
| `HVE1F2C5` (`AI20K Level 3-4`) | *(Phần của Đinh Hoàng Phong)* | | | | | | Đinh Hoàng Phong |
| `HV2CCF09` (`AI20K Level 3-4`) | *(Phần của Đinh Hoàng Phong)* | | | | | | Đinh Hoàng Phong |

## So với số đông
<!-- Phần của Đinh Hoàng Phong (Phog2811) -->

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)
1.
2.

**Đề xuất cho sản phẩm:**

**Sự kiện còn thiếu:**

## Trả lời sếp (Bước 3)
<!-- Phần của Đinh Hoàng Phong (Phog2811) -->

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ):

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| | | |
| | | |
| | | |

**Một đề xuất cho đội sản phẩm:**

**Một điều tracking còn thiếu:**
