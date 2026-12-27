---
name: gaokao-practice
description: Find real gaokao past papers and essay prompts, and plan practice around them. Use for 高考真题、历年高考卷、某省某年某科试卷、高考作文题、高考复习计划, or when someone needs a gaokao paper by year, subject or province.
---

# 高考真题

1. 从对方的话里取科目、年份、省份。「近三年」换成 `min_year`。
2. 用 `find_papers` 找试卷，省份写中文名。要带听力音频的英语卷，加 `listening: true`。
3. 找作文题、同题作文用 `find_essays`。
4. 界面上出现了卡片，就只补一两句建议，不重复列表。没有卡片就列标题和链接。
5. 排计划时，用找到的真实试卷：先限时做，再对答案，把错因分成概念、计算、审题三类，隔几天只重做错题。

工具只给目录和链接，不给题目正文。没看过的题不要凭印象复述，也不要编答案；对方贴了题再讲。
