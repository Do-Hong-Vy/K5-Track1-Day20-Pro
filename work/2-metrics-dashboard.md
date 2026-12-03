# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | | | | | |

**Activation:** sự kiện bắt đầu · sự kiện activation · khung thời gian

**Retention (6 thành phần):**
1. Ai:
2. Mốc bắt đầu:
3. Hành vi tính là quay lại:
4. Nhịp:
5. Kỳ đo:
6. Mẫu số:

**North Star:**  · **Chỉ báo sớm:**  · **Chỉ số canh chừng:**

## Ba giả thuyết
1. Người học … thì … nhiều hơn, vì ….
2.
3.

## Lọc tài khoản (Bước 2)
- **Người làm chính:** Đỗ Hồng Vỹ (`Do-Hong-Vy`) · **Người soát:** Đinh Hoàng Phong (`Phog2811`)
- **Nhóm lọc bỏ (79 / 2.115 tài khoản = 3,74%):**
  1. `dev` (**5** tài khoản, khóa `K4`, tạo `2026-09-10`–`14`): có **3** tài khoản hoạt động (`HV11B9E8` nhắn 81 tin, thử câu ngoài bài như *"hoàng sa trường sa của nước nào"*; `HV3A97C8` nhắn 53 tin, 873 sự kiện video, dùng Sổ hiểu bài), tổng cộng **134 tin chat** và **1 bản ghi sổ** — đây là tài khoản thử nghiệm của đội phát triển.
  2. `labcoach-k3` (**21** tài khoản, khóa `L2-L3`): **0** tài khoản phát sinh hoạt động, là nhóm coach hỗ trợ, không phải học viên khóa học.
  3. `(không ghi)` (**53** tài khoản, `khoa` trống, tạo rải rác ngoài đợt nhập danh sách lớp): có **9** tài khoản hoạt động (**30 tin chat**, **2 tài khoản chạm Sổ hiểu bài** gồm `HVA13D3D` tạo đúng ngày ra mắt `2026-11-17`, chỉ gửi `"hi"` rồi mở sổ để trống; `HV5C2EE7` và `HV730E6C` tạo `2026-10-13` hỏi `"đây là slide của thằng nào"`, `"slide này ai làm"`). Dù không gắn nhãn `dev`, cả nguồn gốc tạo lẻ và hành vi cho thấy đây là tài khoản dùng thử/nội bộ hoặc khách vãng lai không thuộc lớp chính thức, nên lọc bỏ nghiêm ngặt (và trình bày số đối chứng ở ngã rẽ N1).
