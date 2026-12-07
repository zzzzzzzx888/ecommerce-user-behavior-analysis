"""
生成模拟电商用户行为数据，用于开发调试。
真实数据集（Kaggle）就位后，只需替换 data/raw/events.csv 即可，后续代码无需改动。

用法：
    python src/generate_sample_data.py --rows 100000 --days 30

输出：
    data/raw/events.csv
    docs/data_dictionary.md（若不存在则创建初版）
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
DOCS_DIR = ROOT / "docs"


def generate(rows: int, days: int, seed: int = 42) -> pd.DataFrame:
    """生成一份带漏斗逻辑的用户行为日志。"""
    rng = np.random.default_rng(seed)

    n_users = max(500, rows // 20)
    n_items = max(1000, rows // 10)
    n_cats = 500

    # 用户活跃度服从幂律：少数用户贡献大部分行为（真实数据的典型特征）
    zipf_weights = 1.0 / np.arange(1, n_users + 1) ** 0.6
    zipf_weights /= zipf_weights.sum()
    user_ids = rng.choice(np.arange(1, n_users + 1), size=rows, p=zipf_weights)

    item_ids = rng.integers(1, n_items + 1, size=rows)
    category_ids = (item_ids % n_cats) + 1

    # 行为漏斗：pv 占大头，buy 最少
    behavior = rng.choice(
        ["pv", "cart", "fav", "buy"],
        size=rows,
        p=[0.86, 0.07, 0.04, 0.03],
    )

    # 时间戳：均匀落在过去 days 天，白天权重更高
    end = pd.Timestamp("2026-12-06 23:59:59")
    start = end - pd.Timedelta(days=days - 1)
    all_minutes = int((end - start).total_seconds() // 60) + 1
    offsets = rng.integers(0, all_minutes, size=rows)

    # 让 60% 的行为集中在 9:00-22:00（模拟真实作息）
    active_mask = rng.random(rows) < 0.6
    active_offsets = ((9 * 60) + rng.integers(0, 13 * 60, size=active_mask.sum())) + (
        (np.arange(active_mask.sum()) % days) * 24 * 60
    )
    offsets[active_mask] = np.minimum(active_offsets, all_minutes - 1)

    timestamps = start + pd.to_timedelta(offsets, unit="m")

    df = pd.DataFrame(
        {
            "user_id": user_ids,
            "item_id": item_ids,
            "category_id": category_ids,
            "behavior_type": behavior,
            "timestamp": timestamps,
        }
    )

    # 注入少量脏数据，供第 2 周清洗练习：
    # 1) 1% 的 timestamp 缺失
    missing_idx = rng.choice(df.index, size=int(rows * 0.01), replace=False)
    df.loc[missing_idx, "timestamp"] = pd.NaT
    # 2) 少量重复行
    dup_idx = rng.choice(df.index, size=int(rows * 0.005), replace=False)
    dup_rows = df.loc[dup_idx].copy()
    df = pd.concat([df, dup_rows], ignore_index=True)
    # 3) 少量非法行为类型
    bad_idx = rng.choice(df.index, size=int(rows * 0.001), replace=False)
    df.loc[bad_idx, "behavior_type"] = "unknown"

    df = df.sample(frac=1, random_state=seed).reset_index(drop=True)
    df.insert(0, "event_id", np.arange(1, len(df) + 1))
    return df


def write_data_dictionary() -> None:
    path = DOCS_DIR / "data_dictionary.md"
    if path.exists():
        return
    path.write_text(
        """# 数据字典

## events（用户行为日志）

| 字段 | 类型 | 含义 | 备注 |
|---|---|---|---|
| event_id | int | 行为事件 ID | 主键 |
| user_id | int | 用户 ID | 与 item_id 组合可定位唯一行为 |
| item_id | int | 商品 ID | |
| category_id | int | 品类 ID | |
| behavior_type | str | 行为类型 | pv(浏览) / cart(加购) / fav(收藏) / buy(购买) |
| timestamp | datetime | 行为发生时间 | 允许缺失（待清洗） |

## 已知数据质量问题（第 2 周处理）

1. 约 1% 的 timestamp 缺失
2. 约 0.5% 的重复行
3. 约 0.1% 的非法 behavior_type（unknown）

> 真实数据集字段可能不同，拿到真实数据后更新此文件。
""",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="生成模拟电商用户行为数据")
    parser.add_argument("--rows", type=int, default=100000, help="生成的行为条数")
    parser.add_argument("--days", type=int, default=30, help="时间跨度（天）")
    parser.add_argument("--seed", type=int, default=42, help="随机种子")
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    df = generate(args.rows, args.days, args.seed)
    out = RAW_DIR / "events.csv"
    df.to_csv(out, index=False, encoding="utf-8")
    write_data_dictionary()

    print(f"[OK] 已生成 {len(df):,} 行数据 -> {out}")
    print(f"[OK] 时间范围: {df['timestamp'].min()} ~ {df['timestamp'].max()}")
    print(f"[OK] 行为分布:\n{df['behavior_type'].value_counts().to_string()}")
    print(f"[OK] 缺失时间戳: {df['timestamp'].isna().sum()} 行")


if __name__ == "__main__":
    main()
