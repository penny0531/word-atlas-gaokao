# 第十八批选词 / Batch 18 selection

这一批从第十七批终点 `bean curd`（目录 id `bean-curd`，wordfreq 3.1.1 英语 Zipf **2.88**）之后继续。考纲里还没入库的实义词只剩 **49** 个，本批全部加入。全库从 3397 增到 **3446** 个词，例句从 6787 增到 **6885**。产品名仍是高考词图。已有 3397 张卡的正文、`cefr`、例句录音、开屏口播和已经配齐的媒体都没有改。没有合并，没有部署。

起点提交是已经合进 main 的第十七批 `aa83869b128454ce884bd9c5a35b00b915001c40`。本说明所在提交就是本批 PR head；合并前只核对该提交，不要合并别的提交。PR 说明里会再写一次这个 head SHA。

## 频率来源

公开语料 [wordfreq](https://github.com/rspeer/wordfreq) 3.1.1 的英语 Zipf，`zipf_frequency(word, "en")`。这不是官方考频。词表来自 MIT 许可的 [busiyiworld/maimemo-export](https://github.com/busiyiworld/maimemo-export) `exported/list/高考英语大纲词汇3500.txt`。这份考纲 `wc -l` 是 **3530**（最后一行没有换行符）。内容是 3531 行，其中 26 个 `#A`–`#Z` 标题，小写去重后是 **3487** 个词头。本批只从这 3487 个词头里选，没有发明词，也没有从任何打乱用的 XLS 里另取词。

多词或带连字符的形式会再试空格或连字符写法，取较高的 Zipf。本窗口里没有词因为这种双写而改分。排序键是两位小数 Zipf 从高到低，同一 Zipf 按 id 字母序。第十七批记下来的剩余词是 **shopkeeper**（Zipf 2.88）。本批从它开始，到 **stateswoman**（Zipf 1.26）结束。

窗口里已经在 main 上、因而没有另开词头的 6 条，都是另一种拼写或已经并进的卡。已有卡没有改：

| 考纲行 | Zipf | 已有卡 |
| --- | ---: | --- |
| `P.E.` | 2.79 | `PE` |
| `Moslem` | 2.56 | `Muslim` |
| `centimetre` | 2.55 | `centimeter` |
| `VCD` | 2.13 | `versatile compact disk`（id `versatile-compact-disk`） |
| `kilogramme` | 1.66 | `kilogram` |
| `gramme` | 1.64 | `gram` |

同一 Zipf 上排在 stateswoman 之后、还没入库的实义词：没有。下一批没有新的实义词可加。

更早故意不补的 30 个功能词仍不回头补：a、an、and、are、be、being、but、he、her、him、his、I、is、it、its、me、my、of、or、our、she、the、their、them、they、to、us、we、you、your。`am` 也仍不补；第十七批说明已经把它和封闭类放在一起。`No.` 的目录 id 已经是库里的 `no`。`O.K.`、`P.C.`、`pm` 仍分别并在 `okay`、`PC`、`p.m.` 上，那些卡没有改。

`meta.gaokaoFreq` 仍为 `high`，`meta.batch` 为 18。选词行在 `data/batch-18-selection.json`，窗口摘要在 `data/batch-18-window.json`。

本批 49 个 id，按 Zipf 从高到低：

shopkeeper, forgetful, spoonful, pollute, grandparent, punctual, scold, radium, terrify, washroom, shaver, overcoat, bridegroom, toothache, changeable, minibus, oilfield, woollen, congratulation, fingernail, dictation, headmistress, raincoat, dumpling, thermos, ripen, typist, stewardess, shortcoming, dustbin, policewoman, sharpener, westwards, airmail, astonish, centigrade, seashell, sunburnt, schoolmate, saleswoman, semicircle, retell, trolleybus, greengrocer, schoolbag, salesgirl, videophone, ambassadress, stateswoman

## 难度

`cefr` 沿用第十三批以来写明的学习路线，不是考试院分数。门槛仍是 CEFR-J Wordlist 1.6 ALL_sep 词头的 wordfreq 中位数：

- Zipf ≥ 6.4 → A1
- Zipf ≥ 5.9 → A2
- Zipf ≥ 4.18 → B1
- Zipf ≥ 3.74 → B2
- 低于 3.74 → C1

交叉来源仍是《CEFR-J Wordlist Version 1.6》ALL_sep（东京外国语大学投野由纪夫研究室）。词头与本卡第一义项的词性一致时，采用表里的等级。词性对不上、或词头不在表里时，不用别的词性的等级，改用 Zipf 分段。两套都记在 `data/batch-18-cefr.json`。没有改已有卡的 `cefr`。

18 个词采用同词性的 CEFR-J 等级。31 个没有同词性标签，改用 Zipf 分段。本窗口全部低于 3.74，所以这 31 个都是 C1。

其中一词在 CEFR-J 里有别的词性，本卡没有借用：

- `centigrade` 第一义是形容词「摄氏的」。表里只有名词 B2。不用名词那一档，Zipf 2.47 低于 3.74，记为 C1。

没有「同词性对得上、表里还有另一个词性」的词。其余 30 个词头不在 ALL_sep 里，同样记为 C1：

forgetful, spoonful, washroom, shaver, bridegroom, changeable, minibus, oilfield, woollen, congratulation, dictation, headmistress, dumpling, thermos, ripen, typist, stewardess, shortcoming, sharpener, airmail, seashell, sunburnt, semicircle, trolleybus, greengrocer, schoolbag, salesgirl, videophone, ambassadress, stateswoman

新词的 `cefr` 分布：

| 等级 | 词数 |
| --- | ---: |
| A1 | 1 |
| A2 | 5 |
| B1 | 5 |
| B2 | 7 |
| C1 | 31 |
| C2 | 0 |

同词性 CEFR-J：18。Zipf 分段：31。A1 是 `grandparent`（名词 A1）。A2 是 pollute、terrify、toothache、raincoat、policewoman。B1 是 scold、dustbin、westwards、schoolmate、retell。B2 是 shopkeeper、punctual、radium、overcoat、fingernail、astonish、saleswoman。

## 拼写

没有把还能分开搜索的拼写并成一条，也没有改已有卡。

- `woollen` 是英式。美式 woolen 不在这份考纲里，也不在现有词库里。
- `westwards` 比已入库的 `westward` 多一个 s，各用各的 id。
- `sunburnt` 是英式。美式 sunburned 不在库里。
- 连写的考纲词保留连写：oilfield、fingernail、raincoat、dustbin、airmail、seashell、schoolmate、semicircle、trolleybus、schoolbag、videophone。提示里说明也可以分写的那几条。

音标来自本机 espeak-ng 1.51，英式 `en-gb`、美式 `en-us`。重音移到元音前的音节头，闪音 `ɾ` 写成 `t`，`ɹ` 写成 `r`，成节辅音展开。TRAP 元音、丢掉的 r、以及 grandparent、congratulation、headmistress、ambassadress、schoolbag、trolleybus、airmail、stewardess、sunburnt、semicircle 的重音，在 `scripts/build_batch18.py` 的 `IPA_OVERRIDE` 里改过，审计文件标成 `espeak-ng+override`。没有用打乱表里的音标。

## 扩展词

每张新卡都处理了词族、近义、反义，并在相关形式需要提醒时写了提示。词族尽量写到考试用得上的派生词，格式是「词 (词性 简短中文)」。近义和反义写成「词（中文）」。反义词只放在 `ant`，不放进 `syn`。扩展词可以是考纲以外的真实英语词，但不会变成新的目录词头，也不发明词。

没有干净派生词的具体名词，`fam` 留空。没有干净近义词的，`syn` 留空。没有干净反义词的，`ant` 留空，不硬凑一对。成对的才写入 `ant`，例如 pollute / purify、punctual / late、scold / praise、terrify / reassure、changeable / constant、shortcoming / strength、westwards / eastwards。

`headmistress`、`stewardess`、`policewoman`、`saleswoman`、`salesgirl`、`ambassadress`、`stateswoman` 仍是考纲词，各自单独成卡。提示里写出现在更常用的中性说法，不改已经入库的 headmaster、steward、policeman、salesman、ambassador、statesman。

## 语言

例句仍是上面英文、下面中文。每张卡两句：第一句短，第二句更长。敏感或容易写偏的词只收校园里站得住的用法：`radium` 只讲化学史和实验室边界，`pollute` 和 `oilfield` 只讲环境与地理阅读，`scold` 只是口头责备，`terrify` 不写如何吓人，`sunburnt` 不写如何晒伤。`terrific` 在提示里和 terrify 分开。

## 媒体

23 个新词的目录 id 在 `public/atlas/` 里已经有未挂到任何卡上的上游插画、缩略图、英音和美音。id 与目录 id 相同，文件按原路径使用，没有复制，也没有覆盖。`illustrated` 从 3063 增到 **3086**。

26 个新词没有同 id 的上游图，也没有同 id 的上游词头录音。没有跑 `scripts/atlas/gen_images.py`。这 26 张图留空，不借用别的词的画。媒体位是 30（英音、美音、两条例句，没有图）：

shopkeeper, forgetful, shaver, bridegroom, oilfield, fingernail, dictation, headmistress, dumpling, thermos, shortcoming, policewoman, sharpener, westwards, seashell, sunburnt, schoolmate, saleswoman, semicircle, trolleybus, greengrocer, schoolbag, salesgirl, videophone, ambassadress, stateswoman

这 26 个词的词头用本地 Kokoro 补了。美音 `af_heart`、`en-us`、语速 1.0；英音 `bf_emma`、`en-gb`、语速 1.0。只读孤立词头，单声道 44.1 kHz、64 kbps，尾部垫 0.08 秒。稿和 SHA-256 在 `data/batch-18-headword-audio.json`。先前的词头 provenance 文件没有改。`voiced`（英音位）从 3235 增到 **3284**。美音同样是 3284。更早那些本来就没有词头录音的卡，本批没有补。

新词的两条例句都用本地 Kokoro `af_heart`、美式、语速 1.0 录。已经挂在旧卡上的例句录音没有重录。同 id 上未挂到旧卡的上游例句文件换成了新句子，共 24 个路径，否则新卡会播错句子。稿和 SHA-256 在 `data/batch-18-sentence-audio.json`。时长没有超出中位数 0.65–2.2 倍的离群句。`data/sentence-audio-provenance.json` 只为这 49 张新卡追加了核对脚本。开屏「欢迎打开高考词图」没有重录。

## 校验

- `npm test`：28 项通过。
- `npm run check:atlas`：3446 词，6885 条例句，illustrated 3086，英音 3284，美音 3284，例句录音 3446，第二条例句录音 3439，verified 与例句一致，withheld 0，errors 0。`oneExample` 警告仍是 7，是原先只有一条例句的卡。`headwordNotInExample` 和 `missingIpa` 都是 0。
- `ATLAS_BASE=/word-atlas-gaokao/ npm run build`：通过。
- 已有 3397 张卡的 JSON 与起点提交逐条一致，`cefr` 和媒体位也没有变。近义栏和反义栏没有同一个英语词。
- 没有合并，没有部署，没有推到 `main`。`backup/dark-before-light-2026-11-13` 仍是 `3ab32bbe6ee7df121bfdbcbc3000a815b3bb2269`。开屏口播 SHA-256 仍是 `641e1f3d138c4a4b69027a24efac36e40440f4edfeb7615fbb42be5470cc45c9`。网页 meta 里仍写着约 2597 的那两行没有改。`src/` 界面没有改。
