#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""内部切片：把原始数据按 ≤100 轮切开，仅供标注窗口使用（不交付）。

用法：
  python prepare.py --data <原始数据> --out <内部工作目录>
"""
import argparse, json, os, re

def rno(s):
    m = re.search(r'(\d+)', str(s))
    return int(m.group(1)) if m else 0

def jload(p):
    return json.load(open(p, encoding='utf-8-sig'))

def load(data):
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
    rounds = []
    for f in fs:
        rounds += jload(os.path.join(data, f))
    if rounds:
        return rounds, '切片版'
    p = os.path.join(data, '完整版.json')
    return jload(p) if os.path.exists(p) else [], '完整版'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--片长', dest='size', type=int, default=100)
    args = ap.parse_args()

    rounds, form = load(args.data)
    wname = os.path.basename(os.path.normpath(args.out))
    wname = re.sub(r'（已完成标注）$', '', wname)
    outdir = os.path.join(args.out, '切片')
    os.makedirs(outdir, exist_ok=True)
    for f in os.listdir(outdir):
        if f.endswith('.md'):
            os.remove(os.path.join(outdir, f))

    n = 0
    for i in range(0, len(rounds), args.size):
        rs = rounds[i:i + args.size]
        a, b = rs[0]['轮次'], rs[-1]['轮次']
        name = '%s_%s-%s.md' % (wname, a, b)
        lines = ['# %s · %s–%s' % (wname, a, b), '']
        for r in rs:
            lines += ['## %s' % r['轮次'], '',
                      '【人】' + (r.get('用户输入') or '').strip(), '',
                      '【思】' + (r.get('AI思考') or '').strip(), '',
                      '【答】' + (r.get('AI回答') or '').strip(), '']
        open(os.path.join(outdir, name), 'w', encoding='utf-8').write('\n'.join(lines))
        n += 1
        print('  %s  %d 轮' % (name, len(rs)))
    print('作品：%s | 形态：%s | 轮数：%d | 切片：%d' % (wname, form, len(rounds), n))

if __name__ == '__main__':
    main()
