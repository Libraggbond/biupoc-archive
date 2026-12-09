---
title: 时空智友ERP /formservice/wf XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 时空智友
product: 时空智友ERP
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XpLYT2w-1FvE1SCNj61RUZ2_okSne_nNfcDAutpzsm1DoZUd8dIJHJ-nyiLOLPXlL4ZvBrZVT5xsUZmsdbg6EXYhoH4BTDAfbFhpx4h03ym2NRo7aVIB
references:
- https://cn-sec.com/archives/4879673.html
- https://mrxn.net/jswz/yonyou-updater-startUpdateStudio-xxe.html
- https://www.gm7.org/archives/27275
- https://cn-sec.com/archives/tag/formservice
- https://github.com/zan8in/wy876-POC
---

# 时空智友ERP /formservice/wf XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XpLYT2w-1FvE1SCNj61RUZ2_okSne_nNfcDAutpzsm1DoZUd8dIJHJ-nyiLOLPXlL4ZvBrZVT5xsUZmsdbg6EXYhoH4BTDAfbFhpx4h03ym2NRo7aVIB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：时空智友ERP
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

时空智友ERP的/formservice/wf接口存在XML外部实体注入（XXE）漏洞，该接口接收XML格式的请求数据但未对XML实体进行过滤和限制。攻击者可构造包含恶意外部实体的XML数据发送至该接口，触发XXE漏洞，可导致服务器发起指定的网络请求（如DNS查询），若服务器配置不当，还可能读取服务器本地文件、执行恶意代码等，造成敏感信息泄露、服务器受控等严重风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4879673.html
- https://mrxn.net/jswz/yonyou-updater-startUpdateStudio-xxe.html
- https://www.gm7.org/archives/27275
- https://cn-sec.com/archives/tag/formservice
- https://github.com/zan8in/wy876-POC
