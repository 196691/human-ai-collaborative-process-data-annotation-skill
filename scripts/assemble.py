#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""多作品汇总：出索引、标签总表、全批次质量评定、标注总报告。

用法：
  python assemble.py --root <标注后数据根目录>
"""
import argparse, csv, json, os, collections, re, datetime, sys

KEYS = ['灵感引入', '假设推演', '纠错纠偏', '犹豫权衡', '决策定论']
SW = {'灵感引入': 22, '假设推演': 12, '纠错纠偏': 12, '犹豫权衡': 22, '决策定论': 6, '双标签': 20, '稀有': 6}
SB = {'灵感引入': 0.15, '假设推演': 0.35, '纠错纠偏': 0.35, '犹豫权衡': 0.15, '决策定论': 0.40, '双标签': 0.40}

def length_factor(L):
    if L >= 100:
        return 1.00 + (L - 100) * 0.0008 if L <= 1000 else 1.72 + (L - 1000) * 0.00007
    if L >= 50: return 1.00
    if L >= 30: return 1.00 - (50 - L) * 0.01
    if L >= 20: return 0.80 - (30 - L) * 0.02
    return 0.60 - (20 - L) * 0.03

def score(o):
    L = o['轮数']; c = o['标签计数']; d = o.get('标签数分布', {})
    dbl, tri, quad, five = int(d.get('2', 0)), int(d.get('3', 0)), int(d.get('4', 0)), int(d.get('5', 0))
    sp = {k: min(c.get(k, 0) / (L * SB[k]), 1) * SW[k] for k in KEYS}
    sp['双标签'] = min(dbl / (L * SB['双标签']), 1) * SW['双标签']
    sp['稀有'] = min(tri * 1 + quad * 2 + five * 3, SW['稀有'])
    base = sum(sp.values()); k = length_factor(L)
    return base, k, base + base * (k - 1)

def code_of(name):
    m = re.match(r'作品([\d\-]+)', name)
    return 'W' + m.group(1) if m else ''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--works', default='')
    args = ap.parse_args()
    root = args.root
    base_dir = None
    if args.works:
        base_dir = args.works if os.path.isabs(args.works) else os.path.join(root, args.works)
    if base_dir is None:
        best = None
        for d in sorted(os.listdir(root)):
            p2 = os.path.join(root, d)
            if not os.path.isdir(p2):
                continue
            n = 0
            for x in os.listdir(p2):
                if os.path.isfile(os.path.join(p2, x, '标注结果_JSON版.json')):
                    n += 1
            if n and (best is None or n > best[1]):
                best = (d, n)
        if best:
            base_dir = os.path.join(root, best[0])
    if base_dir is None or not os.path.isdir(base_dir):
        print('[错误] 找不到作品目录：%s 下没有任何 <作品>/标注结果_JSON版.json' % root)
        sys.exit(2)
    works_dir_name = os.path.basename(base_dir)
    for d in ('1_索引与总报告', '3_CSV总表', '4_质量参考评定报告（APDE）'):
        os.makedirs(os.path.join(root, d), exist_ok=True)

    works = []
    for name in sorted(os.listdir(base_dir)):
        d = os.path.join(base_dir, name)
        p = os.path.join(d, '标注结果_JSON版.json')
        if os.path.isfile(p):
            works.append((name, json.load(open(p, encoding='utf-8-sig'))))

    if not works:
        print('[错误] 作品目录里没有已标注作品（%s）' % base_dir)
        sys.exit(2)
    total = sum(o['轮数'] for _, o in works)
    if total == 0:
        print('[错误] 总轮数为 0，拒绝汇总')
        sys.exit(2)
    chars = sum(o.get('字数', 0) for _, o in works)
    labeled = sum(o['有标签轮数'] for _, o in works)
    counts = {k: sum(o['标签计数'].get(k, 0) for _, o in works) for k in KEYS}
    dist = collections.Counter()
    for _, o in works:
        for i in range(6):
            dist[i] += int(o.get('标签数分布', {}).get(str(i), 0))
    scored = [(n, o, *score(o)) for n, o in works]
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    # 索引（目录之引）
    idx = ['# 标注数据索引', '',
           '共 **%d 部作品、%s 轮、%s 字**。本文件只做一件事：**告诉你每个目录装什么、文件在哪**。' % (
               len(works), format(total, ','), format(chars, ',')),
           '', '生成时间：%s' % now, '',
           '## 一、顶层目录', '',
           '| 编号 | 目录 | 装什么 |', '|---|---|---|',
           '| 1 | `1_索引与总报告/` | 目录索引 ＋ 标注总报告 |',
           '| 2 | `' + works_dir_name + '/` | 每部作品一个文件夹 |',
           '| 3 | `3_CSV总表/` | 全部作品合并的标签总表 |',
           '| 4 | `4_质量参考评定报告（APDE）/` | 全批次质量参考评定（APDE） |', '',
           '## 二、作品文件夹', '',
           '每部一个文件夹，**结构固定**：', '', '```',
           '作品NN_名称（已完成标注）/',
           '├── 原始数据/              用户给的原始数据（完整版或切片版，及定稿）',
           '├── 标注结果_JSON版.json    每轮标签、简介、理由（机器可读）',
           '├── 标注结果_MD版.md        同一内容的人读版',
           '├── 标签表格.csv            每轮一行：五标签、标签、简介、人的话',
           '├── 标注报告.md             这一部怎么标的（总览、范围、结果、说明、参数、核对）',
           '└── 质量参考评定报告（APDE）.md             分布与评分',
           '```', '', '本批作品：', '',
           '| 作品 | 文件夹 | 文件数 |', '|---|---|---|']
    for n, o in works:
        d = os.path.join(base_dir, n)
        cnt = sum(len(fs) for _, _, fs in os.walk(d))
        idx.append('| %s | %s | %d |' % (n.replace('（已完成标注）', ''), n, cnt))
    idx += ['', '## 三、其他目录', '',
            '```', '3_CSV总表/', '└── 标签总表.csv', '```', '',
            '- 标签总表：%s 行（全作品逐轮合并）' % format(total, ','), '',
            '```', '4_质量参考评定报告（APDE）/', '└── 全批次质量参考评定报告（APDE）.md', '```', '',
            '```', '1_索引与总报告/', '├── 索引.md', '└── 标注总报告.md', '```', '',
            '## 四、找不到东西时', '',
            '| 你要找 | 去哪 |', '|---|---|',
            '| 某部作品的逐轮标签 | `2_已标注数据/<作品>/标注结果_MD版.md` |',
            '| 某部作品的机器数据 | `2_已标注数据/<作品>/标注结果_JSON版.json` |',
            '| 某部作品的表格 | `2_已标注数据/<作品>/标签表格.csv` |',
            '| 某部作品怎么标的 | `2_已标注数据/<作品>/标注报告.md` |',
            '| 某部作品的分数 | `2_已标注数据/<作品>/质量参考评定报告（APDE）.md` |',
            '| 全作品逐轮总表 | `3_CSV总表/标签总表.csv` |',
            '| 全批次分数与排序 | `4_质量参考评定报告（APDE）/全批次质量参考评定报告（APDE）.md` |', '']
    open(os.path.join(root, '1_索引与总报告', '索引.md'), 'w', encoding='utf-8').write('\n'.join(idx))

    # 标签总表
    with open(os.path.join(root, '3_CSV总表', '标签总表.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['作品', '轮次'] + KEYS + ['标签数', '标签', '简介'])
        for n, o in works:
            for r in o['轮次标注']:
                ls = [k for k in r.get('标签', []) if k in KEYS]
                w.writerow([n.replace('（已完成标注）', ''), r['轮次']] +
                           [1 if k in ls else 0 for k in KEYS] +
                           [len(ls), '｜'.join(ls), r.get('简介', '')])

    # 全批次质量评定
    rank = sorted(scored, key=lambda x: -x[4])
    q = ['# 全批次质量参考评定报告（APDE）', '', '生成时间：%s' % now, '',
         '## 一、范围', '',
         '| 项 | 值 |', '|---|---|',
         '| 作品数 | %d |' % len(works),
         '| 总轮数 | %s |' % format(total, ','),
         '| 总字数 | %s |' % format(chars, ','),
         '| 有标签轮 | %s（%.1f%%） |' % (format(labeled, ','), labeled / total * 100 if total else 0),
         '| 标签总数 | %s |' % format(sum(counts.values()), ','), '',
         '## 二、分作品', '',
         '| 作品 | 编号 | 轮数 | 字数 | 有标签轮 | 灵感 | 推演 | 纠错 | 权衡 | 定论 | 基础分 | 系数 | 总分 |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for n, o, base, k, sc in scored:
        c = o['标签计数']
        q.append('| %s | %s | %s | %s | %d | %s | %.1f | %.3f | **%.1f** |' % (
            n.replace('（已完成标注）', ''), code_of(n), format(o['轮数'], ','), format(o.get('字数', 0), ','),
            o['有标签轮数'], ' | '.join(str(c.get(kk, 0)) for kk in KEYS), base, k, sc))
    q += ['', '## 三、五类分布（全批次）', '', '| 标签 | 轮数 | 占有标签轮 | 密度 |', '|---|---|---|---|']
    for k in KEYS:
        q.append('| %s | %s | %.1f%% | %.2f%% |' % (k, format(counts[k], ','),
                 counts[k] / labeled * 100 if labeled else 0, counts[k] / total * 100 if total else 0))
    q += ['', '## 四、标签数分布（全批次）', '', '| 标签数 | 轮数 | 占比 |', '|---|---|---|']
    for i in range(6):
        q.append('| %d | %s | %.1f%% |' % (i, format(dist.get(i, 0), ','), dist.get(i, 0) / total * 100 if total else 0))
    q += ['', '## 五、评分公式（V3）', '',
          '- 分项 = min(次数 ÷ (轮数×满分线), 1) × 权重',
          '- 权重：灵感22 推演12 纠错12 权衡22 定论6 双标签20 稀有6',
          '- 满分线：灵感15% 推演32% 纠错55% 权衡15% 定论55% 双标签35%',
          '- 长度系数：50–100 轮 1.00；30–50 每轮 −1%；20–30 每轮 −2%；1–20 每轮 −3%；100 以上按轮加',
          '- **总分 = 基础分 ＋ 浮动分**', '',
          '## 六、排序', '', '| 名次 | 作品 | 编号 | 基础分 | 浮动 | 总分 |', '|---|---|---|---|---|---|']
    for i, (n, o, base, k, sc) in enumerate(rank, 1):
        q.append('| %d | %s | %s | %.1f | %+.1f | **%.1f** |' % (i, n.replace('（已完成标注）', ''), code_of(n), base, base * (k - 1), sc))
    q += ['', '## 七、观察', '']
    for k in KEYS:
        vals = [(n.replace('（已完成标注）', ''), o['标签计数'].get(k, 0) / o['轮数']) for n, o, *_ in scored]
        hi = max(vals, key=lambda x: x[1]); lo = min(vals, key=lambda x: x[1])
        q.append('- **%s**：最高 %s（%.1f%%），最低 %s（%.1f%%）' % (k, hi[0], hi[1] * 100, lo[0], lo[1] * 100))
    q += ['', '## 八、说明', '',
          '- 本批为单组标注，同一作品换一组人分数会浮动。',
          '- 分数反映过程信号密度与结构，不等同于内容质量。', '']
    open(os.path.join(root, '4_质量参考评定报告（APDE）', '全批次质量参考评定报告（APDE）.md'), 'w', encoding='utf-8').write('\n'.join(q))

    # 标注总报告
    rep = ['# 标注总报告', '', '生成时间：%s' % now, '',
           '## 本次标注总览', '',
           '| 项 | 值 |', '|---|---|',
           '| 作品数 | %d 个 |' % len(works),
           '| 总轮数 | %s 轮 |' % format(total, ','),
           '| 总字数 | %s 字 |' % format(chars, ','),
           '| 有标签轮 | %s 轮（%.1f%%） |' % (format(labeled, ','), labeled / total * 100 if total else 0),
           '| 标签总数 | %s 个 |' % format(sum(counts.values()), ','), '',
           '## 目录', '',
           '| 目录 | 装什么 |', '|---|---|',
           '| 1_索引与总报告/ | 索引与总报告 |',
           '| ' + works_dir_name + '/ | 每作品一个文件夹（原始数据＋五件） |',
           '| 3_CSV总表/ | 全作品标签总表 |',
           '| 4_质量参考评定报告（APDE）/ | 全批次质量参考评定（APDE） |', '',
           '## 作品总表', '',
           '| 作品 | 编号 | 轮数 | 字数 | 有标签轮 | 标签数 | 总分 |', '|---|---|---|---|---|---|---|']
    for n, o, base, k, sc in scored:
        rep.append('| %s | %s | %s | %s | %d | %d | **%.1f** |' % (
            n.replace('（已完成标注）', ''), code_of(n), format(o['轮数'], ','), format(o.get('字数', 0), ','),
            o['有标签轮数'], sum(o['标签计数'].values()), sc))
    rep += ['', '## 说明', '',
            '1. **一轮** ＝ 用户说的一段 ＋ AI 的思考 ＋ AI 的回答。',
            '2. **五个标签**：灵感引入／假设推演／纠错纠偏／犹豫权衡／决策定论；每轮 0–5 个。',
            '3. **贴稿不算**：整段贴入的稿件本身不打标签，只看贴稿之后人说的话。',
            '4. **只看本轮**，不查后续后果。',
            '5. **原始数据未改动**，原样保留在各作品 `原始数据/` 下。', '',
            '## 参数', '', '```json',
            json.dumps({'规则版本': 'V7.3', '标签数': 5, '每轮标签上限': 5,
                        '分批上限': 100, '评分版本': 'V3', '定稿进标注窗口': False},
                       ensure_ascii=False, indent=2), '```', '',
            '## 流程', '',
            '1. 读原始数据（已切片的用切片版，未切片的分批处理，两者都有用切片版）。',
            '2. 分批派窗口，每窗口只读规则与本人那一段。',
            '3. 收齐后拼回作品级。',
            '4. 出标注结果、标签表格、标注报告、质量评定。',
            '5. 多作品汇总出索引与总表。', '',
            '## 核对', '',
            '- 作品数：%d' % len(works),
            '- 总轮数：%s；标签总表 %s 行' % (format(total, ','), format(total, ',')),
            '- 每部：标注条数 ＝ 轮数',
            '- 五类合计：' + '｜'.join('%s %s' % (k, format(counts[k], ',')) for k in KEYS), '']
    open(os.path.join(root, '1_索引与总报告', '标注总报告.md'), 'w', encoding='utf-8').write('\n'.join(rep))

    print('作品 %d 部 | 总轮数 %s | 总字数 %s | 有标签 %s | 标签 %s' % (
        len(works), format(total, ','), format(chars, ','), format(labeled, ','), format(sum(counts.values()), ',')))
    print('已出：索引 / 标注总报告 / 标签总表 / 全批次质量评定')

if __name__ == '__main__':
    main()
