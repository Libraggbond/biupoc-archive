---
title: 大华-智慧园区综合管理平台 updateAccessChannelByVisit SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: ''
published: '2026-08-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BAL9qNNafb8S2VdiKe0cKJbHW6UbmpvgxM_aSY_rFe6FcIRnebP2Vy8puYkq4X4q8aJNU73W3-i22cBTQEpIC3pTMdf6sn5vDCrCBof_CosZzImJCZFqS2h7qwYzDIlO-9e29q80GIbwHl0
references:
- https://www.ddpoc.com/DVB-2026-11697.html
---

# 大华-智慧园区综合管理平台 updateAccessChannelByVisit SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BAL9qNNafb8S2VdiKe0cKJbHW6UbmpvgxM_aSY_rFe6FcIRnebP2Vy8puYkq4X4q8aJNU73W3-i22cBTQEpIC3pTMdf6sn5vDCrCBof_CosZzImJCZFqS2h7qwYzDIlO-9e29q80GIbwHl0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **收录日期**：2026-08-27
- **PoC 状态**：Not yet public

## 描述

CardSolution 的 updateAccessChannelByVisit 接口存在路径穿越漏洞（..;/），且未对 channelCodes参数进行过滤，导致攻击者可以构造恶意 JSON 数据包，触发基于时间的 SQL 盲注（SLEEP(5)），导致数据库响应延迟，造成信息泄露风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11697.html
