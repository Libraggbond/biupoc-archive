---
title: 四川掌上时代科技有限公司多客圈子论坛系统games_list存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 多客圈子论坛系统
published: '2026-03-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5SClspYAqE_NnMfygfk8HEzh6gIs9rGH6CoYTh1Lqm9-qpTzwEsGF4M79kWsVgUgpeXhMGQJXbaSym_ZAbDMg6WDreh3WCASm5ii6pxGRAdGvEhlWx2WwXZD58ZdqjFMQG0bLb5zils_TLRD_YzPGjGBGbUe5g
references:
- https://ddpoc.com/DVB-2026-10961.html
---

# 四川掌上时代科技有限公司多客圈子论坛系统games_list存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5SClspYAqE_NnMfygfk8HEzh6gIs9rGH6CoYTh1Lqm9-qpTzwEsGF4M79kWsVgUgpeXhMGQJXbaSym_ZAbDMg6WDreh3WCASm5ii6pxGRAdGvEhlWx2WwXZD58ZdqjFMQG0bLb5zils_TLRD_YzPGjGBGbUe5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：多客圈子论坛系统
- **收录日期**：2026-03-18
- **PoC 状态**：Not yet public

## 描述

该系统存在SQL布尔注入漏洞，攻击者可通过构造特定布尔条件的Payload，利用页面响应差异（如内容存在/不存在、真/假状态）逐字符推断数据库结构及敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10961.html
