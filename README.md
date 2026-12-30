# bearnext 插件

说一句话，找到听得懂的英语播客。

![说一句话，找到听得懂的英语播客](docs/cover.png)

在 Claude、ChatGPT、Codex、Antigravity 和 T3 Code 里找英语听力、高考真题、考研真题，把 Markdown 排成 PDF。免费，不用登录。

| 插件 | 能做什么 |
| --- | --- |
| `podcast-english` | 按话题、难度、语速和时长找英语播客，给练法 |
| `gaokao-papers` | 找历年高考卷、高考作文题 |
| `kaoyan-papers` | 找考研政治、英语一、数学一真题 |
| `markdown-to-pdf` | 把 Markdown 排成 PDF，108 个模板 |

前三个插件是一个 MCP 地址加一份使用说明（skill）。服务在网站仓库的 `server/mcp`，这里不含服务代码。

`markdown-to-pdf` 装在你自己的电脑上，「通用文档」「极简笔记」在本机排，其他模板在国内服务器上排，排完就删。要装 Node.js 20 以上，只能用在 Claude Code、Codex、Antigravity 里。用法见 [AI 插件](https://pdf.bearnext.com/ai)。

## 装

用哪个装哪个。下面以 `podcast-english` 为例，别的换成表里的名字。

Claude Code：

```bash
claude plugin marketplace add cellgit/bearnext-plugins
claude plugin install podcast-english@bearnext
```

Codex：

```bash
codex plugin marketplace add cellgit/bearnext-plugins
codex plugin add podcast-english@bearnext
```

Antigravity：

```bash
agy plugin install https://github.com/cellgit/bearnext-plugins/tree/main/plugins/podcast-english
```

### 全部安装

Antigravity 一条命令装全部：

```bash
agy plugin install https://github.com/cellgit/bearnext-plugins
```

Claude Code 和 Codex 要逐个装。

### 不用插件

前三个插件在 Claude、ChatGPT、T3 Code 的桌面版直接填 MCP 地址，步骤见 [播客学英语](https://podcast.bearnext.com/ai)、[高考真题](https://exam.bearnext.com/ai)、[考研真题](https://master.bearnext.com/ai)。

## 改

清单由 `python3 build.py` 生成，改名称、介绍、版本号都改 `build.py`。`skills/` 和 `assets/` 直接改。`markdown-to-pdf/server/server.mjs` 是网站仓库打包出来的，不在这里改。改完校验：

```bash
claude plugin validate --strict . && for p in plugins/*; do claude plugin validate --strict $p; agy plugin validate $p; done
```

Antigravity 会提示忽略了别家的文件，是正常的：一个目录里放了几家的清单。
