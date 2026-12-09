---
title: 仁和兴业（深圳）软件有限公司仁和云ERP userresetPassword.action 存在任意账号密码重置漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: ''
published: '2026-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TChhS9GrjYimNVIyP7MrPdjfTWFjPEeaapfMvO6HIcHYYBAqhzh-Huk5wYBieAREXS4fZLFLhPYPjhdBEepKRHrujRwd2JfvwPRioqs0wctfEWwzeRAciVxzZPNBtlFxyOS80_SEEMws6R35UpI9rlKRs1GGLjfRLs4ZViGD5fNfiX8JrqspzVxwDhdi338
references:
- https://www.ddpoc.com/DVB-2026-11684.html
---

# 仁和兴业（深圳）软件有限公司仁和云ERP userresetPassword.action 存在任意账号密码重置漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TChhS9GrjYimNVIyP7MrPdjfTWFjPEeaapfMvO6HIcHYYBAqhzh-Huk5wYBieAREXS4fZLFLhPYPjhdBEepKRHrujRwd2JfvwPRioqs0wctfEWwzeRAciVxzZPNBtlFxyOS80_SEEMws6R35UpI9rlKRs1GGLjfRLs4ZViGD5fNfiX8JrqspzVxwDhdi338) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **收录日期**：2026-08-26
- **PoC 状态**：Not yet public

## 描述

Renhxy ERP（仁和云ERP）的 userresetPassword.action 接口存在任意账号密码重置漏洞。攻击者可在未授权情况下通过 name参数指定任意账号并将其密码重置为默认值（123456）

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11684.html