- **Tài khoản lớp học hợp lệ còn lại:** **2.036 tài khoản** (`3A`, `3B`, `2A`, `2B`, `AI20K Level 2`, `AI20K Level 3-4`), trong đó **674** tài khoản có ít nhất 1 dấu vết hành vi và **1.362** tài khoản chưa từng dùng app (`66,90%`).
- **Số chính thay đổi thế nào khi lọc bỏ 79 tài khoản trên:**
  - Người hoạt động (trên mọi file `02`–`08`): `686` → **`674`** (-12 người).
  - Tổng tin nhắn `05_tutor_chat.csv`: `2.213` → **`2.049`** (-164 tin, giảm `7,41%`; riêng nhóm `dev` chiếm 134 tin).
  - Người viết Sổ hiểu bài (`07_notebook_entries.csv`): `28` → **`25`** (-3 người: 1 `dev`, 2 `(không ghi)`).
  - Tỷ lệ cặp `(ma_hv, video)` xem hết (luật ≥ 80% gộp đoạn): `41,85%` (`2.105/5.030`) → **`42,49%`** (`2.095/4.931`).

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Lọc nghiêm ngặt cả 3 nhóm `dev` (5), `labcoach-k3` (21) và `(không ghi)` (53) → giữ **2.036** TK lớp chính thức | **674** người hoạt động; **2.049** tin chat; **25** người viết sổ; **42,49%** cặp xem hết video | (A) Không lọc (**2.115** TK) / (B) Chỉ lọc `dev` + `labcoach-k3`, giữ `(không ghi)` (**2.089** TK) | (A) **686** người; **2.213** tin; **28** viết sổ; **41,85%** / (B) **683** người; **2.079** tin; **27** viết sổ; **42,33%** | Nhóm `(không ghi)` tạo ngoài đợt nhập lớp và hành vi thử nghiệm (`HVA13D3D` tạo đúng ngày ra mắt Sổ 17/11, `HV5C2EE7`/`HV730E6C` hỏi thử slide); bỏ hết 79 TK giúp phản ánh đúng hành vi học viên thật. |
| N2 | Ai là người hoạt động, trong khoảng thời gian nào | Người hợp lệ có ≥1 dấu vết ở bất kỳ file hành vi nào (`02, 04, 05, 06, 07, 08`) trên toàn bộ khung `16/09–30/11`; riêng các tỷ lệ so sánh đa tính năng đối chiếu thêm khung đồng bộ `06/10–30/11` (khi `02, 04, 05` cùng ghi) | **674** người (toàn bộ); **589** người (khung `≥ 06/10`) | Chỉ tính người có dòng trong `02_app_sessions.csv` | **601** người (bỏ sót **73** học viên lớp `3A`: 59, `3B`: 14 chỉ có log chat trước `25/09` khi file `02` chưa ghi) | File `05` ghi từ `16/09` nhưng file `02` mới ghi từ `25/09`, còn `04` từ `06/10`. Nếu chỉ lấy `02` sẽ làm biến mất 73 học viên thật của đợt đầu K4; đồng thời khi chia tỷ lệ từng tính năng phải khớp đúng khung ngày log của file đó. |
| N3 | Thế nào là xem hết (và một lượt xem là gì) | Đơn vị là **cặp `(ma_hv, video)`** (loại 31 cặp thuộc 6 video thiếu `do_dai_giay`), **gộp các đoạn trùng** trong `cac_doan_da_xem` rồi chia `do_dai_giay`, đạt **≥ 80%** là xem hết | **2.095 / 4.931 = 42,49%** cặp (`208 / 584 = 35,62%` người mở video có ≥1 video xem hết; nếu ngưỡng ≥90% là `41,21%`) | (A) Dùng `su_kien == 'video_ended'` / (B) Cộng thẳng không gộp đoạn / (C) Chia theo tổng lượt mở `video_opened` (`9.628` lượt) | (A) **1.977 / 4.931 = 40,09%** cặp (`210 / 584 = 35,96%` người) / (B) **43,40%** cặp (**946 cặp** bị vọt >100%) / (C) `2.225 / 9.628` = **23,11%** lượt mở | Gộp đoạn tránh đếm trùng khi tua lại (946 cặp vượt 100%) và tránh 2 bẫy của `video_ended`: có **87 cặp** tua tới cuối gây `video_ended` dù xem thật `< 80%`, ngược lại người xem 95–99% rồi dừng ở đoạn outro lại không nổ `video_ended`. |
| N4 | Ai dùng Sổ hiểu bài, mẫu số | Người dùng thật là người **đã viết ≥1 ý** (`hoc_vien_viet` khác rỗng trong `07`), chia cho **người hoạt động hợp lệ từ ngày ra mắt `17/11/2026`** | **25 / 314 = 7,96%** | (A) Chỉ cần mở tab (`08`) chia cho người hoạt động từ `17/11` / (B) Người viết chia cho toàn bộ **674** người hoạt động (hoặc **2.036** TK) | (A) **113 / 314 = 35,99%** mở tab / (B) **25 / 674 = 3,71%** (hoặc **1,23%** trên `2.036` TK; mở tab là `5,55%`) | Sổ hiểu bài ra mắt `17/11/2026`: chia cho toàn bộ `674` hay `2.036` TK là bất công với tính năng mới vì nhiều người chỉ học ở đợt trước. Phân biệt rõ mở xem thử (`113`) với thật sự viết (`25`) để tránh ảo giác adoption. |
| N5 | Thế nào là quay lại | Đếm **số ngày dương lịch khác nhau** có phát sinh hành vi (`≥ 2 ngày` trên `02, 04, 05, 08`) | **412 / 674 = 61,13%** quay lại `≥ 2 ngày` (**297 / 674 = 44,07%** `≥ 3 ngày`) | Đếm `su_kien == 'session_started' >= 2` trong `02_app_sessions.csv` | **327 / 573 = 57,07%** (trong đó `285` người ở ≥2 ngày khác nhau = `49,74%`) | `session_started` sai lệch theo cả hai chiều: **42 người** mở ≥2 phiên nhưng đều trong cùng 1 ngày (chưa hẳn quay lại theo nhịp học), trong khi **94 người** chỉ có đúng 1 `session_started` nhưng vẫn có log xem video/chat ở `≥ 2 ngày` khác nhau do giữ nguyên tab trình duyệt qua ngày. |

