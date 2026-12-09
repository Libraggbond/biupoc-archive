---
title: foxcms /index.php/plus/Access/stat 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: ''
product: foxcms
published: '2026-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C8xEgLcN9eknGPsFeTTyVjPV62V_ZStyaEHX5OtL5KB5tNpIyLYKB7JgaazrUZu2CITk_fMwh02BiYuz9P6-v9RC9IFmeS6dqJEl4eNaOUGFzP_6k3ycb2AWiLM
references:
- https://cn-sec.com/archives/5052474.html
- https://www.gm7.org/archives/46867
- https://stemcellsclinical.com/vulnerability?page=4
---

# foxcms /index.php/plus/Access/stat 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C8xEgLcN9eknGPsFeTTyVjPV62V_ZStyaEHX5OtL5KB5tNpIyLYKB7JgaazrUZu2CITk_fMwh02BiYuz9P6-v9RC9IFmeS6dqJEl4eNaOUGFzP_6k3ycb2AWiLM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：foxcms
- **收录日期**：2026-03-13
- **PoC 状态**：Not yet public

## 描述

该POC检测FoxCMS前台存在SSRF漏洞。攻击者可以利用未授权的请求，将请求伪造到内网或任意外部地址，可能导致敏感信息泄露或作为进一步攻击的跳板。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5052474.html
- https://www.gm7.org/archives/46867
- https://stemcellsclinical.com/vulnerability?page=4
