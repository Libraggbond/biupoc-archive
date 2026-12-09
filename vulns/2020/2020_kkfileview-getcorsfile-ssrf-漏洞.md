---
title: kkFileView getCorsFile ssrf 漏洞
cve: ''
severity: 高危
type: SSRF
vendor: keking
product: kkFileView
published: '2020-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DcyjOYgeTASZlfUh4C43QIpHhP5fGmjrZBSy7ybMelQ4B4kK_O7S4tibGLnK0k1pgnNp37J3HmQ
references:
- https://stack.chaitin.com/vuldb/detail/9372e143-9f88-40ad-a6c2-960ec230ecce
---

# kkFileView getCorsFile ssrf 漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DcyjOYgeTASZlfUh4C43QIpHhP5fGmjrZBSy7ybMelQ4B4kK_O7S4tibGLnK0k1pgnNp37J3HmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SSRF
- **影响产品**：kkFileView
- **收录日期**：2020-06-14
- **PoC 状态**：Not yet public

## 描述

Keking KkFileview是中国凯京科技（Keking）公司的一个 Spring-Boot 打造文件文档在线预览项目。kkFileView 存在安全漏洞，该漏洞源于。通过 /getCorsFile 中的 urlPath 参数发现存在SSRF漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/9372e143-9f88-40ad-a6c2-960ec230ecce
