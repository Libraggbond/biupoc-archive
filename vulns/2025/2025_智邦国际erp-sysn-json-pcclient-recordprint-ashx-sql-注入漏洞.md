---
title: 智邦国际ERP /SYSN/json/pcclient/RecordPrint.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 智邦国际ERP
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vIafnYw3fZtgBLeFEHUjzY3GWwasnejF-Wm5A_4f1Wbbq85EoG22E9fCipoy5eizI3JDSZXvYdgjLjIZpw75jOB4gr8ropNoTvlCckyWRtLPFxm0DJymWZo_IyEm6S_R
references:
- https://www.ddpoc.com/DVB-2025-9252.html
- https://cn-sec.com/archives/4450988.html
- https://cn-sec.com/archives/tag/recordprint
- https://www.ddpoc.com/DVB-2021-2941.html
- https://www.ddpoc.com/DVB-2021-2919.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
---

# 智邦国际ERP /SYSN/json/pcclient/RecordPrint.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vIafnYw3fZtgBLeFEHUjzY3GWwasnejF-Wm5A_4f1Wbbq85EoG22E9fCipoy5eizI3JDSZXvYdgjLjIZpw75jOB4gr8ropNoTvlCckyWRtLPFxm0DJymWZo_IyEm6S_R) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：智邦国际ERP
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

智邦国际ERP RecordPrint.ashx 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9252.html
- https://cn-sec.com/archives/4450988.html
- https://cn-sec.com/archives/tag/recordprint
- https://www.ddpoc.com/DVB-2021-2941.html
- https://www.ddpoc.com/DVB-2021-2919.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
