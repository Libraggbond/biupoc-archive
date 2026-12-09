---
title: 宏景eHR /templates/attestation/../../jp_contest/personinfo/ShowStuffInfo SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 宏景
product: 宏景eHR
published: '2026-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-ItLaIApvkehOG1B8fn-KOx-ZTQQoqnZGpEgTtvTUYqJhu-_Ks1NFNbTVun-F50RXsx-HqTDir82aVzZqMpLiNS7_4_7AUAwZIAakXDCmIbmVOqS-qpHWQqzXuk_Q6d4ylIdbddg2_iRmsLAQA
references:
- https://ddpoc.com/DVB-2025-10414.html
- https://www.ddpoc.com/DVB-2024-7178.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://bdziyi.com/60737/
- https://www.gm7.org/archives/32778
- https://47.114.112.33/DVB-2024-7395.html
---

# 宏景eHR /templates/attestation/../../jp_contest/personinfo/ShowStuffInfo SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-ItLaIApvkehOG1B8fn-KOx-ZTQQoqnZGpEgTtvTUYqJhu-_Ks1NFNbTVun-F50RXsx-HqTDir82aVzZqMpLiNS7_4_7AUAwZIAakXDCmIbmVOqS-qpHWQqzXuk_Q6d4ylIdbddg2_iRmsLAQA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：宏景eHR
- **收录日期**：2026-01-16
- **PoC 状态**：Not yet public

## 描述

宏景eHR系统的/templates/attestation/../../jp_contest/personinfo/ShowStuffInfo接口存在SQL时间盲注漏洞，攻击者可通过构造恶意id参数注入SQL语句，利用WAITFOR DELAY实现时间延迟，获取数据库敏感信息，进一步可能导致系统被入侵控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-10414.html
- https://www.ddpoc.com/DVB-2024-7178.html
- https://zhuanlan.zhihu.com/p/1990942848875528611
- https://bdziyi.com/60737/
- https://www.gm7.org/archives/32778
- https://47.114.112.33/DVB-2024-7395.html
