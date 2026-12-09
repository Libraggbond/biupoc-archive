---
title: lsfusion /login_check 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令,AI
vendor: ''
product: lsfusion
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K4ul_BXz8MtPCpEPNy-KpC2Tg0L41WCAm5MKTPhhRrrVXKqrWLsTe19r5lqpFqreVTYJV1XSpvcvTPTUGlxWqzO4KQ
references:
- https://github.com/lsfusion/platform/issues/1543
- https://lsfusion.github.io/Execution_manual/
- https://lsfusion-solutions.github.io/administration/installation/
- https://github.com/lsfusion/platform/blob/master/server/src/main/lsfusion/system/Authentication.lsf
- https://lsfusion.github.io/Access_from_an_external_system/
- https://github.com/ffffffff0x/1earn/blob/master/1earn/Security/RedTeam/Web%E5%AE%89%E5%85%A8/BS-Exploits.md
---

# lsfusion /login_check 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K4ul_BXz8MtPCpEPNy-KpC2Tg0L41WCAm5MKTPhhRrrVXKqrWLsTe19r5lqpFqreVTYJV1XSpvcvTPTUGlxWqzO4KQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令,AI
- **影响产品**：lsfusion
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

lsfusion 是一种企业管理系统开发平台。该漏洞存在于 /login_check 接口中，攻击者可以通过使用默认的用户名和密码（guest:guest）登录系统，获取未授权访问权限，可能导致敏感信息泄露或系统被滥用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/lsfusion/platform/issues/1543
- https://lsfusion.github.io/Execution_manual/
- https://lsfusion-solutions.github.io/administration/installation/
- https://github.com/lsfusion/platform/blob/master/server/src/main/lsfusion/system/Authentication.lsf
- https://lsfusion.github.io/Access_from_an_external_system/
- https://github.com/ffffffff0x/1earn/blob/master/1earn/Security/RedTeam/Web%E5%AE%89%E5%85%A8/BS-Exploits.md
