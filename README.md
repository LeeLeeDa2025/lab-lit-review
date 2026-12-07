# 文献分享汇总

组会文献分享的长期记录。每次组会汇报过的文献按时间倒序追加，方便随时查阅和回顾。

- **在线查看**：`https://<你的用户名>.github.io/lab-lit-review/`（部署后替换）
- **数据源**：`literature.md` —— 唯一真实来源，网页自动读取并渲染
- **编辑方式**：在 GitHub 网页上直接改 `literature.md`，保存后约 1 分钟生效

---

## 目录结构

```
lab-lit-review/
├── literature.md   # 数据源：Markdown 表格，所有内容都在这里
├── index.html      # 网页：搜索、筛选、展开详情
├── README.md       # 本文件
└── .nojekyll       # 告诉 GitHub Pages 不要用 Jekyll 处理
```

---

## 一、发布到 GitHub Pages

1. 打开 https://github.com/new ，新建一个仓库
   - Repository name：`lab-lit-review`
   - 可见性：**Public**（Pages 免费版需要公开仓库；私有仓库的 Pages 需付费）
   - 不要勾选 "Add a README file"（本地已有）
2. 在本目录下执行（把 `<用户名>` 换成你的 GitHub 用户名）：

   ```bash
   git init
   git add .
   git commit -m "init: 文献分享汇总"
   git branch -M main
   git remote add origin https://github.com/<用户名>/lab-lit-review.git
   git push -u origin main
   ```

3. 仓库页面 → **Settings** → 左侧 **Pages**
   - Source 选 `Deploy from a branch`
   - Branch 选 `main`，目录选 `/ (root)`
   - 点 **Save**
4. 等 1–2 分钟，访问 `https://<用户名>.github.io/lab-lit-review/`

> 之后每次只改 `literature.md`，网页会自动更新，无需重新部署。

---

## 二、新增一条文献记录

在 `literature.md` 的表格里**最上方插入一行**（紧跟分隔线 `| --- | ...` 之下），保持字段顺序不变：

```markdown
| 2026-12-14 | 张三 | 文献完整标题 | Nature | 2026 | 实验 | 一到三句话说清核心结论：做了什么、发现了什么、结论是什么。 | 对我们组的意义 / 可借鉴的方法 / 存疑之处。 | https://doi.org/10.xxxx/xxxxx |
```

**字段说明**

| 字段 | 是否必填 | 说明 |
| --- | --- | --- |
| 日期 | 必填 | 组会日期，格式 `YYYY-MM-DD`，用于排序 |
| 汇报人 | 必填 | 姓名，网页会据此生成筛选标签 |
| 标题 | 必填 | 文献标题，尽量保留原文，不要翻译 |
| 期刊 | 选填 | 期刊名或来源（如 `Nature`、`arXiv`、`Cell`） |
| 年份 | 选填 | 发表年份，四位数字 |
| 类型 | 选填 | 建议统一用：`综述` / `实验` / `临床` / `方法学` / `生信`，其他值也能显示 |
| 核心结论 | 必填 | 用中文写，两三句话，避免直接复制摘要 |
| 启发 | 选填 | 讨论中提到的启发、可借鉴点或疑问 |
| 链接 | 选填 | DOI 链接或原文地址，以 `https://` 开头 |

**注意事项**

- 单元格内不要出现裸的 `|` 符号，需要时写成 `\|`
- 不要在单元格里换行；需要分段就分成两条写
- 标题列也可以直接写成 `[标题](链接)`，效果等同于另填链接列

---

## 三、让 AI 直接帮你更新（可选）

如果希望 AI 直接往仓库里提交，需要给一个**只限本仓库**的访问令牌，比全账号授权安全得多：

1. GitHub → 右上角头像 → **Settings**
2. 左下 **Developer settings** → **Personal access tokens** → **Fine-grained tokens**
3. **Generate new token**
   - Token name：`lit-review-bot`
   - Expiration：90 天（到期重发）
   - Repository access：**Only select repositories** → 只勾 `lab-lit-review`
   - Permissions → Repository permissions → **Contents: Read and write**
4. 生成后复制令牌（只显示一次），交给 AI 使用

> 不想给令牌也完全没问题：让 AI 生成改好的整份 `literature.md`，你在网页上粘贴、commit 一次即可，同样是一分钟的事。

---

## 四、日常使用建议

- **查文献**：网页顶部搜索框支持标题、期刊、结论、汇报人模糊搜索；下拉框可按汇报人和类型筛选
- **回顾**：点任意条目展开完整结论和启发
- **找讨论点**：按类型筛「综述」，快速回顾领域全景；按汇报人筛，看某位同学讲过什么
- **版本历史**：每条记录什么时候加的、谁加的，在仓库的 **Commits** 里都能查到
