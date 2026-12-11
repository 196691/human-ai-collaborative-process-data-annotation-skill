# Human-AI Collaborative Process Data Annotation (APDA)｜人机协同过程数据自动化标注（APDA）｜中英对照

---

> Suzhou Guocheng Siwei Data Technology Co., Ltd., China　Qinghua Huang　｜　MIT License
> 苏州过程思维数据科技有限公司　皇清华　｜　MIT License
>
> Note: paragraph-by-paragraph, not sentence-by-sentence. Institutions, places and competitions carry "China" so international readers can place them.
> 译文说明：按段对照，不逐句对照；机构名、地名、赛事名均加 China，便于国际读者识别国别。

## What data this tool is for: human-AI collaborative creation process data｜0. 本工具适用于什么数据：人机协同创作过程数据

Human-AI collaborative creation process data refers to data formed in the course of a human and an AI agent working together on a creative task and converging on a final output — where human intelligence is substantively involved and the whole process is captured natively. "Creation" is used broadly: any open-ended intellectual task without a fixed answer counts — writing, design, R&D, analysis and judgment, solution argumentation.

人机协同创作过程数据，指人与 AI 智能体协同完成创作任务、收敛出最终成果的过程中，人类智力实质参与、全过程原生留存所形成的数据。这里的"创作"取广义——凡无固定答案的开放性智力任务皆属创作：写作、设计、研发、研判、方案论证。

- **Different from the explicit output**: a final draft records only "what it is"; process data records one more layer — "why": the reasons behind judgments, trade-offs, trial and error, and revisions.
- **Different from machine logs**: what is preserved is the human's judgment process; the AI is a collaborator and a recorder.
- **Different from reverse reconstruction**: this is native capture, not a "looks like thinking" trajectory constructed after the fact from the final draft.
- **Different from closed tasks**: there is no fixed answer; the value lies in the judgment itself.

- **区别于显性成果**：定稿只记"是什么"，过程数据多记一层"为什么"——判断、取舍、试错、修正的理由；
- **区别于机器日志**：留存的是人的判断过程，AI 是协同者与记录者；
- **区别于逆向复原**：原生捕获，不是拿定稿事后构造"看起来像"的思考轨迹；
- **区别于封闭任务**：无固定答案，价值在判断本身。

This kind of data is scarce because it **cannot be reproduced natively** (redoing it degrades into after-the-fact rationalization), **cannot be back-filled in time**, and the highest-quality interaction traces sit inside leading platforms, used in a closed loop. Its production model is extremely light: a **minimal "one person + AI" production unit**, captured while doing real work; apart from time, the direct cost is close to zero.

这类数据稀缺，因为**原生不可复做**（重做即退化为事后合理化）、**时间不可回溯补造**、质量最高的交互轨迹握在头部平台手里闭环自用。它的生产方式极轻：**"单人＋AI"最小生产单元**，真实任务中边干边留，除时间外直接成本近乎为零。

According to public records: between May and July 2026, **the first such data in China** obtained a provincial data intellectual property certificate (Qinghua Huang, Suzhou, Jiangsu Province, China); in May 2026, **the first such case in China** reached commercial listing (Qinghua Huang, Suzhou, Jiangsu Province, China). Compliance registration and commercial listing were both completed, together forming a full path of "compliant registration + commercial listing". Category: human-AI interaction data → human-AI collaborative process data → text-based human-AI collaborative creation process data.

据公开检索：2026 年 5–7 月，全国首个此类数据取得省级数据知识产权证书（江苏苏州皇清华）；2026 年 5 月，全国首例达成商业化上架的此类数据（江苏苏州皇清华）。合规确权与商业上架两件事先后走通，共同构成「合规确权＋商业上架」的完整路径。分类属：人机交互数据 → 人机协同过程数据 → 文本类人机协同创作过程数据。

