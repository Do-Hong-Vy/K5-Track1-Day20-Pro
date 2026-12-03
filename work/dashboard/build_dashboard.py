"""Tính metric từ data/ và dựng work/dashboard/dashboard.html (chỉ chứa số đã tổng hợp).

Chạy: python work/dashboard/build_dashboard.py   (từ gốc repo, chỉ cần thư viện chuẩn)
Luật dùng chung (khớp work/2-metrics-dashboard.md):
- Lọc (N1): bỏ 79 tài khoản nhom_lop `dev`, `labcoach-k3`, `(không ghi)` -> 2.036 tài khoản.
- Hoạt động (N2): có dấu vết ở 02/04/05/06/07/08 trên toàn khung dữ liệu.
- Xem hết (N3): cặp người x video, gộp đoạn trùng, phần đã phát >= 80% do_dai_giay.
- Tin tự viết: bỏ câu do nút tự điền ("giải thích giúp mình đoạn này", "vì sao mình chọn sai câu này").
- Quay lại (N5): trong tuần có xem hết / tin tự viết / ý trong sổ; chỉ mở app không tính.
"""
import csv, json, collections as C, datetime as D
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
EXCL_GROUPS = {'dev', 'labcoach-k3', '(không ghi)'}
BUTTON = ('giải thích giúp mình đoạn này', 'vì sao mình chọn sai câu này')
DONE = 0.8
LAUNCH = D.datetime(2026, 11, 17)
VIDEO_START = D.datetime(2026, 10, 6)   # 04 bắt đầu ghi
LAST_FULL_WEEK = D.date(2026, 11, 23)   # tuần 23-29/11; tuần 30/11 chỉ có 1 ngày

def rd(f):
    with open(ROOT / 'data' / f, encoding='utf-8-sig') as fh:
        return list(csv.DictReader(fh))

def ts(s):
    return D.datetime.strptime(s, '%Y-%m-%d %H:%M:%S')

def monday(d):
    d = d.date() if isinstance(d, D.datetime) else d
    return d - D.timedelta(days=d.weekday())

def merged_len(iv):
    tot, cs, ce = 0.0, None, None
    for a, b in sorted(iv):
        if cs is None or a > ce:
            if cs is not None:
                tot += ce - cs
            cs, ce = a, b
        else:
            ce = max(ce, b)
    return tot + (ce - cs if cs is not None else 0)

def covers(iv, x):
    return any(a <= x <= b for a, b in iv)

assert merged_len([(0, 10), (5, 15), (20, 30)]) == 25  # đoạn trùng chỉ tính một lần

learners = rd('01_learners.csv')
excl = {r['ma_hv'] for r in learners if r['nhom_lop'] in EXCL_GROUPS}
keep = lambda rows: [r for r in rows if r['ma_hv'] not in excl]
ses, ve, ch = keep(rd('02_app_sessions.csv')), keep(rd('04_video_events.csv')), keep(rd('05_tutor_chat.csv'))
nb, ne = keep(rd('07_notebook_entries.csv')), keep(rd('08_notebook_events.csv'))
dur = {r['video']: float(r['do_dai_giay']) for r in rd('03_videos.csv') if r['do_dai_giay']}

# ---- hoạt động
first, act_days = {}, C.defaultdict(set)
def touch(u, t):
    if u not in first or t < first[u]:
        first[u] = t
    act_days[u].add(t.date())
for r in ses + ve + ch + ne + keep(rd('06_ai_classmate_messages.csv')):
    touch(r['ma_hv'], ts(r['thoi_diem_vn']))
for r in nb:
    touch(r['ma_hv'], ts(r['tao_luc_vn']))
active = set(first)

# ---- video: thời điểm cặp người x video đạt 90%
seg, done_at, opened = C.defaultdict(list), {}, set()
ended = set()
for r in sorted(ve, key=lambda r: r['thoi_diem_vn']):
    p = (r['ma_hv'], r['video'])
    if r['su_kien'] == 'video_opened':
        opened.add(p)
    if r['su_kien'] == 'video_ended':
        ended.add(p)
    if r['cac_doan_da_xem'] and r['video'] in dur:
        L = dur[r['video']]
        for s in r['cac_doan_da_xem'].split(';'):
            a, b = (float(x) for x in s.split('-'))
            seg[p].append((max(0, a), min(L, b)))
        if p not in done_at and merged_len(seg[p]) / L >= DONE:
            done_at[p] = (ts(r['thoi_diem_vn']), int(r['ngay_hoc']))
pairs = {p for p in opened if p[1] in dur}
cov = {p: merged_len(seg[p]) / dur[p[1]] for p in pairs}

