---
title: 金和OA Dealxml.aspx XML外部实体注入漏洞
cve: ''
severity: 高危
type: XML注入
vendor: 金和
product: 金和OA
published: '2025-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kE4OesLYMUd9AyR8BcFpdLqia5g00pcQQxeB8eCPtxZ_5ir8-yC1Ikd2_ssufVokF5tU0y9MmtfIQZyECNAnrrVTE7I91r-uTlmtJA
references:
- https://mrxn.net/jswz/jhsoft-DealXml-xxe.html
- https://ddpoc.com/DVB-2025-9729.html
- https://cn-sec.com/archives/4298238.html
- https://www.yingjikeji.cn/sys-nd/667.html
- https://ddpoc.com/news.html
---

# 金和OA Dealxml.aspx XML外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kE4OesLYMUd9AyR8BcFpdLqia5g00pcQQxeB8eCPtxZ_5ir8-yC1Ikd2_ssufVokF5tU0y9MmtfIQZyECNAnrrVTE7I91r-uTlmtJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：金和OA
- **收录日期**：2025-07-24
- **PoC 状态**：Not yet public

## 描述

金和OA C6 Dealxml.aspx接口处存在XML实体注入漏洞，攻击者可利用xxe漏洞获取服务器敏感数据，可读取任意文件以及ssrf攻击，存在一定的安全隐患。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-DealXml-xxe.html
- https://ddpoc.com/DVB-2025-9729.html
- https://cn-sec.com/archives/4298238.html
- https://www.yingjikeji.cn/sys-nd/667.html
- https://ddpoc.com/news.html
