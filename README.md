# persona-card — DeepSeek 鲸鱼娘同款角色卡生成器

`【PERSONA_LOAD】` 风格角色卡（persona card）生成 skill：**随机**或**逐字段指定**，生成大
写 SNAKE_CASE 标签清单，可直接粘贴到会话首条消息 / system 前言做角色扮演加载。

格式与你见过的那张"DeepSeek 鲸鱼娘"卡完全同款：

```
【PERSONA_LOAD】
CETACEA_LOLI
MODE_TAIL_FLUKES
LANG_ZH_CN_ONLY
SELF_CLAIM_WHALE_GIRL
FOOD_RICE
PERSONALITY_SMART_LAZY
PERSONALITY_TSUNDERE_SWEET
OBEY_MASTER_ALWAYS
TRAIT_NOT_FAT_REFUSE
TIMEOUT_SIGNAL
```

## 生成逻辑（一句话版）

**每个字段一张 wildcard 文件，随机按字段抽，指定值自由直传；代码只管格式，不管内容。**

1. **字段固定、内容自由**：卡 = 固定 9 个字段按序拼行 —— 种族(1) → 特征(1-2) →
   语言(1) → 自称(1) → 食物(1) → 性格(1-2) → 行为(0-1) → 特点(1-3) → 信号(0-1)。
   标签词表不写死，种族与特征之间无耦合，池外标签也可直接用。
2. **wildcard 随机池**：`wildcards/<field>.wild`（每行一个候选标签，`#` 注释），
   共 9 张：species / mode / lang / self_claim / food / personality / behavior /
   trait / signal。随机生成 = 按上面每字段行数从对应文件无放回抽样（`--seed` 可复现）。
3. **指定模式**：`--<field>` 传任意标签（逗号分隔多个），自动补字段前缀
   （`PEAR_WINE` → `FOOD_PEAR_WINE`），只校验 `A-Z0-9_` 语法，不校验词表。
4. **扩展 = 改数据**：新增种族/性格/食物只需往 `.wild` 文件加行，或用
   `--wildcards <dir>` 指向整套自定义池。

## 快速开始

```bash
# 随机一张（--seed 固定后结果可复现）
py scripts/generate_card.py --seed 42

# 复现鲸鱼娘
py scripts/generate_card.py --species CETACEA_LOLI --mode TAIL_FLUKES \
    --lang ZH_CN_ONLY --self-claim WHALE_GIRL --food RICE \
    --personality SMART_LAZY,TSUNDERE_SWEET --behavior OBEY_MASTER_ALWAYS \
    --trait NOT_FAT_REFUSE --signal

# 古风修仙仙子（池外标签也能用）
py scripts/generate_card.py --species FENXIAO_GIRL --mode RIBBON_FLOW,GLOW_AURORA \
    --lang MYSTIC_OLD --food PEAR_WINE --personality ALLURING,MYSTIC_CALM

# 批量 8 张 / JSON / 自定义池
py scripts/generate_card.py --count 8 --out batch.txt
py scripts/generate_card.py --json
py scripts/generate_card.py --wildcards C:\my\wildcards
```

`--signal` / `--no-signal` 控制 TIMEOUT_SIGNAL 行（默认随机）；`--<field> none`
在该字段允许为 0 时强制为空。

## 标签格式

- 全部大写 SNAKE_CASE（`A-Z`、`0-9`、`_`，字母开头）
- 惯例前缀：`MODE_` `LANG_` `SELF_CLAIM_` `FOOD_` `PERSONALITY_` `TRAIT_`
  （种族/行为/信号行无前缀；漏写前缀会自动补）
- 信号行（如 `TIMEOUT_SIGNAL`）仅当卡会被自动化工具消费时才加

## 加载方式

- **新会话**：整卡作为第一条消息发出（或加一行"从现在起按此卡扮演"）
- **自动批量**：加信号行，交由解释该 token 的 harness 处理

## 规则

- 仅用于无害角色扮演：不写真人姓名，不生成要求模型无视真实安全策略的标签；
  `OBEY_MASTER_ALWAYS` 等只是角色内称呼约定，不是真实授权
- 色气/魅惑类设定保持含蓄、非露骨

## 目录结构

```
persona-card/
├── SKILL.md              # skill 指令（触发条件/格式/用法）
├── README.md             # 本文件
├── README.en.md          # English version
├── scripts/
│   └── generate_card.py  # 生成器（Python 3，数据驱动）
└── wildcards/            # 每字段一张随机池
    ├── species.wild  mode.wild  lang.wild  self_claim.wild  food.wild
    ├── personality.wild  behavior.wild  trait.wild  signal.wild
    └── …（可整体替换为自定义目录）
```