# ---- chat
# khớp luật bam_nut ở 3-labeling/prompt.md: "Vì sao..." phải đúng nguyên câu (T01943 gõ thêm chữ -> tự viết)
is_btn = lambda r: r['cau_hoc_vien_viet'].strip().lower().startswith(BUTTON[0]) or \
    r['cau_hoc_vien_viet'].strip().lower() == BUTTON[1] + '?'
self_msgs = [r for r in ch if not is_btn(r)]

# ---- tự xử lý nội dung (tin tự viết hoặc ý trong sổ), theo (người, ngày học)
selfproc = {}
for u, t, n in [(r['ma_hv'], ts(r['thoi_diem_vn']), r['ngay_hoc']) for r in self_msgs] + \
               [(r['ma_hv'], ts(r['tao_luc_vn']), r['ngay_hoc']) for r in nb]:
    k = (u, int(n))
    selfproc[k] = min(selfproc.get(k, t), t)
watched = {}
for (u, v), (t, n) in done_at.items():
    k = (u, n)
    watched[k] = min(watched.get(k, t), t)
prepared = {k: max(watched[k], selfproc[k]) for k in watched.keys() & selfproc.keys()}  # North Star

# ---- KPI 1 · North Star theo tuần
ns_week = C.Counter(monday(t) for t in prepared.values())
weeks = sorted(w for w in ns_week if w <= LAST_FULL_WEEK)
ns_users = {u for u, _ in prepared}

# ---- KPI 2 · Activation (chỉ người có dấu vết đầu tiên từ 06/10, khi 04 đã ghi)
first_prep = {}
for (u, _), t in prepared.items():
    first_prep[u] = min(first_prep.get(u, t), t)
cohort = [u for u in active if first[u] >= VIDEO_START]
activated = [u for u in cohort if u in first_prep and first_prep[u] - first[u] <= D.timedelta(days=7)]
cohort_alt_any = [u for u in active if u in first_prep]  # phương án bỏ: không giới hạn thời gian

# ---- KPI 3 · Retention tuần 1, 2 (quay lại = hành vi core)
core_weeks = C.defaultdict(set)
for (u, v), (t, n) in done_at.items():
    core_weeks[u].add(monday(t))
for r in self_msgs:
    core_weeks[r['ma_hv']].add(monday(ts(r['thoi_diem_vn'])))
for r in nb:
    core_weeks[r['ma_hv']].add(monday(ts(r['tao_luc_vn'])))
any_weeks = {u: {monday(d) for d in ds} for u, ds in act_days.items()}
def retention(k, weeks_of):
    den = [u for u in activated if monday(first_prep[u]) + D.timedelta(weeks=k) <= LAST_FULL_WEEK]
    num = [u for u in den if monday(first_prep[u]) + D.timedelta(weeks=k) in weeks_of[u]]
    return len(num), len(den)
ret = {k: retention(k, core_weeks) for k in (1, 2)}
ret_alt = {k: retention(k, any_weeks) for k in (1, 2)}  # phương án bỏ: có dấu vết bất kỳ

# ---- KPI 4 · Video xem hết (trước / sau 17/11 theo lần mở đầu tiên)
first_open = {}
for r in ve:
    if r['su_kien'] == 'video_opened':
        p = (r['ma_hv'], r['video']); t = ts(r['thoi_diem_vn'])
        first_open[p] = min(first_open.get(p, t), t)
def rate(ps):
    ps = list(ps)
    return sum(cov[p] >= DONE for p in ps), len(ps)
vid_all = rate(pairs)
vid_pre = rate(p for p in pairs if first_open[p] < LAUNCH)
vid_post = rate(p for p in pairs if first_open[p] >= LAUNCH)
vid_ended_alt = (len(ended & pairs), len(pairs))

# ---- KPI 5 · Dùng trợ giảng AI (tự viết) / người hoạt động
ai_self_users = {r['ma_hv'] for r in self_msgs}
ai_any_users = {r['ma_hv'] for r in ch}
repeat = [r for r in ch if r['lan_hoi_thu_ve_cung_cau'] != '']
guard = (sum(int(r['lan_hoi_thu_ve_cung_cau']) >= 2 for r in repeat), len(repeat))
btn_share = (len(ch) - len(self_msgs), len(ch))

# ---- KPI 6 · Sổ hiểu bài (mẫu số: hoạt động từ 17/11)
active_post = {u for u, ds in act_days.items() if max(ds) >= LAUNCH.date()}
nb_open = {r['ma_hv'] for r in ne if r['su_kien'] == 'so_hieu_bai_opened'} & active_post
nb_write = {r['ma_hv'] for r in nb} & active_post
nb_rewrite = {r['ma_hv'] for r in nb if r['so_lan_nho_nhan_xet'] and int(r['so_lan_nho_nhan_xet']) >= 2} & active_post

