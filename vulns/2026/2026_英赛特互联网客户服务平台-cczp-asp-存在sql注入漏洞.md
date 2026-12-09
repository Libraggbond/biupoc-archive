---
title: 英赛特互联网客户服务平台 cczp.asp 存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: 英赛特互联网客户服务平台
published: '2026-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Q0UL673RTGXLrybEr0ODySw5eYWTA4iSjpgg-CB_SUWIUC6jtnci91dmBRQKRI-LhdW2evneb_l1Fis67iEYTX8FFe99qaoyylF68ocX1WEO2F9OBMVSvNH9XaHdPA
references:
- https://www.ddpoc.com/DVB-2026-10683.html
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0101771
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0129392
- https://www.gm7.org/archives/39770
- https://www.gm7.org/archives/34916
---

# 英赛特互联网客户服务平台 cczp.asp 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q0UL673RTGXLrybEr0ODySw5eYWTA4iSjpgg-CB_SUWIUC6jtnci91dmBRQKRI-LhdW2evneb_l1Fis67iEYTX8FFe99qaoyylF68ocX1WEO2F9OBMVSvNH9XaHdPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：英赛特互联网客户服务平台
- **收录日期**：2026-01-19
- **PoC 状态**：Not yet public

## 描述

英赛特互联网客户服务平台 cczp.asp接口未对用户传入的参数进行合理的校验和过滤，导致传入的参数直接携带到数据库执行，导致SQL注入漏洞，未经身份验证的攻击者可通过此漏洞获取数据库权限，深入利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10683.html
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0101771
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0129392
- https://www.gm7.org/archives/39770
- https://www.gm7.org/archives/34916
