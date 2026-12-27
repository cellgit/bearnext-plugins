#!/usr/bin/env python3
"""三个插件的清单都从这里生成：各家要的文件名和写法不同，内容相同。改了就跑 python3 build.py。
skills/ 和 assets/ 是手写、手放的，不生成。"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
VERSION = "1.0.0"
TEAM = {"name": "bearnext", "url": "https://bearnext.com"}

PLUGINS = [
    {
        "name": "podcast-english", "title": "播客学英语", "site": "https://podcast.bearnext.com",
        "terms": "/terms", "privacy": "/privacy-policy",
        "short": "按水平找英语播客",
        "long": "按话题、难度、实测语速和时长找英语播客，比较节目快慢，拿到适合四六级、雅思等目标的练法。免费，不用登录。",
        "description": "Find English podcast episodes for Chinese speakers by topic, CEFR level, measured speaking speed and length.",
        "keywords": ["english", "podcast", "listening", "cet", "ielts", "英语听力"],
        "prompts": ["找三集讲睡眠的英语播客，四级水平，十分钟以内", "有哪些语速慢的英语播客", "我在准备雅思听力，每天二十分钟怎么练"],
    },
    {
        "name": "gaokao-papers", "title": "高考真题", "site": "https://exam.bearnext.com",
        "terms": "/terms", "privacy": "/privacy",
        "short": "找历年高考卷和作文题",
        "long": "按科目、年份、地区和标题找高考试卷和答案，按年份和主题找高考作文题。免费，不用登录。",
        "description": "Find past papers of the gaokao, China's college entrance exam, by subject, year and province, plus essay prompts.",
        "keywords": ["gaokao", "past papers", "exam", "高考", "真题"],
        "prompts": ["找浙江近三年的高考数学卷", "有听力音频的全国卷英语有哪些", "历年写科技的高考作文题，挑两道给我练审题"],
    },
    {
        "name": "kaoyan-papers", "title": "考研真题", "site": "https://master.bearnext.com",
        "terms": "/terms", "privacy": "/privacy",
        "short": "找历年考研真题",
        "long": "按科目和年份找考研政治、英语一、数学一真题和答案。免费，不用登录。",
        "description": "Find past papers of the kaoyan, China's postgraduate entrance exam: politics, English I and Mathematics I.",
        "keywords": ["kaoyan", "past papers", "exam", "考研", "真题"],
        "prompts": ["找近五年的考研数学一真题", "考研英语一最早能找到哪一年的", "我 12 月考政治，帮我把真题排进每周计划"],
    },
]


def write(path, data):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


for p in PLUGINS:
    at, url = "plugins/" + p["name"], p["site"] + "/mcp"
    base = {
        "name": p["name"], "version": VERSION, "description": p["description"],
        "author": TEAM, "homepage": p["site"] + "/ai", "keywords": p["keywords"],
    }
    # 通用格式（Agent Plugins）：Codex、ChatGPT、Antigravity 读这两个
    write(at + "/plugin.json", {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", **base,
        "extensions": {"com.openai": {"interface": {
            "displayName": p["title"], "shortDescription": p["short"], "longDescription": p["long"],
            "developerName": TEAM["name"], "category": "Education", "capabilities": ["Read"],
            "websiteURL": p["site"], "privacyPolicyURL": p["site"] + p["privacy"], "termsOfServiceURL": p["site"] + p["terms"],
            "defaultPrompt": p["prompts"], "brandColor": "#0E7C6B",
            "composerIcon": "./assets/icon.png", "logo": "./assets/icon.png",
        }}},
    })
    write(at + "/mcp.json", {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {p["name"]: {"type": "streamable-http", "url": url, "extensions": {"com.openai": {"auth": {"type": "none"}}}}},
    })
    # Antigravity 默认只认自己的写法，通用格式还没放开
    write(at + "/.antigravity-plugin/plugin.json", {
        "$schema": "https://antigravity.google/schemas/v1/plugin.json", **base, "displayName": p["title"], "logo": "assets/icon.png",
    })
    write(at + "/mcp_config.json", {"mcpServers": {p["name"]: {"serverUrl": url}}})
    # Claude 读这两个
    write(at + "/.claude-plugin/plugin.json", {**base, "displayName": p["title"]})
    write(at + "/.mcp.json", {"mcpServers": {p["name"]: {"type": "http", "url": url}}})

write(".claude-plugin/marketplace.json", {
    "name": "bearnext", "owner": TEAM, "description": "英语听力、高考真题、考研真题",
    "plugins": [{"name": p["name"], "source": "./plugins/" + p["name"], "description": p["description"], "category": "education"} for p in PLUGINS],
})
write(".agents/plugins/marketplace.json", {
    "name": "bearnext", "interface": {"displayName": "bearnext"},
    "plugins": [{"name": p["name"], "source": {"source": "local", "path": "./plugins/" + p["name"]},
                 "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "category": "Education"} for p in PLUGINS],
})