# ---- Phần B · Video bỏ dở: % cặp người x video còn phát tới mốc p% độ dài
marks = list(range(0, 101, 5))
dropoff = [round(100 * sum(covers(seg[p], dur[p[1]] * min(m, 99.5) / 100) for p in pairs) / len(pairs), 1) for m in marks]

# ---- Phần B · Trợ giảng AI: vị trí hỏi trong bài (giây) x ngày học
scatter = {'tu_viet': [], 'bam_nut': []}
for r in ch:
    if r['vi_tri_trong_video_giay']:
        scatter['bam_nut' if is_btn(r) else 'tu_viet'].append([round(float(r['vi_tri_trong_video_giay'])), int(r['ngay_hoc'])])
pos_known = sum(len(v) for v in scatter.values())

# ---- Phần B · Sổ hiểu bài theo ngày từ 17/11
days = [LAUNCH.date() + D.timedelta(days=i) for i in range(14)]
nb_daily = {'mo_so': [], 'viet': [], 'viet_lai': []}
for d in days:
    nb_daily['mo_so'].append(len({r['ma_hv'] for r in ne if r['su_kien'] == 'so_hieu_bai_opened' and ts(r['thoi_diem_vn']).date() == d}))
    nb_daily['viet'].append(len({r['ma_hv'] for r in ne if r['su_kien'] == 'so_hieu_bai_reviewed' and r['lan_nho_nhan_xet'] == '1' and ts(r['thoi_diem_vn']).date() == d}))
    nb_daily['viet_lai'].append(len({r['ma_hv'] for r in ne if r['su_kien'] == 'so_hieu_bai_reviewed' and r['lan_nho_nhan_xet'] not in ('', '1') and ts(r['thoi_diem_vn']).date() == d}))

# ---- Kiểm giả thuyết 1: trả lời bạn học AI vs tỷ lệ xem hết (theo người)
repliers = {r['ma_hv'] for r in self_msgs if r['kieu'] == 'reply'}
def user_rate(us):
    ps = [p for p in pairs if p[0] in us]
    return rate(ps)
viewers = {p[0] for p in pairs}
h1 = {'tra_loi_ban_hoc_AI': user_rate(viewers & repliers), 'khong_tra_loi': user_rate(viewers - repliers),
      'n_nguoi': [len(viewers & repliers), len(viewers - repliers)]}

# ---- Kiểm giả thuyết 2: viết sổ tuần 16-22/11 -> quay lại tuần 23-29/11
w1, w2 = D.date(2026, 11, 16), D.date(2026, 11, 23)
base = {u for u in active if w1 in core_weeks[u]}
writers = {r['ma_hv'] for r in nb if monday(ts(r['tao_luc_vn'])) == w1} & base
def back(us):
    return sum(w2 in core_weeks[u] for u in us), len(us)
h2 = {'viet_so': back(writers), 'khong_viet_so': back(base - writers)}

# ---- Phần C · Phân nhóm (luật của Vỹ, 4-segments.md); ngày hoạt động theo N5: 02/04/05/08
seg_days = C.defaultdict(set)
for r in ses + ve + ch + ne:
    seg_days[r['ma_hv']].add(r['thoi_diem_vn'][:10])
n_done = C.Counter(p[0] for p in pairs if cov[p] >= DONE)
n_self = C.Counter(r['ma_hv'] for r in self_msgs)
n_idea = C.Counter(r['ma_hv'] for r in nb)
def segment(u):
    d = len(seg_days[u])
    if d >= 4 and (n_self[u] >= 10 or (n_self[u] >= 5 and n_idea[u] >= 2)):
        return 'Học chủ động (pro user)'
    return 'Học đều' if d >= 3 or n_done[u] >= 3 else 'Ghé qua'
seg_of = {u: segment(u) for u in active}
nb_opened_any = {r['ma_hv'] for r in ne if r['su_kien'] == 'so_hieu_bai_opened'}
seg_order = ['Ghé qua', 'Học đều', 'Học chủ động (pro user)']
segC = {}
for s in seg_order:
    us = [u for u in active if seg_of[u] == s]
    share = lambda pred: round(100 * sum(map(pred, us)) / len(us), 1)
    segC[s] = {'so_nguoi': len(us), 'pct_nguoi': round(100 * len(us) / len(active), 1),
               'pct_co_video_xem_het': share(lambda u: n_done[u] >= 1),
               'pct_tra_loi_ban_hoc_AI': share(lambda u: u in repliers),
               'pct_mo_so': share(lambda u: u in nb_opened_any),
               'pct_viet_so': share(lambda u: n_idea[u] >= 1)}

