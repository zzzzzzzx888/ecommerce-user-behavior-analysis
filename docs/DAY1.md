# 第一天详细作战手册（12 月 6 日，周日）

> 今天的目标不是"学会数据分析"，而是**把一个能跑起来的项目从零建起来**。  
> 完成标准：GitHub 上有仓库、本地有环境、数据能生成、脚本能跑出图、有一次 commit。  
> 预计耗时：2–3 小时（含安装等待时间）。

---

## 今日任务清单（做完打勾）

- [ ] 1\. GitHub 建仓库
- [ ] 2\. 本地 Git 初始化 + 第一次提交
- [ ] 3\. Python 虚拟环境 + 安装依赖
- [ ] 4\. 生成示例数据 + 跑通第一眼 EDA
- [ ] 5\. 学会用"面试官视角"看今天的结果

---

## Step 1：GitHub 建仓库（15 分钟）

### 为什么今天就要建？

面试官点开简历上的 GitHub 链接，**第一眼看的是提交记录**。一个有 6 周连续 commit 的仓库，比一个"项目做完了才一次性上传"的仓库可信度高十倍。所以今天就要有第一次提交。

### 操作步骤

1. 打开 <https://github.com/new>
2. Repository name 填：`ecommerce-user-behavior-analysis`
3. Description 填：`end-to-end e-commerce user behavior analytics project with Python, Pandas, SQL and Streamlit`
4. 选 **Public**（简历要给人看，必须公开）
5. **不要**勾选 "Add a README file"（我已经在本地给你写好了，避免冲突）
6. **不要**勾选 .gitignore 和 license（同样已写好；license 可选 MIT，你有空再加）
7. 点 Create repository

创建成功后，页面会显示一段 HTTPS 地址，形如：  
`https://github.com/你的用户名/ecommerce-user-behavior-analysis.git`  
**复制这个地址，Step 2 要用。**

> 如果你没有 GitHub 账号：先去 <https://github.com/signup> 注册，用户名尽量用真名拼音或专业昵称（HR 会看到），头像放一张正常照片。

---

## Step 2：本地 Git 初始化 + 第一次提交（20 分钟）

打开终端。**三种方式任选其一，git 命令完全一样**：

- **方式 A（最简单）**：右键点击任务栏的 Windows 开始按钮 → 选"终端"或"PowerShell"
- **方式 B**：按 `Win + R`，输入 `powershell`，回车
- **方式 C**：开始菜单搜索框输入 `git bash`，回车（你的机器装了 Git，但快捷方式可能藏在 "Git" 文件夹下，所以前两种方式更省事）

后面所有命令在 PowerShell / Git Bash 里都能跑，复制粘贴时注意：PowerShell 里路径用 `E:/ecommerce-user-behavior-analysis`（正斜杠）或 `E:\ecommerce-user-behavior-analysis` 都行。

### 2.1 进入项目目录

```powershell
cd E:/ecommerce-user-behavior-analysis
Get-Location
```

`Get-Location` 应该输出 `E:\ecommerce-user-behavior-analysis`。如果不是，说明路径错了，停下来。

> 如果你用的是 Git Bash，命令是 `cd /e/ecommerce-user-behavior-analysis` 和 `pwd`。

### 2.2 配置 Git 身份（只需做一次）

把引号里的内容换成你自己的：

```bash
git config --global user.name "你的用户名"
git config --global user.email "你的邮箱@example.com"
```

> 这个邮箱最好和 GitHub 账号邮箱一致。不想暴露私人邮箱的话，可以用 GitHub 提供的 noreply 邮箱（在 Settings → Emails 里找）。

### 2.3 初始化并关联远程仓库

```bash
git init
git remote add origin 粘贴你刚才复制的仓库地址
git branch -M main
```

验证关联是否成功：

```bash
git remote -v
```

应该输出两行，每行都有你刚才粘贴的地址。

### 2.4 第一次提交

```bash
git add .
git commit -m "chore: initialize project structure and day-1 scripts"
git push -u origin main
```

`git push` 时可能弹出 GitHub 登录窗口，按提示登录即可。

**验收**：刷新 GitHub 仓库页面，能看到 README.md、requirements.txt 等文件，说明成功。

> **常见报错**：`fatal: could not read Username` —— 说明认证没配置好。现代 GitHub 已经不支持密码 push，需要用 Personal Access Token（在 Settings → Developer settings → Personal access tokens → Generate new token，勾选 repo 权限），或者安装 GitHub Desktop 用图形界面登录。卡住的话告诉我，我带你配。

---

## Step 3：Python 虚拟环境 + 安装依赖（30–40 分钟，含等待）

### 为什么要用虚拟环境？

面试官很爱问："不同项目依赖版本冲突怎么办？" 虚拟环境就是标准答案。每个项目一个独立的 Python 环境，互不污染。

### 3.1 检查 Python 版本

```powershell
python --version
```

你机器上已经装了 **Python 3.13.14**，满足要求。requirements.txt 我已改成兼容 3.13 的版本，直接装即可。

### 3.2 创建并激活虚拟环境

```powershell
python -m venv venv
.\venv\Scripts\activate
```

激活成功后，命令行提示符前面会出现 `(venv)`。

