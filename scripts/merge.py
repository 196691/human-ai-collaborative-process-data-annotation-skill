#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""合并：读内部切片标注，拼回作品级，出交付五件。

用法：
  python merge.py --workdir <作品目录> --work <内部工作目录>

产物（作品目录下）：
  标注结果_JSON版.json / 标注结果_MD版.md / 标签表格.csv / 标注报告.md / 质量参考评定报告（APDE）.md
"""
import argparse, json, os, re, csv, collections, datetime, sys, glob

KEYS = ['灵感引入', '假设推演', '纠错纠偏', '犹豫权衡', '决策定论']
SW = {'灵感引入': 22, '假设推演': 12, '纠错纠偏': 12, '犹豫权衡': 22, '决策定论': 6, '双标签': 20, '稀有': 6}
SB = {'灵感引入': 0.15, '假设推演': 0.35, '纠错纠偏': 0.35, '犹豫权衡': 0.15, '决策定论': 0.40, '双标签': 0.40}

def rno(s):
    m = re.search(r'(\d+)', str(s))
    return int(m.group(1)) if m else 0

def jload(p):
    return json.load(open(p, encoding='utf-8-sig'))

def load_data(data):
    full = os.path.join(data, '完整版')
    q = os.path.join(data, '切片版')
    if os.path.isdir(full):
        fs = sorted([f for f in os.listdir(full) if f.endswith('.json')])
        if fs:
            return jload(os.path.join(full, fs[0])), '完整版'
    if os.path.isdir(q):
        rounds = []
        for f in sorted([f for f in os.listdir(q) if f.endswith('.json')], key=rno):
            rounds += jload(os.path.join(q, f))
        return rounds, '切片版'
    root_full = os.path.join(data, '完整版.json')
    if os.path.exists(root_full):
        return jload(root_full), '完整版'
    fs = sorted([f for f in os.listdir(data) if f.endswith('.json') and not f.startswith('_')], key=rno)
    if fs:
        rounds = []
        for f in fs:
            rounds += jload(os.path.join(data, f))
        return rounds, '切片版'
    p = os.path.join(data, '完整版.json')
    return (jload(p) if os.path.exists(p) else []), '完整版'


def load_ann(adir, stem):
    """读一段的标注，支持三种写法：
       <stem>_标注.json        单个数组
       <stem>_标注.jsonl       每行一条（可分批追加）
       <stem>_标注.part*.json  分块，按序号拼
    """
    files = []
    p1 = os.path.join(adir, stem + '_标注.json')
    if os.path.exists(p1):
        files.append(p1)
    p2 = os.path.join(adir, stem + '_标注.jsonl')
    if os.path.exists(p2):
        files.append(p2)
    parts = glob.glob(os.path.join(adir, stem + '_标注.part*'))
    files += sorted(parts, key=lambda x: rno(os.path.basename(x)) if rno(os.path.basename(x)) else 0)
    if not files:
        return None
    rows = []
    for f in files:
        if f.lower().endswith('.jsonl'):
            for line in open(f, encoding='utf-8-sig'):
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
        else:
            d = jload(f)
            rows.extend(d if isinstance(d, list) else d.get('轮次标注', []))
    return rows

def length_factor(L):
    if L >= 100:
        return 1.00 + (L - 100) * 0.0008 if L <= 1000 else 1.72 + (L - 1000) * 0.00007
    if L >= 50: return 1.00
    if L >= 30: return 1.00 - (50 - L) * 0.01
    if L >= 20: return 0.80 - (30 - L) * 0.02
    return 0.60 - (20 - L) * 0.03

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workdir', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--allow-bad-length', action='store_true')
    args = ap.parse_args()
    wd, work = args.workdir, args.work
    wname = re.sub(r'（已完成标注）$', '', os.path.basename(os.path.normpath(wd)))
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    rounds, form = load_data(os.path.join(wd, '原始数据'))
    total = len(rounds)
    if total == 0:
        print('[错误] 原始数据为空：%s' % os.path.join(wd, '原始数据'))
        sys.exit(2)
    chars = sum(len(str(r.get('用户输入') or '')) + len(str(r.get('AI思考') or '')) + len(str(r.get('AI回答') or ''))
                for r in rounds)
    stamp = [r.get('时间戳') for r in rounds if r.get('时间戳')]
    start, end = (stamp[0], stamp[-1]) if stamp else ('', '')
    by_round = {r['轮次']: r for r in rounds}
    drafts = 0
    for sub in ('定稿', '定稿（合定共同定稿）'):
        d = os.path.join(wd, '原始数据', sub)
        if os.path.isdir(d):
            drafts += len([f for f in os.listdir(d) if not f.startswith('.')])
    drafts += len([f for f in os.listdir(os.path.join(wd, '原始数据'))
                   if f.lower().endswith(('.docx', '.doc'))])

    if drafts == 0:
        print('[警告] 原始数据里未发现定稿文件（定稿不参与标注，但应留档）')
    # 分段清单（从内部工作目录）
    sdir = os.path.join(work, '切片')
    adir = os.path.join(work, '分片标注')
    slices = []
    for f in sorted(os.listdir(sdir)) if os.path.isdir(sdir) else []:
        m = re.match(r'.*_(R\d+)-(R\d+)\.md$', f)
        if m:
            slices.append((f[:-3], m.group(1), m.group(2)))

    if not slices:
        print('[错误] 找不到分段文件：%s' % sdir)
        print('       请先运行 prepare.py 生成分段，再跑 merge.py。')
        sys.exit(2)

    merged, missing, dup = {}, [], []
    for stem, a, b in slices:
        try:
            rows = load_ann(adir, stem)
            if rows is None:
                missing.append(stem); continue
        except Exception as e:
            missing.append('%s(%s)' % (stem, e)); continue
        for row in rows:
            k = str(row.get('轮次', '')).strip()
            if not k: continue
            if k in merged: dup.append(k)
            merged[k] = row

    if missing:
        print('[错误] 以下分段缺少标注文件：%s' % '、'.join(missing[:10]))
        sys.exit(2)

    expect = set()
    for _, a, b in slices:
        expect |= {'R%d' % i for i in range(rno(a), rno(b) + 1)}
    got = set(merged)
    lack = sorted(expect - got, key=rno)
    extra = sorted(got - expect, key=rno)
    if len(got) != total or lack:
        print('[错误] 标注条数与轮数不符：标注 %d 条 / 轮数 %d 轮，缺 %s' % (
            len(got), total, '、'.join(lack[:10]) or '—'))
        sys.exit(2)
    ordered = [merged[k] for k in sorted(got, key=rno)]
    labels = {r['轮次']: [x for x in r.get('标签', []) if x in KEYS] for r in ordered}
    labeled = sum(1 for v in labels.values() if v)
    if labeled == 0:
        print('[错误] 有标签轮数为 0：标注内容为空或未写入，拒绝交付。')
        sys.exit(2)
    counts = {k: sum(1 for v in labels.values() if k in v) for k in KEYS}
    dist = collections.Counter(len(v) for v in labels.values())
    dbl, tri, quad, five = dist.get(2, 0), dist.get(3, 0), dist.get(4, 0), dist.get(5, 0)
    bad_len = 0
    for r in ordered:
        ls = labels[r['轮次']]
        if not ls: continue
        if not (50 <= len(r.get('简介', '')) <= 150): bad_len += 1
        for v in (r.get('理由') or {}).values():
            if not (50 <= len(v) <= 100): bad_len += 1

    if bad_len and not args.allow_bad_length:
        print('[错误] 有 %d 处字数越界（简介须 50–150、理由须 50–100）。' % bad_len)
        print('       修正后重跑；确需放行加 --allow-bad-length。')
        sys.exit(2)

    sp = {k: min(counts[k] / (total * SB[k]), 1) * SW[k] for k in KEYS}
    sp['双标签'] = min(dbl / (total * SB['双标签']), 1) * SW['双标签']
    sp['稀有'] = min(tri * 1 + quad * 2 + five * 3, SW['稀有'])
    base = sum(sp.values()); kf = length_factor(total); delta = base * (kf - 1); sc = base + delta

    # 1) 标注结果_JSON版.json
    obj = {'作品': wname, '形态': form, '轮数': total, '字数': chars, '起': start, '止': end,
           '有标签轮数': labeled, '标签计数': counts,
           '标签数分布': {str(i): dist.get(i, 0) for i in range(6)},
           '长度系数': round(kf, 4), '总分': round(sc, 1), '轮次标注': ordered}
    json.dump(obj, open(os.path.join(wd, '标注结果_JSON版.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

    # 2) 标注结果_MD版.md
    md = ['# %s · 标注结果' % wname, '',
          '> %d 轮；有标签 %d 轮；标签 %d 个' % (total, labeled, sum(len(v) for v in labels.values())), '']
    for r in ordered:
        ls = labels[r['轮次']]
        if not ls:
            md += ['## %s｜无' % r['轮次'], '']; continue
        md.append('## %s｜%s' % (r['轮次'], '｜'.join(ls)))
        if r.get('简介'): md.append('- 简介：%s' % r['简介'])
        md.append('- 理由：')
        for k in ls:
            md.append('  - %s：%s' % (k, (r.get('理由') or {}).get(k, '')))
        md.append('')
    open(os.path.join(wd, '标注结果_MD版.md'), 'w', encoding='utf-8').write('\n'.join(md))

    # 3) 标签表格.csv
    with open(os.path.join(wd, '标签表格.csv'), 'w', encoding='utf-8-sig', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['轮次'] + KEYS + ['标签数', '标签', '简介', '人的话'])
        for r in ordered:
            ls = labels[r['轮次']]
            human = (by_round.get(r['轮次'], {}).get('用户输入') or '').replace('\n', ' ')[:120]
            w.writerow([r['轮次']] + [1 if k in ls else 0 for k in KEYS] +
                       [len(ls), '｜'.join(ls), r.get('简介', ''), human])

    # 4) 标注报告.md（照治理报告骨架）
    code = 'W' + re.match(r'作品([\d\-]+)', wname).group(1) if re.match(r'作品([\d\-]+)', wname) else ''
    rep = ['# 标注报告 · %s' % wname, '', '## 总览', '',
           '| 项 | 值 |', '|---|---|',
           '| 作品编号 | %s |' % code,
           '| 作品名称 | %s |' % wname,
           '| 轮数 | %d |' % total,
           '| 字数 | %s |' % format(chars, ','),
           '| 起点 | %s |' % (start or ''),
           '| 终点 | %s |' % (end or ''),
           '| 定稿 | %d 份 |' % drafts,
           '| 有标签轮 | %d（%.1f%%） |' % (labeled, labeled / total * 100 if total else 0),
           '| 标签总数 | %d |' % sum(len(v) for v in labels.values()),
           '| 总分 | %.1f |' % sc, '',
           '## 标注范围', '',
           '- 轮次：%s–%s（共 %d 轮）' % (rounds[0]['轮次'] if rounds else '—', rounds[-1]['轮次'] if rounds else '—', total),
           '- 标签：灵感引入／假设推演／纠错纠偏／犹豫权衡／决策定论，每轮 0–5 个',
           '- 判定只依据【人】的发言；【思】【答】仅作上下文', '',
           '## 五类结果', '',
           '| 标签 | 轮数 | 密度 |', '|---|---|---|']
    for k in KEYS:
        rep.append('| %s | %d | %.2f%% |' % (k, counts[k], counts[k] / total * 100 if total else 0))
    rep += ['', '## 需要说明的', '',
            '- 无标签轮 %d（%.1f%%）：纯寒暄、纯解释、纯贴稿、纯确认。' % (total - labeled, (total - labeled) / total * 100 if total else 0),
            '- 多标签轮（≥2）：%d 轮；其中 ≥4 标签 %d 轮。' % (dbl + tri + quad + five, quad + five),
            '- 贴稿轮：整段贴入的稿件本身不打标签，只看贴稿之后人说的话。',
            '- 字数越界条目：%d。' % bad_len,
            '- 未改动原文；原始数据原样保留在 `原始数据/`。',
            ('- **未发现定稿文件**（定稿不参与标注，仅作留档）。' if drafts == 0 else '- 定稿：%d 份，未参与标注。' % drafts), '',
            '## 参数', '', '```json',
            json.dumps({'规则版本': 'V7.3', '标签数': 5, '每轮上限': 5,
                        '分批上限': 100, '评分版本': 'V3', '定稿进标注窗口': False},
                       ensure_ascii=False, indent=2), '```', '',
            '## 核对', '',
            '- 标注条数：%d ＝ 轮数：%d' % (len(ordered), total),
            '- 标签表格行数：%d' % len(ordered),
            '- 缺轮次：%s；重复轮次：%s；多余轮次：%s' % (lack[:5] or '无', dup[:5] or '无', extra[:5] or '无'),
            '- 生成时间：%s' % now, '']
    open(os.path.join(wd, '标注报告.md'), 'w', encoding='utf-8').write('\n'.join(rep))

    # 5) 质量参考评定报告（APDE）.md
    q = ['# %s · 质量参考评定报告（APDE）' % wname, '',
         '## 一、基本信息', '',
         '| 项 | 值 |', '|---|---|',
         '| 总轮数 | %d |' % total,
         '| 总字数 | %s |' % format(chars, ','),
         '| 有标签轮 | %d（%.1f%%） |' % (labeled, labeled / total * 100 if total else 0),
         '| 无标签轮 | %d（%.1f%%） |' % (total - labeled, (total - labeled) / total * 100 if total else 0),
         '| 标签总数 | %d |' % sum(len(v) for v in labels.values()), '',
         '## 二、标签数分布', '', '| 标签数 | 轮数 | 占比 |', '|---|---|---|']
    for i in range(6):
        c = dist.get(i, 0)
        q.append('| %d | %d | %.1f%% |' % (i, c, c / total * 100 if total else 0))
    q += ['', '## 三、五类分布', '', '| 标签 | 轮数 | 占有标签轮 | 密度 |', '|---|---|---|---|']
    for k in KEYS:
        c = counts[k]
        q.append('| %s | %d | %.1f%% | %.2f%% |' % (k, c, c / labeled * 100 if labeled else 0,
                                                    c / total * 100 if total else 0))
    q += ['', '## 四、评分（V3）', '', '| 分项 | 得分 | 满分 |', '|---|---|---|',
          '| 灵感 | %.1f | 22 |' % sp['灵感引入'],
          '| 推演 | %.1f | 12 |' % sp['假设推演'],
          '| 纠错 | %.1f | 12 |' % sp['纠错纠偏'],
          '| 权衡 | %.1f | 22 |' % sp['犹豫权衡'],
          '| 定论 | %.1f | 6 |' % sp['决策定论'],
          '| 双标签 | %.1f | 20 |' % sp['双标签'],
          '| 稀有 | %.1f | 6 |' % sp['稀有'],
          '| **基础分** | **%.1f** | 100 |' % base, '',
          '- 长度系数：%.3f' % kf, '- 浮动分：%+.1f' % delta,
          '- **总分：%.1f**' % sc, '']
    open(os.path.join(wd, '质量参考评定报告（APDE）.md'), 'w', encoding='utf-8').write('\n'.join(q))

    print('%s | 轮 %d | 有标签 %d | 标签 %d | 总分 %.1f | 缺片 %s | 缺轮 %s' % (
        wname, total, labeled, sum(len(v) for v in labels.values()), sc, missing or '无', lack[:5] or '无'))

if __name__ == '__main__':
    main()
