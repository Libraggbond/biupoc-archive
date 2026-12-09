---
title: metaCRM commonCheckServ XXE漏洞
cve: ''
severity: 中危
type: XXE
vendor: ''
product: metaCRM commonCheckServ
published: '2025-03-07 15:27:44'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bCKfiTkduoGnSWKKTQvpeqLNa2HEoO7AL8vltOdxTpcrHa5ZZMBfjXgY6N3ZywHyjysjjzIkYnSz
references:
- https://mrxn.net/jswz/metasoft-services-ws-dom4j-xxe.html
- https://github.com/kk12-30/2025hvv
- https://www.cisa.gov/news-events/bulletins/sb25-202
---

# metaCRM commonCheckServ XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bCKfiTkduoGnSWKKTQvpeqLNa2HEoO7AL8vltOdxTpcrHa5ZZMBfjXgY6N3ZywHyjysjjzIkYnSz) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：metaCRM commonCheckServ
- **收录日期**：2025-03-07 15:27:44
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/metasoft-services-ws-dom4j-xxe.html
- https://github.com/kk12-30/2025hvv
- https://www.cisa.gov/news-events/bulletins/sb25-202