> 如果提示"禁止运行脚本"，先执行 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`，再重新激活。Git Bash 用户用 `source venv/bin/activate`。

### 3.3 安装依赖

```bash
pip install -r requirements.txt
```

如果下载很慢，用国内镜像：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

**验收**：看到 `Successfully installed ...` 一串包名，最后回到命令行提示符。

> **已处理**：requirements.txt 已改用 `>=` 版本约束，兼容 Python 3.13。

---

## Step 4：生成数据 + 跑通第一眼 EDA（30 分钟）

### 4.1 生成示例数据

```bash
python src/generate_sample_data.py --rows 100000 --days 30
```

预期输出类似：

```
[OK] 已生成 100,502 行数据 -> E:\ecommerce-user-behavior-analysis\data\raw\events.csv
[OK] 时间范围: 2025-12-07 01:00:00 ~ 2026-12-06 23:00:00
[OK] 行为分布:
pv      86,431
cart     7,012
fav      4,002
buy      3,001
unknown    56
[OK] 缺失时间戳: 1,005 行
```

> 为什么先生成模拟数据，不直接下载 Kaggle 真实数据？  
> 因为 Kaggle 下载需要注册、同意规则、可能要 API token，第一天容易被这些杂事卡住。**先用模拟数据把全流程跑通，第 2 周再替换成真实数据**——这是工程师的"先跑通再优化"思维，面试时讲出来是加分项。

### 4.2 跑第一眼 EDA

```bash
python src/first_look.py
```

预期输出分三段：

1. **数据长什么样**：10 万行、7 列、前 5 行样例
2. **数据脏在哪**：约 500 行重复、约 1000 行时间戳缺失、约 56 行非法行为
3. **数据规律**：行为分布、时间范围、独立用户数、每日趋势图

同时会在 `output/figures/01_daily_events.png` 生成一张图。

**打开这张图看看**，这是你项目里的第一张图。

### 4.3 提交今天的成果

```bash
git add .
git commit -m "data: add sample data generator and first-look EDA"
git push
```

刷新 GitHub，确认有两条 commit。

---

## Step 5：用面试官视角复盘今天（15 分钟）

打开你生成的 `docs/data_dictionary.md` 和 `first_look.py`，回答下面 5 个问题。**不用写下来，心里过一遍；说不出的，查资料补上。**

### 追问 1：你生成的数据为什么要故意注入脏数据？

> 参考答法：真实业务数据必然有缺失、重复、异常。清洗脚本如果只在"干净数据"上开发，换到真实数据就会崩。先制造脏数据，能让清洗逻辑从一开始就在真实条件下验证。

### 追问 2：为什么用户活跃度用幂律分布，而不是均匀分布？

> 参考答法：真实互联网产品符合"二八定律"，少数活跃用户贡献大部分行为。如果用均匀分布生成数据，后续 RFM 分群就失去意义——所有用户价值都差不多，分不出群。

### 追问 3：pv 占 86%、buy 占 3%，这个比例有依据吗？

> 参考答法：这是模拟电商的典型漏斗比例，浏览远多于购买。真实比例需要从数据里算，不能拍脑袋。我会用真实数据集算一遍再校准（**这句话很重要：承认模拟、知道要验证**）。

### 追问 4：你为什么用 Git 管理数据项目？数据文件不是没进 Git 吗？

> 参考答法：Git 管理代码、配置和分析逻辑；数据文件大且敏感，用 .gitignore 排除，通过脚本或下载链接复现。这样仓库轻量、可复现，也符合数据安全要求。

### 追问 5：如果让你重做今天的事，哪里会改进？

> 参考答法：（开放题，言之有理即可）比如第一天就把真实数据集下载放进 data/raw，或者把 EDA 写成 Notebook 方便逐步展示。

---

## 今日 FAQ

**Q：Git Bash 里 `cd /e/...` 不生效？**  
A：Git Bash 的 E 盘写法是 `/e/`，不是 `E:\`。也可以直接 `cd "E:/ecommerce-user-behavior-analysis"`（用正斜杠加引号）。

**Q：`python` 命令不识别？**  
A：试试 `py --version`。Windows 上 Python 启动器有时叫 `py`，那就把文档里所有 `python` 换成 `py`。

**Q：生成的图表中文显示成方块？**  
A：`first_look.py` 里已经配了 SimHei/微软雅黑。如果还不行，说明系统字体问题，不影响分析，先往下走。

**Q：今天没做完怎么办？**  
A：Step 1–2 必须今天做完（仓库和 commit 是心理起点），Step 3–4 可以明晚补。**连续 commit 比单日高强度更重要。**

---

## 明天预告（第 2 天，12 月 7 日）

明天做两件事：

1. **用 Jupyter 重做今天的 EDA**——把脚本拆成 Notebook 的 cell，学会"边写边看"的分析方式
2. **写第一个可复用函数**——把"检查缺失值/重复值"封装成函数，这是从"脚本"到"工程"的第一步

明天结束时，你会有一个能在 Jupyter 里展示的 EDA Notebook，以及第一个可以被测试函数。

**现在开始 Step 1 吧。做完任意一步，回来告诉我卡在哪或者完成了什么，我确认后再往下走。**
