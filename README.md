# Persona Card Generator

[English](README.en.md)

基于 Python 和 wildcard 文本池的角色标签生成工具。它按固定字段顺序生成 `【PERSONA_LOAD】` 卡片，支持随机抽样、指定字段、批量输出和 JSON。

项目名称来源于社区角色卡用法，不代表 DeepSeek 官方产品或协议。卡片是提示词文本；格式正确不能证明模型会稳定遵循角色、形成持久记忆或获得额外权限。

## 生成规则

字段顺序为 species → mode → lang → self_claim → food → personality → behavior → trait → signal。各字段从 `wildcards/<field>.wild` 抽取；指定值可超出词表，按字段补充前缀并检查大写标签语法。

随机模式对单字段进行无放回抽样。`--seed` 配合同一版本的词表和运行环境用于重复生成；修改词表可能改变结果。

## 使用

需要 Python 3，在仓库根目录：

```bash
python scripts/generate_card.py --seed 42
python scripts/generate_card.py --count 8 --out batch.txt
python scripts/generate_card.py --json
python scripts/generate_card.py --wildcards /path/to/custom-pools
python scripts/generate_card.py --species ROBOT --mode UTILITY --lang EN_ONLY --self-claim ASSISTANT --food ENERGY --personality CURIOUS --behavior none --trait CAREFUL --no-signal
```

多标签用逗号分隔；允许空字段时，`--<field> none` 强制为空。`--signal` / `--no-signal` 控制信号行。只有消费卡片的 harness 实现了对应解释时，`TIMEOUT_SIGNAL` 等标签才有操作意义。

将输出作为角色会话的提示词输入。标签中的服从或角色称呼仅是设定，不改变系统权限、工具授权或真实安全约束。

## 文件与验证边界

- [SKILL.md](SKILL.md)：格式与调用说明。
- [generate_card.py](scripts/generate_card.py)：生成与语法处理。
- [wildcards/](wildcards/)：各字段候选池，可替换为自定义数据。

本工具验证的是格式，不验证语义一致性、角色品质或跨模型遵从性。评估这些目标需要固定模型、任务、采样条件和独立量表。用户应检查生成内容及素材适用性。

本仓库当前未提供顶层 `LICENSE`。
