# 电商用户行为数据分析平台

> 一个从 0 到 1 的完整数据分析项目：数据生成 → 清洗 → SQL 分层 → 指标体系 → 交互看板 → 部署上线。

## 项目背景

（待补充：用 2-3 句话说明业务场景。示例：本项目模拟某电商平台 30 天内的用户行为日志，通过漏斗、留存、RFM 等分析方法，回答"用户从哪里流失""哪类用户最有价值"两个业务问题。）

## 技术栈

Python · Pandas · SQLite/DuckDB · Streamlit · Plotly · Git

## 目录结构

```
ecommerce-user-behavior-analysis/
├── data/
│   ├── raw/           # 原始数据（不进 Git）
│   └── processed/     # 清洗后数据与 SQLite 库
├── notebooks/         # 探索性分析与指标体系 Notebook
├── src/               # 可复用的 Python 脚本
├── output/figures/    # 分析图表
├── reports/           # 分析报告
├── docs/              # 数据字典、设计文档
├── requirements.txt
└── README.md
```

## 快速开始

```bash
# 1. 创建虚拟环境并激活
python -m venv venv
source venv/bin/activate          # Windows Git Bash
# Windows PowerShell: venv\Scripts\activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 生成示例数据（真实数据集未就位时）
python src/generate_sample_data.py --rows 100000 --days 30

# 4. 运行分析（第 2-4 周逐步补充）
# python src/clean.py
# python src/load_sql.py
# streamlit run app.py
```

## 数据集说明

- **示例数据**：`src/generate_sample_data.py` 生成，用于开发调试
- **真实数据**：Kaggle "eCommerce behavior data from multi category store"（待补充链接与下载说明）

## 分析模块

| 模块 | 状态 | 说明 |
|---|---|---|
| 数据清洗 | 待开发 | 缺失值、异常值、去重 |
| SQL 分层 | 待开发 | ODS → DWD → DWS |
| 活跃分析 | 待开发 | DAU / WAU / 时段分布 |
| 转化漏斗 | 待开发 | 浏览 → 加购 → 购买 |
| 留存分析 | 待开发 | Cohort 留存矩阵 |
| RFM 分群 | 待开发 | 用户价值分层 |
| 交互看板 | 待开发 | Streamlit 多页面应用 |

## 在线 Demo

（第 5 周补充 Streamlit Cloud 链接）
