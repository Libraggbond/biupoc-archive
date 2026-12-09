---
title: 用友时空-KSOA /worksheet/agent_worksdel.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友时空
published: '2026-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s-4ioZ7G2zcEUdj0zCUR0miTsjRYmAeIi-TeO1t1FmpHQEJibGguYTyfTcWONjiZ11d-diFjyDwZgGm8JWzcv4sTCYCfiWnj9bBTac-fNEfP_60R0-AY
references:
- https://github.com/master-abc/cve/blob/main/Yonyou%20Space-Time%20Enterprise%20Information%20Integration%20KSOA%20Platformworksheetagent_worksdel.jsp%20SQL%20injection.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-15424
- https://www.sentinelone.com/vulnerability-database/cve-2025-15424/
- https://www.cvedetails.com/cve/CVE-2025-15424/
- https://cve.imfht.com/detail/CVE-2025-15424?lang=en
- https://access.redhat.com/security/cve/cve-2025-15424
- https://security-tracker.debian.org/tracker/CVE-2025-15424
- https://app.opencve.io/cve/?vendor=yonyou
- https://www.redpacketsecurity.com/cve-alert-cve-2025-15424-yonyou-ksoa/
- https://strobes.co/vi/cve/CVE-2025-15424
---

# 用友时空-KSOA /worksheet/agent_worksdel.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s-4ioZ7G2zcEUdj0zCUR0miTsjRYmAeIi-TeO1t1FmpHQEJibGguYTyfTcWONjiZ11d-diFjyDwZgGm8JWzcv4sTCYCfiWnj9bBTac-fNEfP_60R0-AY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友时空
- **收录日期**：2026-01-16
- **PoC 状态**：Not yet public

## 描述

用友时空-KSOA系统是一款企业信息管理系统，提供多种业务管理功能。其 /worksheet/agent_worksdel.jsp 接口存在SQL时间盲注漏洞，攻击者可通过构造含WAITFOR DELAY的恶意id参数，利用响应时间差执行时间盲注，可能导致敏感数据泄露或服务器被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/master-abc/cve/blob/main/Yonyou%20Space-Time%20Enterprise%20Information%20Integration%20KSOA%20Platformworksheetagent_worksdel.jsp%20SQL%20injection.md
- https://nvd.nist.gov/vuln/detail/CVE-2025-15424
- https://www.sentinelone.com/vulnerability-database/cve-2025-15424/
- https://www.cvedetails.com/cve/CVE-2025-15424/
- https://cve.imfht.com/detail/CVE-2025-15424?lang=en
- https://access.redhat.com/security/cve/cve-2025-15424
- https://security-tracker.debian.org/tracker/CVE-2025-15424
- https://app.opencve.io/cve/?vendor=yonyou
- https://www.redpacketsecurity.com/cve-alert-cve-2025-15424-yonyou-ksoa/
- https://strobes.co/vi/cve/CVE-2025-15424