**Language scope**: best suited to Chinese-language data. The criteria for the five labels (e.g. "what if / suppose", "no / you've got it backwards", "go with this") are designed around Chinese expressions, and all measurements were made on Chinese corpora; conversations in other languages can be annotated, but label accuracy has not been validated.

**语言适用范围**：最佳适用中文语料。五个标签的判据（如"假如／比如""不对／你理解反了""就按这个"）按中文表达设计，实测也全部在中文语料上完成；其他语言的对话可以标注，但标签判断的准确率未经验证。

## 1. What this tool does｜一、这个工具做什么

You have a piece of work, and you have the whole conversation from the first idea to the final draft. APDA extracts event signals round by round: did the human bring in a new reference, push a step further, overturn and restart, hesitate, or decide? — **one label per event**, with a note on what the round is about (event summary, 50–150 characters) and why it was judged that way (rationale, 50–100 characters), finally compiled into a label table, a labeling report and an APDE quality reference evaluation.

你手上有一部作品，也有它从想法到成稿的全部对话。APDA 逐轮提取事件信号：这一轮人是不是引入了新的参照、是不是在往后推演、是不是在推翻重来、是不是在纠结、是不是拍板了——**每个事件打一个标签**，注明这一轮讲的是哪个事（事件简介 50–150 字）和为什么这么判（标注理由 50–100 字），最后汇成标签表格、标注报告和质量参考评定报告（APDE）。

**What it annotates is not the chat logs themselves, but the "judgment actions in the process" — what the human side did.**

**它标注的不是聊天记录本身，而是「过程里的判断动作」——人这一侧做了什么。**

It answers four pain points:

四个痛点，它逐一回应：

1. Raw dialogue is a running log of messages, with no structured signals — **process data lacks signals**.
2. The truly valuable rounds are those that "bring in a reference, overturn and restart, or make the call"; finding them by hand is a needle in a haystack — **high-value rounds are hard to locate**.
3. What counts as inspiration, what counts as a decision, differs from judge to judge — **there is no ruler for subjective judgment**.
4. Boundaries are fuzzy, pasted drafts are mixed with original writing, and work types vary widely — **judgment difficulty**, solved by fixed rules plus multi-group comparison plus scripted output.

1. 原始对话是流水账，只有一条条消息，找不到结构化的信号——**过程数据缺信号**；
2. 真正值钱的是"引入参照、推翻重来、拍板定案"的轮，人工翻等于大海捞针——**高价值轮次找不到**；
3. 什么算灵感、什么算拍板，不同人判得不一样——**主观判断没有尺子**；
4. 边界模糊、贴稿与原创混在一起、作品类型分布差异大——**判断性困难**，靠固定规则＋多组对照＋脚本固化解决。

## 2. The five event labels｜二、五个事件标签

Labels are attached to rounds, but each label points to **a specific event** within that round — every label carries an event summary (what this round is about) and a rationale (why judged so); it is not a stamp on the whole round. Why these five? Because they are not an exhaustive taxonomy but the actions most easily recorded in text and most easily lost in ordinary corpora — things people share by default and never say aloud when working with each other, but are forced to make explicit when working with AI.

标签打在轮次上，但每个标签指向的是这一轮里的**一个具体事件**——每个标签都带事件简介（这一轮讲的是哪个事）和标注理由（为什么这么判），不是给整轮盖章。为什么是这五个？因为五类不是穷举出的分类，而是协同中最容易被文本记录、又最容易被普通语料丢掉的动作——人跟人协作时默认共享、不会说出口，跟 AI 协作时被迫显性化。

