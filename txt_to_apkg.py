#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import genanki
import random
import os
import glob
import argparse

# 创建自定义模板
MODEL_ID = random.randrange(1 << 30, 1 << 31)

my_model = genanki.Model(
    MODEL_ID,
    '新完全マスター文法',
    fields=[
        {'name': 'Front'},
        {'name': 'Grammar'},
        {'name': 'Meaning'},
        {'name': 'Structure'},
        {'name': 'Memo'},
        {'name': 'Original'},
        {'name': 'Sound'},
    ],
    templates=[
        {
            'name': 'Card 1',
            'qfmt': '''<!-- Front Template -->
<div class="card">
  <div class="front front-top font-cn">{{Front}}</div>
</div>''',
            'afmt': '''<!-- Back Template -->
<div class="card">
  <div class="front front-top font-cn">{{Front}}</div>
  <hr class="divider">

  <section class="block grammar font-jp">
    <div class="badge font-jp">【文法】</div>
    <div class="content">{{furigana:Grammar}}</div>
  </section>

  <section class="block font-jp">
    <div class="badge font-jp">【意味】</div>
    <div class="content meaning">{{Meaning}}</div>
  </section>

  <section class="block font-jp">
    <div class="badge font-jp">【接续】</div>
    <div class="content structure">{{furigana:Structure}}</div>
  </section>

  <section class="block">
    <div class="badge font-jp">【备注】</div>
    <div class="content memo font-cn">{{Memo}}</div>
  </section>

  <section class="block font-jp">
    <div class="badge font-jp">【原文】</div>
    <div class="content original">{{Original}}</div>
  </section>

  <section class="block font-jp">
    <div class="content sound">{{Sound}}</div>
  </section>
</div>''',
        },
    ],
    css='''/* ===== Minimal Anki Styling ===== */

/* Fonts */
.font-cn{font-family:"Noto Serif CJK SC","Source Han Serif SC","Songti SC","STSong","SimSun",serif!important}
.font-jp{font-family:"Noto Serif CJK JP","Source Han Serif JP","Hiragino Mincho ProN","Yu Mincho",serif!important}

/* Layout */
.card{font-size:clamp(16px,2.2vw,20px);line-height:1.7;max-width:720px;margin:0 auto;padding:4px 2px;color:#222;text-align:left}
.front{font-weight:700;text-align:center;letter-spacing:.02em;font-size:1.3em}
.divider{border:0;height:1px;background:#e6e6e6;margin:10px 0 6px}
.block{margin-top:10px}
.badge{display:inline-block;font-weight:700;font-size:.92em;padding:2px 8px;border-radius:999px;background:#eef3f8;color:#16324a;letter-spacing:.04em}
.content{margin-top:6px;text-align:left}
.grammar .content{font-weight:600}

/* Blocks */
.structure{font-family:"Noto Serif CJK JP","Source Han Serif JP","Hiragino Mincho ProN","Yu Mincho",serif!important;background:#e9effb;border:1px solid #b7c8ec;border-radius:8px;padding:8px 10px;white-space:pre-wrap;font-variant-ligatures:none}
.original{white-space:pre-wrap;background:#fff3bf;border:1px solid #e6c97a;border-radius:8px;padding:8px 10px}
.memo{color:#555;font-style:italic;border-left:3px solid #d0d7de;padding-left:8px}
.meaning{white-space:pre-wrap}
.sound{margin-top:6px;text-align:left;white-space:pre-wrap}

.content ul,.content ol{margin:0;padding-left:1.2em}.content li{margin:2px 0}

/* Dark mode */
@media (prefers-color-scheme: dark){
  .card,.content,.original,.front{color:#fff}
  .divider{background:#2e2e2e}
  .badge{background:#213044;color:#cfe6ff}
  .structure{background:#1e1f22;border-color:#3b3f46}
  .original{background:#2a2718;border-color:#5a5230}
  .memo{color:#fff1a8;border-left-color:#6b6b3b}
  .sound{color:#fff}
}
/* Legacy Anki dark */
.nightMode .card,.night_mode .card,
.nightMode .content,.night_mode .content,
.nightMode .original,.night_mode .original,
.nightMode .front,.night_mode .front{color:#fff}
.nightMode .divider,.night_mode .divider{background:#2e2e2e}
.nightMode .badge,.night_mode .badge{background:#213044;color:#cfe6ff}
.nightMode .structure,.night_mode .structure{background:#1e1f22;border-color:#3b3f46;color:#fff}
.nightMode .original,.night_mode .original{background:#2a2718;border-color:#5a5230}
.nightMode .memo,.night_mode .memo{color:#fff1a8;border-left-color:#6b6b3b}
.nightMode .sound,.night_mode .sound{color:#fff}

/* Highlight: no background, color only */
.hl{background:none!important;color:#7a4a00!important;font-weight:700;padding:0;border-radius:0}
.hl b{font-weight:inherit}
@media (prefers-color-scheme: dark){.hl{background:none!important;color:#ffd56a!important}}
.nightMode .hl,.night_mode .hl{background:none!important;color:#ffd56a!important}

/* POS badge */
.pos{display:inline-block!important;padding:0 6px!important;border:1px solid #b7c8ec!important;border-radius:6px!important;background:#eef3f8!important;color:#16324a!important;font-weight:700!important;font-size:.86em!important;line-height:1.3!important;white-space:nowrap!important;margin:0 2px!important;vertical-align:baseline!important}
@media (prefers-color-scheme: dark){.pos{background:#213044!important;color:#cfe6ff!important;border-color:#3b3f46!important}}
.nightMode .pos,.night_mode .pos{background:#213044!important;color:#cfe6ff!important;border-color:#3b3f46!important}'''
)