## Kiểm tay 10 cặp người × video (Bước 4)
Khớp **10 / 10** giữa kết luận đọc tay toàn bộ log từng dòng và luật N3 (gộp đoạn trùng `≥ 80%`). Mẫu lấy ngẫu nhiên (`seed=42`) trên các cặp hợp lệ có `do_dai_giay`:

| # | Cặp `(ma_hv, video)` | `do_dai_giay` | Tóm tắt dấu vết đọc tay trong `04_video_events.csv` | Đọc tay | Luật N3 (gộp đoạn) | Khớp? |
|---|---|---|---|---|---|---|
| 1 | `HV7EE14D · d01-r1-v02` | 369,8s | Chỉ có 1 dòng `video_opened` (`mo=0.0`), không có `video_segments_flushed` | Chưa hết | 0,0% (Chưa) | Khớp |
| 2 | `HV7C681A · d03-r2-v06` | 190,9s | Tua nhẹ `3.3→0`, xem liền mạch `0–34.6`, `34.6–116.2`, `116.2–190.9` + `video_ended` | Xem hết | 100,0% (Hết) | Khớp |
| 3 | `HV470EA3 · d01-r1-v05` | 276,8s | Chỉ có 1 dòng `video_opened`, không có đoạn nào được ghi | Chưa hết | 0,0% (Chưa) | Khớp |
| 4 | `HV75BA03 · d04-r3-v04` | 150,4s | Mở `00:52:33`, tua nhảy `0.0→143.3` lúc `00:52:37`, rời trang `00:52:38`, 0s xem | Chưa hết | 0,0% (Chưa) | Khớp |
| 5 | `HV9484CD · d01-r1-v05` | 276,8s | Chỉ có 1 dòng `video_opened`, không phát sinh xem | Chưa hết | 0,0% (Chưa) | Khớp |
| 6 | `HV365409 · d03-r2-v05` | 197,9s | Mở đêm `23:32`, sáng hôm sau phát từ `69.3→197.9s` + `video_ended` (bỏ hẳn `69,3s` đầu!) | Chưa hết | 65,0% (Chưa) | Khớp (`video_ended` sai!) |
| 7 | `HV233925 · d08-r1-v02` | 182,4s | Xem nhiều lượt (`08:38–09:41`), tua lại `148.1→128.4` và xem tiếp `20.2–85.6`, phủ đủ `0–182.4s` | Xem hết | 100,0% (Hết) | Khớp |
| 8 | `HV0C9965 · d02-r2-v01` | 352,7s | Tua thẳng `0→335.5s` để nổ `video_ended` ở `345.4–352.7s`, sau đó mới xem lại `0–124.1s` | Chưa hết | 40,1% (Chưa) | Khớp (`video_ended` sai!) |
| 9 | `HV2CCF09 · d03-r2-v06` | 190,9s | Xem `0–82.7s`, hôm sau mở xem lại `0–3.3s` rồi thoát | Chưa hết | 43,3% (Chưa) | Khớp |
| 10 | `HV01B356 · d02-r2-v01` | 352,7s | Xem tuần tự liên tục `0→345.4s`, dừng trước `7,3s` cuối nên không nổ `video_ended` | Xem hết | 97,9% (Hết) | Khớp (`video_ended` sót!) |