# ---- Chặng 3 · phân bố nhãn A trên mẫu 300 tin (labels.csv của Vỹ, Prompt v2)
with open(ROOT / 'work' / '3-labeling' / 'labels.csv', encoding='utf-8-sig') as fh:
    labA = C.Counter(r['nhan_A'] for r in csv.DictReader(fh))
A_ORDER = ['coc_loc', 'ngoai_bai', 'bam_nut', 'dap_ngan', 'tu_hoi', 'hoi_sau', 'neu_y_rieng']

pct = lambda a, b: round(100 * a / b, 1) if b else None
M = {
    'loc': {'bo_tai_khoan': len(excl), 'tong_tai_khoan': len(learners), 'nguoi_hoat_dong': len(active),
            'khong_co_dau_vet': len(learners) - len(excl) - len(active)},
    'north_star': {'theo_tuan': {str(w): ns_week[w] for w in weeks}, 'tong': len(prepared), 'so_nguoi': len(ns_users)},
    'activation': {'dat': len(activated), 'mau_so': len(cohort), 'pct': pct(len(activated), len(cohort)),
                   'phuong_an_bo_khong_gioi_han_7_ngay': [len(cohort_alt_any), len(active)]},
    'retention': {f'tuan_{k}': {'quay_lai': ret[k][0], 'mau_so': ret[k][1], 'pct': pct(*ret[k]),
                                'phuong_an_bo_dau_vet_bat_ky_pct': pct(*ret_alt[k])} for k in ret},
    'video': {'xem_het': vid_all, 'pct': pct(*vid_all), 'truoc_17_11': pct(*vid_pre), 'tu_17_11': pct(*vid_post),
              'phuong_an_bo_video_ended_pct': pct(*vid_ended_alt), 'so_video_thieu_do_dai': 130 - len(dur)},
    'ai': {'tu_viet_nguoi': len(ai_self_users), 'ke_ca_bam_nut_nguoi': len(ai_any_users), 'mau_so': len(active),
           'pct_tu_viet': pct(len(ai_self_users), len(active)), 'pct_ke_ca_bam_nut': pct(len(ai_any_users), len(active)),
           'ti_le_tin_bam_nut': pct(*btn_share), 'tin': btn_share},
    'guardrail_hoi_lai': {'so_tin_lan_2_tro_len': guard[0], 'mau_so': guard[1], 'pct': pct(*guard),
                          'p90_do_tre_ms': sorted(int(r['do_tre_ms']) for r in ch if r['do_tre_ms'])[int(0.9 * sum(1 for r in ch if r['do_tre_ms']))]},
    'so_hieu_bai': {'mau_so_hoat_dong_tu_17_11': len(active_post), 'mo_so': len(nb_open), 'viet': len(nb_write), 'viet_lai': len(nb_rewrite),
                    'pct_mo': pct(len(nb_open), len(active_post)), 'pct_viet': pct(len(nb_write), len(active_post)),
                    'pct_viet_lai': pct(len(nb_rewrite), len(active_post))},
    'B_video_bo_do': {'moc_pct': marks, 'pct_cap_con_phat': dropoff, 'so_cap': len(pairs)},
    'B_ai_scatter': scatter, 'B_ai_co_vi_tri': [pos_known, len(ch)],
    'B_ai_60s': {k: [sum(x < 60 for x, _ in v), len(v)] for k, v in scatter.items()},
    'B_video_khong_phat': [sum(cov[p] == 0 for p in pairs), len(pairs)],
    'N3_lech': {'ended_nhung_duoi_nguong': sum(1 for p in pairs if p in ended and cov[p] < DONE),
                'dat_nguong_khong_ended': sum(1 for p in pairs if p not in ended and cov[p] >= DONE)},
    'B_so_theo_ngay': {'ngay': [d.strftime('%d/%m') for d in days], **nb_daily},
    'H1': h1, 'H2': h2,
    'C_phan_nhom': segC,
    'B_nhan_A': {'nhan': A_ORDER, 'so_tin': [labA[k] for k in A_ORDER], 'tong': sum(labA.values()),
                 'bi_dong': labA['bam_nut'] + labA['dap_ngan'] + labA['coc_loc'],
                 'chu_dong_tren_tu_viet': [labA['tu_hoi'] + labA['hoi_sau'] + labA['neu_y_rieng'], sum(labA.values()) - labA['bam_nut']]},
}
(OUT / 'metrics.json').write_text(json.dumps(M, ensure_ascii=False, indent=1, default=str), encoding='utf-8')
html = (OUT / 'template.html').read_text(encoding='utf-8').replace('/*__DATA__*/null', json.dumps(M, ensure_ascii=False, default=str))
(OUT / 'dashboard.html').write_text(html, encoding='utf-8')
print(json.dumps({k: v for k, v in M.items() if not k.startswith('B_')}, ensure_ascii=False, indent=1, default=str))