# 解析命令行参数
parser = argparse.ArgumentParser(description='将txt文件转换为Anki牌组')
parser.add_argument('--deck1', default='新完全マスター文法', help='一级牌组名称（默认: 新完全マスター文法）')
parser.add_argument('--deck2', default='N2', help='二级牌组名称（默认: N2）')
parser.add_argument('--input-dir', required=True, help='txt文件所在的目录')
args = parser.parse_args()

# 设置工作目录为输入目录
input_dir = os.path.abspath(args.input_dir)
if not os.path.isdir(input_dir):
    print(f'错误: 目录不存在: {input_dir}')
    exit(1)

# 读取所有txt文件
txt_files = sorted(glob.glob(os.path.join(input_dir, '*.txt')))

# 存储所有牌组
all_decks = []

for txt_file in txt_files:
    filename = os.path.basename(txt_file)
    print(f'正在处理: {filename}')

    # 从文件名提取编号（如 01.txt -> 01）
    file_number = os.path.splitext(filename)[0]

    # 创建子牌组
    deck_name = f'{args.deck1}::{args.deck2}::{file_number}'
    deck_id = random.randrange(1 << 30, 1 << 31)
    deck = genanki.Deck(deck_id, deck_name)

    with open(txt_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # 分割行内容（直接用tab分割）
            parts = line.split('\t')

            if len(parts) < 6:
                continue

            front = parts[0].strip()        # 中文例句
            grammar = parts[1].strip()      # 语法点
            meaning = parts[2].strip()      # 日语释义
            structure = parts[3].strip()    # 接续
            memo = parts[4].strip()         # 用法说明
            original = parts[5].strip()     # 日语例句

            # 跳过空行
            if not front or not original:
                continue

            # 创建笔记
            note = genanki.Note(
                model=my_model,
                fields=[front, grammar, meaning, structure, memo, original, '']
            )

            deck.add_note(note)

    all_decks.append(deck)
    print(f'  - 创建牌组: {deck_name}，包含 {len(deck.notes)} 张卡片')

# 生成apkg文件（包含所有牌组）
output_file = f'{args.deck1}_{args.deck2}.apkg'
package = genanki.Package(all_decks)
package.write_to_file(output_file)

# 统计总卡片数
total_cards = sum(len(deck.notes) for deck in all_decks)

print(f'\n成功生成: {output_file}')
print(f'共创建 {len(all_decks)} 个牌组，导入 {total_cards} 张卡片')
