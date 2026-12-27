# bearnext 插件

说一句话，找到听得懂的英语播客。也能找高考、考研真题。免费，不用登录。

![说一句话，找到听得懂的英语播客](docs/cover.png)

在 Claude、ChatGPT、Codex、Antigravity 和 T3 Code 里都能用。

| 插件 | 能做什么 |
| --- | --- |
| `podcast-english` | 按话题、难度、语速和时长找英语播客，给练法 |
| `gaokao-papers` | 找历年高考卷、高考作文题 |
| `kaoyan-papers` | 找考研政治、英语一、数学一真题 |

每个插件是一个 MCP 地址加一份使用说明（skill）。服务在网站仓库的 `server/mcp`，这里不含服务代码。

## 装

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

Antigravity，一次装三个：

```bash
agy plugin install https://github.com/cellgit/bearnext-plugins
```

另外两个把 `podcast-english` 换成 `gaokao-papers` 或 `kaoyan-papers`。

Claude、ChatGPT、T3 Code 的桌面版直接填 MCP 地址，步骤见 [播客学英语](https://podcast.bearnext.com/ai)、[高考真题](https://exam.bearnext.com/ai)、[考研真题](https://master.bearnext.com/ai)。

## 改

清单由 `python3 build.py` 生成，改名称、介绍、版本号都改 `build.py`。`skills/` 和 `assets/` 直接改。改完校验：

```bash
claude plugin validate --strict . && for p in plugins/*; do claude plugin validate --strict $p; agy plugin validate $p; done
```

Antigravity 会提示忽略了别家的文件，是正常的：一个目录里放了几家的清单。
