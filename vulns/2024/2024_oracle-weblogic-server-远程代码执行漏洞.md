---
title: Oracle WebLogic Server 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: oracle
product: Oracle
published: '2024-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XK_hrDzFSbM27783DdrAxTR7Bj3HAiQ8VCSt0449fJikLxzkCRoeBIkg7_lGUPuPfHrvOskeke0qbVUL0HOYjX_vccAt_7jkNxU
references:
- https://www.oracle.com/security-alerts/alert-cve-2020-14750.html
- https://nsfocusglobal.com/oracle-weblogic-server-remote-code-execution-and-denial-of-service-vulnerability-cve-2025-21535-cve-2025-21549/
- https://nvd.nist.gov/vuln/detail/cve-2020-14882
- https://www.sentinelone.com/vulnerability-database/cve-2020-2883/
- https://www.oracle.com/security-alerts/alert-cve-2019-2725.html
- https://www.oracle.com/security-alerts/alert-cve-2019-2729.html
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2024-20931-oracle-weblogic-server-rce-vulnerability
- https://github.com/LucasPDiniz/CVE-2020-14882
- https://www.rapid7.com/blog/post/2020/10/29/oracle-weblogic-unauthenticated-complete-takeover-cve-2020-14882-what-you-need-to-know/
---

# Oracle WebLogic Server 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XK_hrDzFSbM27783DdrAxTR7Bj3HAiQ8VCSt0449fJikLxzkCRoeBIkg7_lGUPuPfHrvOskeke0qbVUL0HOYjX_vccAt_7jkNxU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Oracle
- **收录日期**：2024-04-18
- **PoC 状态**：Not yet public

## 描述

Oracle Fusion Middleware（Oracle融合中间件）和Oracle WebLogic Server都是美国甲骨文（Oracle）公司的产品。Oracle Fusion Middleware是一套面向企业和云环境的业务创新平台。该平台提供了中间件、软件集合等功能。Oracle WebLogic Server是一款适用于云环境和传统环境的应用服务中间件，它提供了一个现代轻型开发平台，支持应用从开发到生产的整个生命周期管理，并简化了应用的部署和管理。 Oracle Fusion Middleware 的 Oracle WebLogic Server 存在安全漏洞。攻击者利用该漏洞可以获取对数据的访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.oracle.com/security-alerts/alert-cve-2020-14750.html
- https://nsfocusglobal.com/oracle-weblogic-server-remote-code-execution-and-denial-of-service-vulnerability-cve-2025-21535-cve-2025-21549/
- https://nvd.nist.gov/vuln/detail/cve-2020-14882
- https://www.sentinelone.com/vulnerability-database/cve-2020-2883/
- https://www.oracle.com/security-alerts/alert-cve-2019-2725.html
- https://www.oracle.com/security-alerts/alert-cve-2019-2729.html
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2024-20931-oracle-weblogic-server-rce-vulnerability
- https://github.com/LucasPDiniz/CVE-2020-14882
- https://www.rapid7.com/blog/post/2020/10/29/oracle-weblogic-unauthenticated-complete-takeover-cve-2020-14882-what-you-need-to-know/