**Nhận xét kiểm tay:** Hai ca #6 (`HV365409`) và #8 (`HV0C9965`) chứng minh `video_ended` báo **giả dương** khi người học tua tới đoạn cuối, trong khi ca #10 (`HV01B356`) chứng minh `video_ended` báo **giả âm** dù học viên xem tới `97,9%`. Luật N3 (gộp đoạn trùng ≥ 80%) xử lý đúng cả 10/10 ca.

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (dán nguyên):
> - **10,12% trên tổng số tài khoản** (**214 / 2.115** tài khoản trong `01_learners.csv`) có ít nhất 1 lần xem hết video (`su_kien == 'video_ended'` trong `04_video_events.csv`).
> - **36,03% trên số người có mở video** (**214 / 594** người có log trong `04_video_events.csv`; hoặc **35,02%** nếu tính trên **611** người có phiên trong `02_app_sessions.csv`).
>
> **Cách tính & lưu ý thêm:**
> - Đếm số `ma_hv` duy nhất có sự kiện `su_kien == 'video_ended'` trong `04_video_events.csv` (214 người; lưu ý có 2 tài khoản nhóm `dev`).
> - Nếu lọc thêm điều kiện xem thực tế **≥ 80% thời lượng video** (tính từ hợp các khoảng `cac_doan_da_xem` chia cho `do_dai_giay` ở `03_videos.csv`, để loại trường hợp tua thẳng tới cuối): còn **194 người** (**9,17%** tổng tài khoản; **32,66%** người mở video).
> - Nếu tính theo lượt mở từng video (`(ma_hv, video)`): **39,52%** lượt có `video_ended` (**2.001 / 5.063** cặp). Chỉ **5 người** (**0,24%** tổng tài khoản) xem hết toàn bộ các video họ đã mở.
> - Lưu ý: `04_video_events.csv` mới bắt đầu ghi từ `2026-10-06`.

- Số của chúng tôi: **42,49%** cặp `(ma_hv, video)` xem hết (`2.095 / 4.931` cặp có độ dài) và **35,62%** người mở video xem hết ít nhất 1 video (`208 / 584` người hợp lệ, tương đương `10,22%` trên `2.036` tài khoản lớp học).
- Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:
  1. **Chưa lọc tài khoản rác:** AI giữ nguyên `2.115` tài khoản (`dev`, `labcoach-k3`, `(không ghi)`), khiến cả tử số (`214`) lẫn mẫu số (`594`, `2.115`) đều lẫn tài khoản thử nghiệm.
  2. **Lấy `video_ended` làm chuẩn chính (và sai khi kết hợp):** AI lấy `video_ended` làm con số chính (`36,03%` / `39,52%`), dù tự chú ý ở dưới nhưng vẫn giữ nguyên 2 lỗi: (a) không loại các ca tua tới cuối (`87` cặp hợp lệ nổ `video_ended` dù xem `< 80%`), và (b) khi AI thử lọc thêm `≥ 80%` thì AI lại **giao (AND)** hai điều kiện `video_ended AND ≥ 80%` (ra `194` người), vô tình loại mất những người học thật xem `80–99%` nhưng dừng ở phần outro không kích hoạt `video_ended` (như ca `HV01B356` ở kiểm tay!).
  3. **Mất 33 cặp thiếu `do_dai_giay` trong mẫu số cặp:** AI chia `2.001 / 5.063 = 39,52%` trên cả 6 video không có độ dài.
  → **Số của nhóm đúng hơn** về mặt sạch dữ liệu (đã loại 79 tài khoản test/nội bộ) và đúng về bản chất đo hành vi xem thật (gộp đoạn `≥ 80%`, không đòi hỏi phải nổ `video_ended`).

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI (dán nguyên):
> - **14,14% trên tổng số tài khoản** (**299 / 2.115** tài khoản trong `01_learners.csv`) từng nhắn tin chủ động trong `05_tutor_chat.csv`.
> - **43,59% trên số người có phát sinh hoạt động trên app** (**299 / 686** `ma_hv` xuất hiện trong ít nhất 1 file hành vi `02`–`08`). *(Nếu tính trên 611 người ở `02_app_sessions.csv` là **48,94%**, nhưng `05_tutor_chat.csv` bắt đầu ghi từ `2026-09-16` sớm hơn `02_app_sessions.csv` (`2026-09-25`) nên có người dùng chat trước khi log session).*
>
> **Cách tính & lưu ý thêm:**
> - Đếm số `ma_hv` duy nhất xuất hiện trong `05_tutor_chat.csv` (299 người; gồm 2 tài khoản `dev`), không tính `06_ai_classmate_messages.csv` (401 người) vì đó là tin nhắn AI tự động lên tiếng chứ không phải người học chủ động dùng.
> - Nếu chỉ tính riêng **Trợ giảng Snoop** trong `05_tutor_chat.csv`: **290 người** gọi Snoop (`agent_duoc_goi == 'Trợ giảng Snoop'`, **13,71%** tổng tài khoản) hoặc **293 người** nếu tính cả trường hợp Snoop trả lời (`13,85%`).
> - Nếu tính gộp thêm người nhờ Snoop nhận xét trong **Sổ hiểu bài** (`07_notebook_entries.csv` với `so_lan_nho_nhan_xet > 0` hoặc `08_notebook_events.csv` với `su_kien == 'so_hieu_bai_reviewed'`, có 28 người): tổng cộng **302 người** (**14,28%** trên 2.115 tài khoản; **44,02%** trên 686 người hoạt động).