| Label | Criterion | Typical signals |
|---|---|---|
| **Inspiration introduction** | Bringing in something **that exists on its own** as a reference | "like IKEA does", "Occam's razor", a certain book, something a certain person said |
| **Hypothetical reasoning** | Pushing one step forward with "what if / suppose / imagine" | "what if AI replaces 90%", "how would the ten richest people configure it" |
| **Correction** | Rejecting or changing something **already in the plan** (including self-reversal) | "no", "you've got it backwards", "my previous version was wrong" |
| **Hesitation and trade-off** | Stopping between options, not yet decided | "how should I choose", "I haven't decided", "which do you think is better" |
| **Decision** | **Locking in** one choice and proceeding with it | "go with this", "only do X", "three tiers", "call it X" |

| 标签 | 判据 | 典型信号 |
|---|---|---|
| **灵感引入** | 借来一个**能独立存在**的东西当参照 | "像宜家那样""奥卡姆剃刀""某本书""某人的话" |
| **假设推演** | "假如／比如／设想"地往后推一步 | "假如 AI 取代 90%""比如十大富翁会怎么配" |
| **纠错纠偏** | 否掉或改掉方案里**已有**的东西（含自我推翻） | "不对""你理解反了""我上一版想错了" |
| **犹豫权衡** | 停在某个选择或两个选项之间，没定 | "这怎么选""我还没想好""你觉得哪个好" |
| **决策定论** | **锁定**一个选择，后面按它走 | "就按这个""只做 X""定 3 档""名字叫 X" |

Two boundary tests: **independent existence** — if it can be pointed at and named, it counts as inspiration; if it can only be described as "that category", it does not. **Perspective-taking vs borrowing** — "if I were X" is reasoning; "do it the way X does" is inspiration; if the "if" names a specific entity, both labels apply.

两个边界测试：**独立存在**——能指着说"就是它"→ 灵感；只能说"那一类"→ 不是。**换位还是借用**——"假如我是谁"→ 推演；"像谁那样做"→ 灵感；"假如"里点到具名 → 两个都打。

Three disciplines: **pasted drafts don't count** (a pasted block is not labeled itself; only what the human says afterwards is judged); **judge only the human's words** (AI reasoning and replies are context only); **0–5 labels per round, no priority, this round only**.

三条纪律：**贴稿不算**（整段贴入的稿件本身不打标签，只看贴稿之后人说的话）；**只看人话判**（AI 思考与回答仅作上下文）；**每轮 0–5 个标签，不设优先级，只看本轮**。

## 3. How to annotate: five steps｜三、怎么标注：五步

```
Intake → Segmentation (internal) → Dispatch windows → Merge → Deliver
```

```
收料 → 分段（内部）→ 派窗口 → 合并 → 出交付
```

| Step | What to do | Key requirement |
|---|---|---|
| 1 | **Intake** | Process data and final draft are copied as-is into `原始数据/`; no renaming, no rewriting; the final draft is archived only and **takes no part in annotation** |
| 2 | **Segmentation** | Up to 100 rounds: one window for the whole work, no slicing; over 100 rounds: one segment per 100; **must use the script, no manual slicing** |
| 3 | **Dispatch** | One window per segment, reading only "the rules" and "its own segment"; default concurrency 8; a failed segment is re-dispatched alone |
| 4 | **Merge** | Reassemble by round, check duplicates and gaps, produce statistics; **statistics only, no re-judging of meaning** |
| 5 | **Deliver** | Six items per work; four more summary items for multiple works |

| 步 | 做什么 | 关键要求 |
|---|---|---|
| 1 | **收料** | 过程数据＋定稿原样放进 `原始数据/`；不改名、不改写；定稿只留档，**不参与标注** |
| 2 | **分段** | ≤100 轮整部一个窗口，不切；>100 轮按 100 轮一段；**必须用脚本，不许手工切** |
| 3 | **派窗口** | 一段一个标注窗口，只读「规则」＋「自己那段」；并发默认 8；失败只重派那一段 |
| 4 | **合并** | 按轮次拼回作品级，查重、查缺、出统计；**只做统计，不重判语义** |
| 5 | **出交付** | 每部六项；多作品再加四项汇总 |

