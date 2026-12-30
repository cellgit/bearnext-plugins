---
name: markdown-to-pdf
description: Write a document and typeset it as a finished PDF, or turn an existing Markdown file into one, using 108 templates with good Chinese typography. Use when someone wants a PDF, a printable document, or a report, minutes, invoice, quotation, contract, official document, thesis, résumé, exam paper or certificate laid out (转 PDF、导出 PDF、排版、打印、周报、会议纪要、报价单、公文、论文、简历、试卷、证书).
---

# Markdown 转 PDF

1. 已经有 `.md` 文件：直接用 `convert_to_pdf`，`file` 写完整路径。文档里没写 `template:`、又看得出是哪类文档，就先 `list_templates` 挑一个，用 `template` 参数传，不改用户的文件。
2. 要新写一份：`list_templates` 挑模板，`get_template` 看它认哪些字段和样例，照样例的结构写成 `.md` 存下来，再排。留着 `.md`，以后好改。
3. 样例里的人名、数字都是编的，不要抄进用户的文档。用户没给的信息就不写那个字段，要紧的问一句。
4. 要图表、甘特图、签名栏、二维码、公式，先看 `writing_guide`。
5. 结果里说「有几处要改」，就照行号改好再排一次。改不了的（比如图片确实没有）告诉用户。
6. 只是换纸张、边距、字体、颜色，用 `options`，不用动文档。
7. 说 PDF 已经有了：先问用户能不能盖掉，再加 `overwrite: true`。
8. 排好后告诉用户 PDF 在哪、几页。能看 PDF 的话，自己先看一眼版面。

「通用文档」「极简笔记」在用户电脑上排，第一次要下载排版引擎和字体，可能要等一分钟，先说一声。
其他模板会把文档和图片送到国内的服务器上排，排完就删。用户说过文档不能外传，就只用这两个。
