# 第十七批选词 / Batch 17 selection

这一批从第十六批终点 `annoy`（wordfreq 3.1.1 英语 Zipf **3.46**）之后继续，加入 **200** 个考纲词头。全库从 3197 增到 **3397** 个词，例句从 6387 增到 **6787**。产品名仍是高考词图。已有 3197 张卡的正文、`cefr`、例句录音、开屏口播和已经配齐的媒体都没有改。没有合并，没有部署。

起点提交是已经合进 main 的第十六批 `585298c844d3a8ebf9c95157b200422a26f6fb5d`。本说明所在提交就是本批 PR head；合并前只核对该提交，不要合并别的提交。PR 说明里会再写一次这个 head SHA。

## 频率来源

公开语料 [wordfreq](https://github.com/rspeer/wordfreq) 3.1.1 的英语 Zipf，`zipf_frequency(word, "en")`。这不是官方考频。词表来自 MIT 许可的 [busiyiworld/maimemo-export](https://github.com/busiyiworld/maimemo-export) `exported/list/高考英语大纲词汇3500.txt`。这次用的就是随任务附上的那一份：`wc -l` 是 **3530**（最后一行没有换行符）。内容是 3531 行，其中 26 个 `#A`–`#Z` 标题，小写去重后是 **3487** 个词头。本批只从这 3487 个词头里选，没有发明词，也没有从任何打乱用的 XLS 里另取词。每一个新词头，包括带连字符的 id，都能对回这份考纲。

多词或带连字符的形式会再试空格或连字符写法，取较高的 Zipf。本窗口里没有词因为这种双写而改分。排序键是两位小数 Zipf 从高到低，同一 Zipf 按 id 字母序。`annoy` 之后、同一 3.46 上还排在它后面、且不在库里的 10 个词都算进窗口，所以本批从 **applaud**（Zipf 3.46）开始，到 **bean curd**（Zipf 2.88，目录 id `bean-curd`）结束。

2.88 上排在 bean curd 之后、留给下一批的还有 1 个：shopkeeper。下一批从 **shopkeeper**（Zipf 2.88）开始。

窗口里已经在库中、因而没有重复加入的是 amaze（3.19，词头已在 main）。另外两条考纲行早就并进已有卡，本批不再另开词头：`O.K.`（id `o-k`，Zipf 2.98）在第五批并进 `okay`；`P.C.`（id `p-c`，Zipf 2.92）在第九批并进 `PC`。已有卡的 `mergedFrom` 和提示都没有改。

`bean` 之前还有 32 个考纲词头不在库里，本批不回头补：31 个是封闭类（the、to、and、of、a、i、is、you、it、be、are、he、but、my、or、we、an、your、his、they、me、their、her、she、them、its、our、him、us、being、am），外加早已并进 `p.m.` 的 `pm`。

`meta.gaokaoFreq` 仍为 `high`，`meta.batch` 为 17。选词行在 `data/batch-17-selection.json`，窗口摘要在 `data/batch-17-window.json`。

## 难度

`cefr` 沿用第十三批以来写明的学习路线，不是考试院分数。门槛仍是 CEFR-J Wordlist 1.6 ALL_sep 词头的 wordfreq 中位数：

- Zipf ≥ 6.4 → A1
- Zipf ≥ 5.9 → A2
- Zipf ≥ 4.18 → B1
- Zipf ≥ 3.74 → B2
- 低于 3.74 → C1

交叉来源仍是《CEFR-J Wordlist Version 1.6》ALL_sep（东京外国语大学投野由纪夫研究室）。词头与本卡第一义项的词性一致时，采用表里的等级。词性对不上、或词头不在表里时，不用别的词性的等级，改用 Zipf 分段。两套都记在 `data/batch-17-cefr.json`。没有改已有卡的 `cefr`。

127 个词采用同词性的 CEFR-J 等级。73 个没有同词性标签，改用 Zipf 分段。本窗口全部低于 3.74，所以这 73 个都是 C1。

其中一词在 CEFR-J 里有别的词性，本卡没有借用：

- `weep` 第一义是动词「哭泣」。表里只有名词 A2。不用名词那一档，Zipf 3.37 低于 3.74，记为 C1。

另外 7 个词同词性对得上，所以用了同词性等级；表里还有另一个词性，没有拿来替换：

- `riddle` 第一义是名词，用名词 B2。表里动词 B1 不用。
- `ache` 第一义是名词，用名词 B1。表里动词 B2 不用。
- `quarrel` 第一义是名词，用名词 B2。表里动词也是 B2，等级相同，仍按名词。
- `jog` 第一义是动词，用动词 B1。表里名词 B2 不用。
- `sneeze` 第一义是动词，用动词 B2。表里名词 B1 不用。
- `yawn` 第一义是动词，用动词 B2。表里名词也是 B2。
- `underline` 第一义是动词，用动词 B1。表里名词 A1 不用。

其余 72 个词头不在 ALL_sep 里，同样记为 C1：

brunch, criterion, flashlight, bathtub, steward, stout, tentative, dusk, broom, noodle, physicist, bedding, bureaucratic, insure, mop, versatile compact disk, abrupt, blouse, mountainous, sow, adolescence, hostess, outspoken, watermelon, bungalow, spade, allocate, rooster, considerate, zipper, excite, hardworking, airspace, ping-pong, merciful, tortoise, typewriter, headmaster, quilt, rectangle, rewind, drawback, fragrant, schoolboy, anecdote, enlarge, gymnasium, howl, circulate, passer-by, sharpen, wrinkle, franc, porridge, violinist, sceptical, bacterium, crayon, smog, wag, seagull, eggplant, grocer, sneaker, postcode, Oceania, outwards, eraser, chopsticks, teapot, chairwoman, bean curd

新词的 `cefr` 分布：

| 等级 | 词数 |
| --- | ---: |
| A1 | 7 |
| A2 | 34 |
| B1 | 46 |
| B2 | 40 |
| C1 | 73 |
| C2 | 0 |

同词性 CEFR-J：127。Zipf 分段：73。

## 拼写

没有把两个还能分开搜索的拼写并成一条。已有卡的提示也没有改写。

- `dialog` 是美式。英式 `dialogue` 已在库里。
- `liter` 是美式「升」。英式 `litre` 已在库里。
- `yoghurt` 是英式。美式 `yogurt` 已在库里。
- `cosy` 是英式。美式 `cozy` 已在库里。
- `sceptical` 是英式。美式 `skeptical` 已在库里。
- `skillful` 与 `skilful` 都在本批，各用各的 id。
- `kilometer` 与 `kilometre` 都在本批。`centimeter` 是美式；英式 `centimetre` 的 Zipf 是 2.55，还在本窗口之后。
- `enquiry` 是英式「询问」。
- `ping-pong` 保留连字符，目录 id 也是 `ping-pong`。
- `passer-by` 保留连字符。复数 passers-by 写在提示里。
- `versatile compact disk` 是两个以上的词，目录 id 是 `versatile-compact-disk`。考纲把它当作 VCD 的展开。标准英语里 VCD 是 Video Compact Disc。已入库的 `digital versatile disk` 是 DVD，不并成一条。
- `bean curd` 是两个词，目录 id 是 `bean-curd`。口语常说 tofu。
- `Oceania` 保留考纲里的大写。

音标来自本机 espeak-ng 1.51，英式 `en-gb`、美式 `en-us`。重音移到元音前的音节头，闪音 `ɾ` 写成 `t`，`ɹ` 写成 `r`，成节辅音展开。TRAP 元音、被连读坏的多词音标、`Oceania`、`mutton` 美音丢掉的 t、`frighten` 美音丢掉的 t、`foresee`、`gymnasium`、`ping-pong`、`passer-by`、`bean curd` 和 `versatile compact disk` 等，在 `scripts/build_batch17.py` 的 `IPA_OVERRIDE` 里改过，审计文件标成 `espeak-ng+override`。`sow` 的词条音标按第一义「播种」，和 `sew` 同音；母猪的读音写在提示里，本卡不列。没有用打乱表里的音标。

## 扩展词

每张新卡都处理了词族、近义、反义，并在相关形式需要提醒时写了提示。词族尽量写到考试用得上的派生词，格式是「词 (词性 简短中文)」。近义和反义写成「词（中文）」。反义词只放在 `ant`，不放进 `syn`。扩展词可以是考纲以外的真实英语词，但不会变成新的目录词头，也不发明词。

没有干净派生词的具体名词，`fam` 留空。没有干净近义词的，`syn` 留空。没有干净反义词的，`ant` 留空，不硬凑一对。成对的才写入 `ant`，例如 simplify / complicate、snowy 没有干净反义所以留空、clumsy / skillful、hardworking / lazy、foggy / clear、fasten / unfasten、outwards / inwards、tasteless 的 tasty 与 tasteful。`blackboard` 的 whiteboard 是另一种板，放在提示里，不放进反义。

## 语言

例句仍是上面英文、下面中文。每张卡两句：第一句短，第二句更长。一个词如果有两个高考里都常见的义项，两个义项都列出，两句分别对着它们。例如 quake 的地震和颤抖，ache 的名词和动词，glare 的强光和怒视，mailbox 的路边信箱和电子邮箱，roundabout 的环岛和转弯抹角，jog 的动词和名词，enlarge 的放大和详述，tasteless 的没味道和不得体。

敏感或容易写偏的词只收校园里站得住的用法：`smoker` 只讲烟草有害，`burglar` 只当新闻和锁门来讲，`firework` 只讲在安全距离外观看，`bacterium` 和 `biochemistry` 只讲课堂，`franc` 按历史阅读、并说明法国现在用欧元，`housewife`、`hostess`、`schoolboy`、`schoolgirl`、`postman`、`chairwoman`、`spokeswoman`、`businesswoman` 说明现在更常用的中性说法，`settler` 按历史课文、并记得当地已经有人。

## 媒体

136 个新词的目录 id 在 `public/atlas/` 里已经有未挂到任何卡上的上游插画、缩略图、英音和美音。id 与目录 id 相同，文件按原路径使用，没有复制，也没有覆盖。`illustrated` 从 2927 增到 **3063**。

64 个新词没有同 id 的上游图，也没有同 id 的上游词头录音。没有跑 `scripts/atlas/gen_images.py`。这 64 张图留空，不借用别的词的画：

hamburger, quake, stout, lemonade, betray, broom, noodle, bedding, bureaucratic, modem, versatile-compact-disk, botany, mountainous, birthplace, smoker, adolescence, apron, biochemistry, outspoken, spade, quarrel, punctuation, airspace, shabby, stair, quilt, rectangle, rewind, seaweed, fragrant, schoolboy, anecdote, breathless, gymnasium, circulate, passer-by, settler, grandchild, millimeter, skillful, spokeswoman, wrinkle, franc, schoolgirl, violinist, crayon, motherland, tremble, tasteless, seagull, eggplant, grocer, kilogram, mutton, yoghurt, barbershop, idiom, businesswoman, chopsticks, skilful, teapot, villager, centimeter, bean-curd

这 64 个词的词头用本地 Kokoro 补了。美音 `af_heart`、`en-us`、语速 1.0；英音 `bf_emma`、`en-gb`、语速 1.0。只读孤立词头，单声道 44.1 kHz、64 kbps，尾部垫 0.08 秒。稿和 SHA-256 在 `data/batch-17-headword-audio.json`。先前的词头 provenance 文件没有改。`voiced`（英音位）从 3035 增到 **3235**。美音同样是 3235。更早那些本来就没有词头录音的卡，本批没有补。

新词的两条例句都用本地 Kokoro `af_heart`、美式、语速 1.0 录。已经挂在旧卡上的例句录音没有重录。同 id 上未挂到旧卡的上游例句文件换成了新句子，共 148 个路径，否则新卡会播错句子。稿和 SHA-256 在 `data/batch-17-sentence-audio.json`。时长没有超出中位数 0.65–2.2 倍的离群句。`data/sentence-audio-provenance.json` 只为这 200 张新卡追加了核对脚本。开屏「欢迎打开高考词图」没有重录。

## 复核修订

独立复核要求先停在这一提交上改提示，不重录、不改英文例句、不改已有 3197 张卡。只动了下面这些第十七批新卡的中文。英文例句、`cefr`、近义、反义和词族都没动，录音文件也没动。

六处截断或重复的提示改成完整的句子：

- `weep`：情绪要庄重，不要写成玩笑。
- `airspace`：这是地理或新闻阅读词，不要写成军事行动说明。
- `bathe`：第二句写用清水浸洗小擦伤。句末改成句号。
- `spokeswoman`：本词仍是考纲词，与 spokesperson 分开记。
- `bacterium`：这是生物课词，只谈课堂观察。
- `spade`：扑克牌里的黑桃也叫 spade。删掉重复的那一句。

另外六处中文不顺或说错了考纲，也只改了提示或中文译文：

- `millimeter`：英式 millimetre 不在这份考纲词表里，提示不再说「本批不另开英式词头」。
- `giraffe`：提示改成复数 giraffes，长脖子是辨认特征。
- `stair`：提示说明一整跑是 stairs，staircase 指整段楼梯。
- `sharpen`：提示写清削铅笔、使判断敏锐，以及反义 blunt。
- `tasteless`：提示写清食物用 tasty、言语用 tasteful，近义记 bland。
- `grandchild`：单数例句和搭配里的「孙辈」改成「孙子或孙女」。英文例句没改。`skillful` 的提示本来就是完整的，没有改。

## 校验

复核修订之后又跑了一遍：

- `npm test`：28 项通过。
- `npm run check:atlas`：3397 词，6787 条例句，illustrated 3063，英音 3235，美音 3235，例句录音 3397，第二条例句录音 3390，verified 与例句一致，withheld 0，errors 0。`oneExample` 警告仍是 7，是原先只有一条例句的卡。`headwordNotInExample` 和 `missingIpa` 都是 0。
- `ATLAS_BASE=/word-atlas-gaokao/ npm run build`：通过。
- 已有 3197 张卡的 JSON 与起点提交逐条一致。近义栏和反义栏没有同一个英语词。
- 没有合并，没有部署，没有推到 `main`。`backup/dark-before-light-2026-11-13` 仍是 `3ab32bbe6ee7df121bfdbcbc3000a815b3bb2269`。开屏口播 SHA-256 仍是 `641e1f3d138c4a4b69027a24efac36e40440f4edfeb7615fbb42be5470cc45c9`。网页 meta 里仍写着约 2597 的那两行没有改。`src/` 界面没有改。