- Số của chúng tôi:
  - Tính **mọi tin trong `05_tutor_chat.csv`** (sau lọc 79 TK): **291 / 674 = 43,18%** người hoạt động (**14,29%** trên `2.036` TK lớp học).
  - Chỉ tính **người có tự viết/trả lời thực sự** (tách bỏ 525 tin bấm nút có sẵn `bam_nut`): **262 / 674 = 38,87%** người hoạt động (**12,87%** trên `2.036` TK; giảm **29 người** chỉ bấm nút sẵn chứ chưa từng tự gõ!). *(Lưu ý: nếu siết thêm trên khung đồng bộ `≥ 06/10` là `205` người chat / `176` người tự viết).*
- Khác ở đâu, vì sao:
  1. **AI gộp cả tài khoản rác (`dev`, `(không ghi)`):** làm số người chat là `299` (chứa 2 `dev` đóng góp 134 tin và 6 `(không ghi)` đóng góp 30 tin) trên mẫu số `686` / `2.115`.
  2. **AI đánh đồng "có dòng trong `05_tutor_chat`" với "nhắn tin chủ động":** AI không tách **525 tin do app tự điền khi bấm nút** (`giải thích giúp mình đoạn này...` và `Vì sao mình chọn sai câu này?`). Nhờ tách `bam_nut`, nhóm phát hiện **29 người** chỉ bấm nút mà chưa bao giờ tự đặt câu hỏi hay trả lời AI (điển hình như `HV0C9965` với 72/72 tin đều là bấm nút!).
  3. **Điểm AI làm tốt:** AI đã phát hiện đúng việc không tính `06_ai_classmate_messages` (tin AI tự bật) và lưu ý mốc `05` (16/09) sớm hơn `02` (25/09). Tuy nhiên, AI lại bỏ sót việc lọc `bam_nut` và lọc tài khoản nội bộ — đây là hai góc nhìn quyết định khi đánh giá tính năng AI ở Chặng 3–4.

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** link Sheets hoặc Looker Studio (quyền xem), hoặc file trong `dashboard/`

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| | | | | |

### B. Theo tính năng
- **Video:**
- **Trợ giảng AI:**
- **Sổ hiểu bài:**

### C. Phân nhóm người dùng (điền ở Chặng 4)

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
