---
title: 东胜物流软件 /PriceCarrier/CrmProxyMailListHtmlGridSource.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iCG8s4d98DFbs2-dLuXzjE1hDDQg4qz0OxETq0cxRGWFAowSkyzZUOxJYr4RYuTGG15KCL7BiaZS5Qqh3lEwCOGH7YNU5pt5afiwVqGdYYQedzCiNRfAG9J579lZWyc-W2ARRaGRDU-KPlQIfISdCg
references:
- https://cn-sec.com/archives/5247582.html
- https://cn-sec.com/archives/5037987.html
- https://zone.ci/secarticles/wx/502827.html
- https://www.gm7.org/archives/45042
- https://zone.ci/secarticles/wx/540923.html
- https://cn-sec.com/archives/5054464.html
---

# 东胜物流软件 /PriceCarrier/CrmProxyMailListHtmlGridSource.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iCG8s4d98DFbs2-dLuXzjE1hDDQg4qz0OxETq0cxRGWFAowSkyzZUOxJYr4RYuTGG15KCL7BiaZS5Qqh3lEwCOGH7YNU5pt5afiwVqGdYYQedzCiNRfAG9J579lZWyc-W2ARRaGRDU-KPlQIfISdCg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

东胜物流软件是一款物流管理软件，其CrmProxyMailListHtmlGridSource.aspx接口的TITLE参数未对用户输入进行充分过滤，导致SQL注入漏洞。攻击者可通过构造恶意请求，利用报错注入获取数据库敏感信息。该漏洞利用难度低，可直接导致敏感数据泄露，建议企业将其列为高优先级，立即进行排查修复。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/5247582.html
- https://cn-sec.com/archives/5037987.html
- https://zone.ci/secarticles/wx/502827.html
- https://www.gm7.org/archives/45042
- https://zone.ci/secarticles/wx/540923.html
- https://cn-sec.com/archives/5054464.html
