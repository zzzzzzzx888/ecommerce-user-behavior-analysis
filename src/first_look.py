"""
第一天的第一眼 EDA：用最少的代码回答三个问题
1. 数据长什么样？（shape / 字段 / 样例）
2. 数据"脏"在哪？（缺失 / 重复 / 非法值）
3. 数据大致呈现什么规律？（行为分布 / 时间趋势）

运行：python src/first_look.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw" / "events.csv"
FIG_DIR = ROOT / "output" / "figures"

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def main() -> None:
    if not DATA.exists():
        raise SystemExit("找不到 data/raw/events.csv，请先运行 generate_sample_data.py")

    df = pd.read_csv(DATA, parse_dates=["timestamp"])

    print("=" * 60)
    print("1. 数据长什么样？")
    print("=" * 60)
    print(f"行数: {len(df):,} | 列数: {df.shape[1]}")
    print(f"列: {list(df.columns)}")
    print(f"\n前 5 行:\n{df.head().to_string(index=False)}")
    print(f"\n字段类型:\n{df.dtypes.to_string()}")

    print("\n" + "=" * 60)
    print("2. 数据脏在哪？")
    print("=" * 60)
    print(f"完全重复行: {df.duplicated().sum():,}")
    print(f"时间戳缺失: {df['timestamp'].isna().sum():,}")
    print(f"行为类型非法值: {(~df['behavior_type'].isin(['pv', 'cart', 'fav', 'buy'])).sum():,}")
    print(f"\n各列缺失数:\n{df.isna().sum().to_string()}")

    print("\n" + "=" * 60)
    print("3. 数据大致规律")
    print("=" * 60)
    print("行为类型分布:")
    print(df["behavior_type"].value_counts().to_string())
    print(f"\n时间范围: {df['timestamp'].min()} ~ {df['timestamp'].max()}")
    print(f"独立用户数: {df['user_id'].nunique():,}")
    print(f"独立商品数: {df['item_id'].nunique():,}")

    daily = (
        df.dropna(subset=["timestamp"])
        .set_index("timestamp")
        .resample("D")
        .size()
        .rename("events")
    )
    print(f"\n每日行为量（前 5 天）:\n{daily.head().to_string()}")

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 4))
    daily.plot(ax=ax, color="#185FA5", linewidth=1.5)
    ax.set_title("每日行为量趋势")
    ax.set_xlabel("日期")
    ax.set_ylabel("行为数")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    out = FIG_DIR / "01_daily_events.png"
    fig.savefig(out, dpi=120)
    print(f"\n[OK] 图表已保存: {out}")


if __name__ == "__main__":
    main()
