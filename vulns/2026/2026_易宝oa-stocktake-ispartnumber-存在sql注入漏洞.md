---
title: 易宝OA-StockTake/IsPartNumber-存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 易宝
product: 易宝OA-StockTake
published: '2026-01-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Gde2_9oHDEYCG1Qmhkjt3ASiJFYB9wbWruI_aLx5WJl68otmu1uQSEzJ8ZBJVGRSsxVgS4wKq5mHp-NzecBR8rAUuMUroEqCvlPB9CiYCTw
references:
- https://zone.ci/vulns/msec/307867.html
- https://www.gm7.org/archives/33400
- https://zone.ci/secarticles/wx/488821.html
- https://www.ddpoc.com/DVB-2026-10600.html
- http://download.csdn.net/blog/column/10118303/134710315
---

# 易宝OA-StockTake/IsPartNumber-存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Gde2_9oHDEYCG1Qmhkjt3ASiJFYB9wbWruI_aLx5WJl68otmu1uQSEzJ8ZBJVGRSsxVgS4wKq5mHp-NzecBR8rAUuMUroEqCvlPB9CiYCTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：易宝OA-StockTake
- **收录日期**：2026-01-06
- **PoC 状态**：Not yet public

## 描述

易宝OA StockTake/IsPartNumber接口处存在SQL注入漏洞，未经身份认证的攻击者可以通过此漏洞获取数据库敏感信息，用户名密码等凭据，进一步利用可获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/vulns/msec/307867.html
- https://www.gm7.org/archives/33400
- https://zone.ci/secarticles/wx/488821.html
- https://www.ddpoc.com/DVB-2026-10600.html
- http://download.csdn.net/blog/column/10118303/134710315
