---
title: 万户OA logindownload.jsp 任意文件读取漏洞
cve: ''
severity: 中危
type: Info-Disclosure
vendor: 万户
product: 万户OA
published: '2024-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/j656PElGyr-HjYYv_oyWym8NzubUxdhQld67FK7L7pmetI6GJtAAkyDRJn5I5F1guQGZOks6HggDRR0XqmG-l4ub8B0ovPTujtNOg8KK
references:
- https://www.secevery.com/toBugInfo?id=1861362985601908737
- https://cn-sec.com/archives/2987895.html
- https://zhousa.com/archives/59820.html
- http://download.csdn.net/blog/column/12593339/137795303
---

# 万户OA logindownload.jsp 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/j656PElGyr-HjYYv_oyWym8NzubUxdhQld67FK7L7pmetI6GJtAAkyDRJn5I5F1guQGZOks6HggDRR0XqmG-l4ub8B0ovPTujtNOg8KK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Info-Disclosure
- **影响产品**：万户OA
- **收录日期**：2024-07-18
- **PoC 状态**：Not yet public

## 描述

万户OA存在任意文件读取漏洞。此漏洞是由于logindownload.jsp对接收的消息缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1861362985601908737
- https://cn-sec.com/archives/2987895.html
- https://zhousa.com/archives/59820.html
- http://download.csdn.net/blog/column/12593339/137795303
