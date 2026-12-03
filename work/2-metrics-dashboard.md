# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

Quy ước dùng chung cho mọi metric:
- **Người học thật** = sau khi lọc ở N1: bỏ 79 tài khoản, còn 2.036 tài khoản và 674 người hoạt động (N2).
- **Xem hết** = cặp người × video có phần đã phát ≥ 80% `do_dai_giay`, gộp đoạn trùng (luật N3, đã kiểm tay 10/10).
- **Tin tự viết** = tin ở `05`, bỏ 525 tin do nút tự điền: câu bắt đầu bằng "giải thích giúp mình đoạn này…" hoặc đúng nguyên câu "Vì sao mình chọn sai câu này?". Luật này giống luật `bam_nut` ở `3-labeling/prompt.md`.
- **Quay lại** = đếm theo ngày hoặc tuần lịch, không đếm theo phiên (N5).

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **North Star · Ngày học được chuẩn bị xong / tuần** | Số cặp người × `ngay_hoc` trong tuần có ≥ 1 video **xem hết** **và** ≥ 1 lần tự xử lý nội dung cùng ngày học đó (tin tự viết, hoặc một ý trong sổ) | `04` (`cac_doan_da_xem`, `video`, `ngay_hoc`) + `03` (`do_dai_giay`); `05` (`ngay_hoc`, `cau_hoc_vien_viet`); `07` (`ngay_hoc`) | Outcome (proxy gần nhất của "hiểu bài") | Đi theo đúng core action của cả Preclass (Chặng 1). Không tăng được chỉ bằng cách mở app hay bấm nút. |
| 2 | **Activation** | % người học thật đạt **một ngày học được chuẩn bị xong** trong 7 ngày kể từ dấu vết đầu tiên | `02`, `04`, `05` (`thoi_diem_vn` sớm nhất của mỗi `ma_hv`) + điều kiện như #1 | Outcome | Lần đầu người học thật sự nhận giá trị. Không dùng `ngay_tao_tai_khoan`, vì tài khoản được tạo hàng loạt. |
| 3 | **Retention tuần** | Xem 6 thành phần bên dưới | `04`, `05`, `07` | Outcome | Nhịp tự nhiên là theo tuần khoá học (Chặng 1), không theo ngày. |
| 4 | **Video · Tỷ lệ xem hết** | Số cặp người × video **xem hết** / số cặp người × video có `video_opened` | `04` (`su_kien`, `cac_doan_da_xem`) + `03` (`do_dai_giay`; bỏ 6 video không có độ dài) | Output (cho tính năng video) | Đo tính năng video có được xem thật không. Dùng các đoạn đã phát, không dùng `video_ended`. |
| 5 | **Trợ giảng AI · Tỷ lệ tin chủ động** | % tin tự viết thuộc nhãn A mức ≥ 2 (`tu_hoi`, `hoi_sau`, `neu_y_rieng`) trên mẫu 300 tin đã gắn nhãn | `05` + nhãn model ở `work/3-labeling/labels.csv` | Outcome (độ sâu tương tác) | Số tin nhắn là output. Mức chủ động và độ sâu mới nói được AI có giúp người học tự nghĩ không. |
| 6 | **Sổ hiểu bài · Tỷ lệ viết lại sau nhận xét** | Số người có ≥ 1 ý với `so_lan_nho_nhan_xet ≥ 2` / số người học thật **hoạt động từ 17/11** | `07` (`so_lan_nho_nhan_xet`); mẫu số là người hoạt động từ `2026-11-17` (cùng mẫu số 314 người như N4) | Outcome | Đúng core value event của sổ. Mẫu số chỉ tính từ ngày sổ ra mắt, để công bằng với tính năng mới. |
| 7 | **Chỉ báo sớm · Tự viết trong tuần đầu** | % người học thật gửi ≥ 1 tin tự viết trong 7 ngày kể từ dấu vết đầu tiên | `05` (`ma_hv`, `thoi_diem_vn`, `cau_hoc_vien_viet`) | Output | Đo được ngay tuần đầu, và (giả thuyết) nhích trước North Star: ai tự hỏi sớm thì dễ "chuẩn bị xong" các ngày học sau. |
| 8 | **Chỉ số canh chừng · Tỷ lệ hỏi lại cùng câu** | Số tin có `lan_hoi_thu_ve_cung_cau ≥ 2` / số tin có giá trị ở cột này. Xem thêm: p90 của `do_tre_ms` | `05` (`lan_hoi_thu_ve_cung_cau`, `do_tre_ms`) | Output (chất lượng AI) | Khi đẩy North Star (ép người học tương tác với AI), số tin dễ tăng vì AI trả lời chưa trúng. Chỉ số này tăng là dấu hiệu "tương tác giả". |