**Annotation is non-intrusive**: labels are not written into the source text; not a character of it is changed. Annotation results live in separate tables — each label points, via the round number, to a specific event in the source; what is delivered is "source text + label table". Labeling directly inside the data would change the meaning of the source text, so it is not done.

**标注非入侵**：标签不写进原文，原文一个字不改。标注结果独立成表——每个标签经轮次指向原文里的具体事件，交付的是「原文＋标签表格」两部分。直接在数据里打标签会改变原文语义，所以不做。

**Hard self-check before delivery**: for every work, "number of annotations = number of rounds" and "rounds with at least one label > 0"; if not, stop and do not report completion. The scripts have built-in guards: empty segmentation, missing annotation files, count mismatch, zero labels, out-of-range lengths — all exit with an error instead of writing a fake delivery.

**交付前硬性自检**：每部「标注条数 ＝ 轮数」且「有标签轮数 ＞ 0」，不满足就停，不报完成。脚本内置护栏：分段为空、缺标注文件、条数不符、零标签、字数越界，直接报错退出，不写假交付。

**A human does only the first two things** (provide the data, provide the output location); the rest is done by the agent plus scripts.

**人只做开头两件**（给数据、给产出位置），其余由 agent＋脚本完成。

**What you need**: governed round-level JSON (each entry has round / user input / AI reasoning / AI reply; whole or pre-sliced both fine) + final draft (docx / md, archived only) + an output location. **Not needed**: manual slicing, pre-cleaning, rewriting — not a character of the source data is touched. Answer once whether to label all works or just one (no question at all if there is only one).

**需要什么材料**：治理后的轮次 JSON（每条含轮次／用户输入／AI思考／AI回答，完整版或已完成切片版都行）＋定稿（docx／md 都行，只留档）＋产出位置。**不需要**：手工切分、预先清洗、改写原文——原始数据一个字都不动。全部标还是只标某一部，回答一句就行（只有一部时连这句都不用）。

## 4. Output｜四、产出

**One work → a simple directory:**

**1 部作品 → 简单目录：**

```
作品XX_名称（已完成标注）/
├── 原始数据/                    Source data as provided (full or pre-sliced, plus final drafts)
├── 标注结果_JSON版.json          Labels, summary and rationale per round (machine-readable)
├── 标注结果_MD版.md              The same, human-readable
├── 标签表格.csv                  One row per round: five labels, label, summary, the human's words
├── 标注报告.md                   How this work was labeled
└── 质量参考评定报告（APDE）.md     Distribution and score
```

**Two or more works → a collection directory:**

**2 部及以上 → 合集目录：**

```
产出/
├── 1_索引与总报告/          Index and master labeling report
├── 2_已标注数据/            Annotated data: 作品XX_名称（已完成标注）/ ← the six items above
├── 3_CSV总表/               Master label table
└── 4_质量参考评定报告（APDE）/  Batch APDE report
```

Source text and labels are kept apart: the source in `原始数据/` stays as provided, while labels, event summaries and rationales live in separate tables, linked by round number — **non-intrusive annotation**.

原文与标签分离：`原始数据/` 里的原文原样保留，标签、事件简介、标注理由全在独立表格里，两边通过轮次对应——**非入侵式标注**。

**What each table looks like (samples with neutral placeholders):**

**每张表长什么样（样例，中性占位）：**

