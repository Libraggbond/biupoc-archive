---
title: Apache Tika 资源管理错误漏洞
cve: ''
severity: 中危
type: 其他
vendor: apache
product: Apache Tika
published: '2022-05-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/De_U59bsVt2bht9h6HO_pqBz5i9ZMXPLof7V88HeYTzTvRlOvpNYsN6yVNZSHFH7pouUGoVtWh46fDybrhLi
references: []
---

# Apache Tika 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/De_U59bsVt2bht9h6HO_pqBz5i9ZMXPLof7V88HeYTzTvRlOvpNYsN6yVNZSHFH7pouUGoVtWh46fDybrhLi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Apache Tika
- **收录日期**：2022-05-25
- **PoC 状态**：Not yet public

## 描述

Apache Tika是美国阿帕奇（Apache）基金会的一个集成了POI（使用Java程序对MicrosoftOffice格式文档提供读和写功能的开源函数库）、Pdfbox（读取和创建PDF文档的纯Java类库）并为文本抽取工作提供了统一界面的内容抽取工具集合。 Apache Tika 1.28.2 和 2.4.0 之前版本存在安全漏洞，该漏洞源于 BPG 解析器可能会在精心制作的文件上分配不合理的内存量。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