**Activation:** sự kiện bắt đầu = dấu vết đầu tiên của người học ở bất kỳ file hành vi nào (N2) · sự kiện activation = một ngày học được chuẩn bị xong (như #1) · khung thời gian = 7 ngày. Không dùng `ngay_tao_tai_khoan` vì hơn 1.000 tài khoản được tạo cùng ngày 05/11 và gần 1.000 cùng ngày 10/09.

**Retention (6 thành phần):**
1. **Ai:** người học thật (sau N1) đã activation.
2. **Mốc bắt đầu:** tuần lịch (T2–CN) có ngày activation = tuần 0.
3. **Hành vi tính là quay lại:** trong tuần có ≥ 1 video **xem hết**, hoặc ≥ 1 tin tự viết, hoặc ≥ 1 ý trong sổ. Chỉ mở app (`session_started`) **không** tính là quay lại. Đếm theo tuần lịch, không đếm theo phiên, nhất quán với N5.
4. **Nhịp:** theo tuần, vì người học học thành đợt theo lịch khoá (kết luận nhịp ở Chặng 1).
5. **Kỳ đo:** tuần 1 và tuần 2 sau tuần 0.
6. **Mẫu số:** người đã activation và **có đủ tuần k để quan sát** trước 30/11. Ví dụ người activation ở tuần cuối thì không đưa vào mẫu số của tuần 1.

**North Star:** ngày học được chuẩn bị xong mỗi tuần (#1) · **Chỉ báo sớm:** tự viết trong tuần đầu (#7) · **Chỉ số canh chừng:** tỷ lệ hỏi lại cùng câu (#8). Nếu thưởng đội sản phẩm theo North Star, đội có thể "gian" bằng cách cho bạn học AI hỏi ngược dồn dập để ép người học trả lời. Khi đó tin tự viết tăng nhưng phần lớn là đáp ngắn, và chất lượng trả lời của AI có thể giảm. Vì vậy phải xem cùng #5 và #8.

## Ba giả thuyết
1. **Người học có trả lời bạn học AI** (≥ 1 tin `kieu = reply` tự viết) thì có **tỷ lệ xem hết video cao hơn** người chỉ xem, vì bị hỏi ngược giữa video khiến họ theo dõi bài thay vì để video chạy ở tab khác. *(Kiểm ở Chặng 2 bằng #4 tách theo nhóm. Lưu ý: tương quan, chưa phải nhân quả, vì người chăm có thể làm cả hai.)*
2. **Người học dùng Sổ hiểu bài** (viết ≥ 1 ý sau 17/11) thì **quay lại tuần sau nhiều hơn**, vì sổ cho họ một việc cụ thể để quay lại ôn. *(Kiểm bằng #3 tách theo nhóm. Chỉ có khoảng 2 tuần data sau 17/11, có thể chưa đủ để kết luận.)*
3. **Hơn một nửa số tin gửi AI là bị động** (`bam_nut` + `dap_ngan` + `coc_loc`), vì người học dùng AI như nút "giải thích hộ" hơn là như một bạn học để trao đổi. *(Kiểm ở Chặng 3 bằng phân bố nhãn A trên mẫu 300 tin.)*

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

**Ảnh dashboard:** [`dashboard/dashboard.png`](dashboard/dashboard.png) · **Nguồn:** [`dashboard/dashboard.html`](dashboard/dashboard.html). Trang này được sinh bởi [`dashboard/build_dashboard.py`](dashboard/build_dashboard.py) từ `data/`, bản số đã tổng hợp nằm ở `dashboard/metrics.json`. Chạy lại bằng lệnh `python work/dashboard/build_dashboard.py`.

Mọi thẻ dùng đúng luật của N1–N5 ở trên: lọc 79 tài khoản (còn 674 người hoạt động), xem hết ≥ 80% gộp đoạn trùng, tin tự viết đã bỏ 525 tin bấm nút. Số trên dashboard **khớp** với số ở mục ngã rẽ: 674 người, 2.095/4.931 cặp xem hết, 262 và 291 người dùng AI, 25 và 113/314 người dùng sổ.

### A. Tổng quan (6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome | So với |
|---|---|---|---|---|---|
| North Star · Ngày học được chuẩn bị xong | **173 lượt** (105 người) | Cặp người × ngày học có ≥ 1 video xem hết **và** ≥ 1 lần tự xử lý (tin tự viết hoặc ý trong sổ) của cùng ngày học | Số đếm, không có mẫu số | Outcome | Tuần 23–29/11: 27 lượt; tuần 16–22/11: 53; tuần 09–15/11: 76 |
| Activation trong 7 ngày | **14,0%** (79/563) | Đạt một ngày học được chuẩn bị xong trong 7 ngày kể từ dấu vết đầu tiên | Người hoạt động có dấu vết đầu tiên **từ 06/10** (file 04 bắt đầu ghi từ ngày này, trước đó không thể "xem hết") | Outcome | Không giới hạn 7 ngày: 105/674 người |
| Retention tuần 1 | **47,9%** (35/73) | Tuần kế tiếp tuần activation có hành vi core: xem hết, tin tự viết, hoặc ý trong sổ | Người đã activation **và** có đủ tuần 1 để quan sát (tới 29/11) | Outcome | Tuần 2: 28,1% (16/57). Nếu tính "có dấu vết bất kỳ" thì tuần 1 lên 74,0% |
| Video · Tỷ lệ xem hết | **42,5%** (2.095/4.931 cặp) | Cặp người × video có ≥ 80% độ dài đã phát, gộp đoạn trùng (N3) | Cặp người × video đã mở, bỏ 6 video không có độ dài | Output | Cặp mở trước 17/11: 39,4%; từ 17/11: 49,1%. Nếu dùng `video_ended`: 40,1% |
| Dùng trợ giảng AI | **38,9%** (262/674) | Người gửi ≥ 1 tin **tự viết**. **Không tính tin bấm nút.** Tin cộc lốc vẫn được tính (nhãn A có trên mẫu 300 tin, chưa gắn cho toàn bộ 2.049 tin) | Người hoạt động | Output | Tính cả tin bấm nút: 43,2% (291/674). **Canh chừng:** 11,9% (26/219) tin đang làm bài là lần hỏi lại ≥ 2 về cùng câu |
| Sổ hiểu bài · Viết lại sau nhận xét | **5,1%** (16/314) | Người có ≥ 1 ý nhờ Snoop nhận xét từ 2 lần trở lên | Người hoạt động **từ 17/11** (ngày sổ ra mắt, như N4) | Outcome | Phễu: mở sổ 36,0% (113) → viết 8,0% (25) → viết lại 5,1% (16) |

Nếu sếp chỉ nhìn 6 thẻ này: có 4 thẻ outcome. Chúng cho thấy giá trị **có** tới tay người học, nhưng chỉ ở **một nhóm nhỏ**: 105/674 người hoạt động có ít nhất một ngày học được chuẩn bị xong. Trong data **không có thẻ nào đo trực tiếp "hiểu bài"**, xem mục tracking còn thiếu ở Chặng 4.

### B. Theo tính năng
- **Video (bỏ dở ở đâu):** đường "% cặp người × video còn phát tới mốc p% độ dài".
  - Ngay mốc 0% chỉ còn **56,3%**: **1.996/4.931 cặp (40,5%) mở mà không phát giây nào**.
  - Từ khi đã phát, đường gần như phẳng: 52,3% ở mốc 5%, còn 40,1% ở mốc 100%.
  - Kết luận: người học bỏ **trước khi bấm phát**, không phải bỏ giữa bài.
- **Trợ giảng AI, mức chủ động (Chặng 3, bước 7):** cột ngang số tin theo nhãn A trên mẫu 300 tin.
  - Nhóm bị động (`bam_nut` + `dap_ngan` + `coc_loc`) có **133/300 (44,3%)**.
  - Trong 203 tin tự viết (không tính `bam_nut`), **147 tin (72,4%)** ở mức chủ động trở lên (`tu_hoi`, `hoi_sau`, `neu_y_rieng`).
  - Mức sâu (`hoi_sau` + `neu_y_rieng`) có **48/300 (16%)**.
  - Thẻ "dùng trợ giảng AI" **không** tính tin bấm nút. Tin cộc lốc vẫn đang được tính, vì nhãn chỉ có trên mẫu 300 tin.
- **Trợ giảng AI, hỏi ở đâu:** biểu đồ chấm, trục ngang là giây trong phần bài, trục dọc là ngày học. 1.321/2.049 tin có ghi vị trí.
  - **284/846 tin tự viết (34%)** gửi trong 60 giây đầu của phần bài.
  - Tin bấm nút chỉ **9/475 (2%)** rơi vào 60 giây đầu, phần lớn ở khoảng 100–230 giây, đúng lúc slide có câu gợi ý.
  - Tin dồn ở ngày học 1–4; các ngày sau thưa dần.
- **Sổ hiểu bài (từ 17/11):** số người mỗi ngày mở sổ, viết và nhờ nhận xét lần đầu, viết lại sau nhận xét.
  - Mở sổ thường 4–11 người mỗi ngày. Riêng **27/11 vọt lên 45 người**, nhưng chỉ 9 người viết và 7 người viết lại.
  - Nút thắt nằm ở bước **mở sổ → viết**.

### C. Phân nhóm người dùng
Dùng luật nhóm của `4-segments.md`, mẫu số là 674 người hoạt động. Script tính lại ra đúng số của Vỹ:

| Nhóm | Số người | % người hoạt động | Có ≥ 1 video xem hết | Trả lời bạn học AI | Mở sổ | Viết ≥ 1 ý trong sổ |
|---|---:|---:|---:|---:|---:|---:|
| Ghé qua | 365 | 54,2% | 6,3% | 5,8% | 7,4% | 1,1% |
| Học đều | 278 | 41,2% | 56,8% | 7,6% | 25,5% | 5,4% |
| Học chủ động (pro user) | 31 | 4,6% | 87,1% | 64,5% | 48,4% | 19,4% |

Biểu đồ phần C **không** đưa số tin tự viết vào, vì đó là biến dùng để chia nhóm (tránh vòng lặp).

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **40,5% lần mở video không phát giây nào** (1.996/4.931 cặp người × video). Trong các cặp đã phát, 2.095/2.935 (71,4%) xem hết. Đường bỏ dở gần như phẳng sau mốc 5%. Kiểm tay 10 cặp cũng gặp đúng kiểu này: 4/10 cặp xem 0% (#1, #3, #5 chỉ có `video_opened`; #4 tua rồi rời trang) | (a) Người học mở phần bài để lướt mục lục hoặc nhảy sang phần sau mà không bấm phát. (b) Trình phát mất lần ghi đoạn đã xem (16.548 lần ghi trống) | Kiểm xem các cặp "mở mà không phát" có phải mở rồi chuyển phần khác trong vòng 30 giây không. Thêm sự kiện `video_play_clicked`. Trong sản phẩm: thử tự phát khi mở phần bài, rồi đo lại tỷ lệ 40,5% |
| 2 | **Người có trả lời bạn học AI xem hết 57,2% số video đã mở (404/706 cặp, 45 người), người không trả lời chỉ 40,0% (1.691/4.225 cặp, 539 người)** | Bị hỏi ngược giữa video giữ người học theo dõi bài. Nhưng cũng có thể chỉ là người chăm thì làm cả hai: đây là **tương quan**, chưa phải nhân quả | **Giả thuyết 1: dữ liệu ủng hộ, chưa chứng minh.** Bước tiếp: A/B test tần suất bạn học AI hỏi ngược, đo tỷ lệ xem hết và tỷ lệ hỏi lại cùng câu (chỉ số canh chừng) |
| 3 | **Sổ hiểu bài: 36,0% người hoạt động từ 17/11 mở sổ (113/314), nhưng chỉ 8,0% viết (25) và 5,1% viết lại sau nhận xét (16).** Đỉnh 27/11 có 45 người mở, 9 người viết | Mở sổ rồi đóng vì chưa biết viết gì, hoặc thấy không tính vào mức nắm vững (app ghi rõ điều này). Đỉnh 27/11 trùng đợt người học mở lại bài ngày 1, có thể là đợt ôn | **Giả thuyết 2: chưa đủ data.** Người viết sổ tuần 16–22/11 quay lại tuần sau 1/7, người không viết 22/96: nhóm viết quá nhỏ để kết luận. Bước tiếp: gợi ý câu mở đầu ngay trong ô viết, đo lại phễu mở → viết sau 2 tuần |

Giả thuyết ở Bước 1 được kiểm:
- **GT1:** dữ liệu ủng hộ, nhưng mới là tương quan (insight 2).
- **GT2:** chưa đủ data (insight 3).
- **GT3** (hơn một nửa số tin là bị động): **sai** theo đúng định nghĩa đã viết trước, vì bị động chỉ chiếm 133/300 = 44,3% trên mẫu nhãn A (`labels.csv`). Riêng tin bấm nút chiếm 25,6% toàn bộ tin (525/2.049). Nếu gộp thêm `ngoai_bai` (cũng mức 0) thì lên 153/300 = 51%. Nhưng đổi định nghĩa sau khi đã thấy số là lách luật, nên nhóm vẫn giữ kết luận "sai". Ý nghĩa: khi người học đã tự gõ thì phần lớn là hỏi thật (72,4%). Vấn đề của AI là **ít người tự gõ** (262/674), không phải gõ mà hời hợt.