`标签表格.csv` (fixed 10 columns: round / five labels as 0-1 / label count / labels / summary / the human's words):

```
| 轮次 | 灵感引入 | 假设推演 | 纠错纠偏 | 犹豫权衡 | 决策定论 | 标签数 | 标签 | 简介 | 人的话 |
|---|---|---|---|---|---|---|---|---|---|
| RXX | 1 | 0 | 0 | 0 | 1 | 2 | 灵感引入｜决策定论 | (event summary, 50–150 chars) | (first 120 chars of the user input) |
```

`标注结果_JSON版.json` (structure):

```json
{
  "作品": "作品XX_名称",
  "轮数": 0,
  "字数": 0,
  "起": "…", "止": "…",
  "有标签轮数": 0,
  "标签计数": {"灵感引入": 0, "假设推演": 0, "纠错纠偏": 0, "犹豫权衡": 0, "决策定论": 0},
  "标签数分布": {"0": 0, "1": 0, "2": 0, "3": 0, "4": 0, "5": 0},
  "长度系数": 1.0,
  "总分": 0.0,
  "轮次标注": [
    {"轮次": "RXX", "标签": ["灵感引入"], "简介": "…", "理由": {"灵感引入": "…"}}
  ]
}
```

Structure of `标注报告.md`:

```
Overview (ID / rounds / characters / start / end / final drafts / labeled rounds / total score)
→ Annotation scope (round range, five event labels, human words only)
→ Results by label (rounds, density)
→ Notes (unlabeled rounds, multi-label rounds, pasted-draft rounds, out-of-range lengths, source untouched, final drafts not used)
→ Parameters (rule version, label count, per-round cap, scoring version)
→ Verification (count = rounds, table rows, missing/duplicate rounds, generated at)
```

Structure of the APDE report:

```
Basic information → Label-count distribution → Distribution by label (with density) → Score (V3)
```

## 5. Quality and scoring｜五、质量与评分

**Agreement (multiple works, three independent labeling groups)**: round hit rate **89.2%**; at least one label in common **84.6%**; same label count 69.7%; exact match 64.2%. The ranking of the five categories was identical across all four groups (decision > correction > reasoning > inspiration > trade-off).

**一致率（多部作品、三组独立标注）**：轮次命中 **89.2%**；至少一个标签相同 **84.6%**；数量一致 69.7%；完全一致 64.2%。五类排序四组一致（定论＞纠错＞推演＞灵感＞权衡）。

- **Tables are reproducible**: with the same annotation input, two merge runs are byte-identical except for the "generated at" timestamp.
- **Labels are not word-for-word reproducible**: judgment has boundaries; agreement across groups is the measure, not zero disagreement.

- **表可复现**：同一份标注输入，合并跑两遍，除"生成时间"外逐字节一致；
- **标签不可逐字复现**：判断有边界，靠多组一致率衡量，不追求零分歧。

**Quality reference evaluation (APDE, scoring V3)**: weights — inspiration 22 / reasoning 12 / correction 12 / trade-off 22 / decision 6 / dual-label 20 / rarity 6; full-mark thresholds — inspiration 15% / reasoning 35% / correction 35% / trade-off 15% / decision 40% / dual-label 40%; length adjustment by number of rounds. **Total score = base score (0–100) + length adjustment.**

**质量参考评定（APDE，评分 V3）**：权重 灵感 22／推演 12／纠错 12／权衡 22／定论 6／双标签 20／稀有 6；满分线 灵感 15%／推演 35%／纠错 35%／权衡 15%／定论 40%／双标签 40%；长度按轮数浮动。**总分 ＝ 基础分（0–100）＋ 浮动分**。

**R&D effort**: the annotation line has labeled **over 200 million Chinese characters** in total; combined R&D effort for the governance and annotation lines: about half a month, roughly 10 billion tokens consumed.

**研发投入**：标注线累计标注文本 **2 亿字以上**；研发投入（治理、标注两线合计）：周期约半个月，累计消耗约 100 亿 token。

## 6. How this data category came about｜六、适用数据的品类经历

- **From February 2026**: started building and defining this data category with a minimal "one person + AI" production unit — clarifying the term, drawing four boundaries (different from explicit outputs, from machine logs, from reverse reconstruction, from closed tasks), and natively preserving 477 sessions and about 46.16 million characters of process data in real creation work.
- **March 2026**: wrote to **China's National Development and Reform Commission (NDRC)**, submitting "A Proposal to Bring Creation-Process Data into the Institutional System and Advance Market-Based Allocation Reform", setting out the value of this data, methods for rights registration, and circulation arrangements.
- **17 April 2026**: received a written reply from **China's NDRC**, stating that "AI creation-process data is a type of object of data property rights and an important scenario for data property rights allocation".
- **May–July 2026**: obtained two data intellectual property certificates. According to public records, this is **the first such data in China** to obtain a provincial data intellectual property certificate.
- **Late May 2026**: commercially listed on the "High-Quality AI Datasets" section of **Juhe Data, China**, and received the "Selected" mark. According to public records, this is **the first such case in China** to reach commercial listing; together with the provincial certificate it forms a closed loop of "compliant registration + commercial listing".
- **May–August 2026**: ran multiple rounds of controlled experiments at scale (the 8·23 nine-group equal-size comparison: the native-process group scored 24.3 percentage points higher than the equal-size final-draft group, winning 35 out of 35; blind review by five independent large models gave a Kendall's W of 0.923; 2,925 scoring points were recomputed and archived one by one), providing initial evidence that this kind of data improves model training.
- **August 2026**: open-sourced three complete creation-process samples and the full experimental records (via **ModelScope, China** and Zenodo).
- **May–August 2026**: entered the **"Data Elements ×" Competition (Beijing Division, China)**, Science and Technology Innovation track, won an Excellence Award and reached the final (award announced on 1 September, public notice closed on 5 September) — the only one-person OPC startup and the only non-Beijing company among the 18 finalist teams.
- **September 2026**: on the recommendation of the data service team attached to the competition, applied through the green channel for data property rights registration and a data asset certificate at the **Beijing International Data Exchange (BIDE), China** ("one registration, two certificates"); the application is in progress.
- **Late November 2026**: **China's National Data Administration (NDA)** publicly solicited comments on "Several Opinions on Improving Data Rules to Empower AI Innovation and Development" (26 November – 6 December); on 30 November submitted a proposal, "From Creation Process to Data Elements: Bringing AI Creation-Process Data into Registration, Circulation and Trial Systems", highlighting practical difficulties such as platform agreements, data export, registration services and fees, and proposing pilot programs for inclusive registration and circulation of individual creators' process data.
- **12 December 2026**: distilled two reusable tools — governance (Human-AI Collaborative Process Data Governance, APDG) and annotation (Human-AI Collaborative Process Data Annotation, APDA) — and open-sourced them (ModelScope, China, and GitHub).

- **2026 年 2 月起**：以「单人＋AI」最小生产单元开始构建并定义此类数据——明确词条、划出四条边界（区别于显性成果、机器日志、逆向复原、封闭任务），在真实创作中完成 477 个窗口、约 4,616 万字过程数据的原生留存。
- **2026 年 3 月**：向国家发展和改革委员会致信，提交《创作过程数据纳入制度体系推动市场化配置改革的建议》，就该类数据的价值、确权方法、流通安排提出主张。
- **2026 年 4 月 17 日**：获国家发改委书面回函，明确「人工智能创作过程数据是数据产权的一种客体类型，也是数据产权配置的重要场景」。
- **2026 年 5–7 月**：先后取得两张数据知识产权证书。据公开检索，为全国首个取得省级数据知识产权证书的此类数据。
- **2026 年 5 月下旬**：商业化上架聚合数据平台「高质量 AI 数据集」板块并获「精选」标识。据公开检索，为全国首例达成商业化上架的此类数据；与省级证书共同构成「合规确权＋商业化上架」的闭环。
- **2026 年 5–8 月**：开展多轮规模性对照实验（8·23 九组等量对照：原生过程组比等量定稿组高 24.3 个百分点、35 场全胜；五家独立大模型盲评，一致性 W＝0.923；2,925 个评分点逐分复算归档），初步验证此类数据对模型训练的增益。
- **2026 年 8 月**：对外开源三份完整创作过程样例与完整实验记录（魔搭社区、Zenodo 双渠道）。
- **2026 年 5–8 月**：参加数据要素×大赛北京分赛·科技创新赛道，斩获优秀奖并入围决赛（9 月 1 日获奖公示、9 月 5 日公示结束），为 18 支决赛队伍中唯一的 OPC 单人创业公司、唯一非在京企业。
- **2026 年 9 月**：经赛事获奖配套数据服务团推荐，通过绿色通道办理北京国际大数据交易所数据产权登记与数据资产凭证（「一登双证」），目前办理中。
- **2026 年 11 月下旬**：国家数据局就《关于完善数据规则 赋能人工智能创新发展的若干意见》公开征求意见（11 月 26 日—12 月 6 日）；11 月 30 日提交建议稿《从创作过程到数据要素：让人工智能创作过程数据进入确权、流通与试用体系》，集中反映平台协议、数据导出、登记服务与费用等现实困难，并提出开展自然人创作过程数据普惠登记与流通试点的建议。
- **2026 年 12 月 12 日**：沉淀出治理（人机协同过程数据自动化治理 APDG）、标注（人机协同过程数据自动化标注 APDA）两套可复用工具并开源（魔搭社区与 GitHub 社区）。

## 7. Relation to APDG｜七、与人机协同过程数据自动化治理（APDG）的关系

APDA is downstream: it consumes **governed, round-based process data** — each round = one user message + AI reasoning + AI reply.

APDA 是下游：它吃的是**治理后的轮次化过程数据**——每轮＝用户说的一段＋AI 思考＋AI 回答。

If your chat logs have not been governed yet, start with APDG: it reconstructs each work's full creation process from the logs, round by round against the source files, and its output is exactly APDA's input. Data production → export → one-click governance → rights registration: once this path is complete, the data can be registered and circulated. **Annotation and evaluation are optional value-added steps, not prerequisites for rights registration** — whether to annotate, and to what extent, depends on the intended use.

如果你的聊天记录还没治理，先用 APDG：它把聊天记录还原成每部作品的完整创作过程，逐轮对应原始文件，产出即 APDA 的输入。数据生产 → 导出 → 一键化治理 → 确权，这条路走完即可登记流通；**标注与评定是可选的增值环节，不是确权的前置条件**——要不要标注、标到什么程度，按使用目的选择。

The two tools work independently, and can also be chained into one pipeline.

两个工具各自独立可用，也可串成一条管线。

## 8. License｜八、许可

This project, "Human-AI Collaborative Process Data Annotation (APDA)", is open-sourced under the MIT License.
Copyright (c) 2026 Suzhou Guocheng Siwei Data Technology Co., Ltd., China; Qinghua Huang.

本项目「人机协同过程数据自动化标注（APDA）」使用 MIT License 开源。
Copyright (c) 2026 苏州过程思维数据科技有限公司 皇清华

Under the MIT License, users may freely use, modify, merge, publish, distribute, sublicense and commercially use this software.
When distributing the software (source code or packages), the above copyright notice and the MIT license text must be retained.

依据 MIT 协议，使用者可自由使用、修改、合并、发布、分发、再许可、商用本软件。
分发本软件（源码、程序包）时，应当保留上述版权声明与 MIT 许可文本。

[Author's request] When publishing or circulating governance or annotation outputs produced with this tool, please credit the tool and its source.

【作者倡议】使用此工具产出治理、标注成果对外发布/流通时，请注明治理工具与来源。

Contact: huangqinghua1997@foxmail.com

联系：huangqinghua1997@foxmail.com

---

*Human-AI Collaborative Process Data Annotation (APDA) · Suzhou Guocheng Siwei Data Technology Co., Ltd., China · Qinghua Huang*

*人机协同过程数据自动化标注（APDA）· 苏州过程思维数据科技有限公司　皇清华*
