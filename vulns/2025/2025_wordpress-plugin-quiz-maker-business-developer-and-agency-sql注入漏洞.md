---
title: WordPress plugin Quiz Maker Business, Developer, and Agency SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: wordpress
product: Quiz Maker Business
published: '2025-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AVhDKtHsFZqZ58tN6-9hP3V0oKyDsjxgcHOHhDnkr7Rp50Ckak6IMq2hctJ2oFG_UKoDeupPONRRipUXpoO4aEtpTkjSMo9jVf0VDHvLfge58MgL6J0iaaCUarAb4MLNTLo1
references:
- https://www.wordfence.com/threat-intel/vulnerabilities/detail/quiz-maker-business-developer-and-agency-multiple-versions-unauthenticated-sql-injection-via-id
- https://nvd.nist.gov/vuln/detail/CVE-2024-10628
- https://abrahack.com/posts/quiz-maker-sqli/
- https://www.knowsafe.com/ti/info/0/993180
- https://www.nsfocus.net/vulndb/114788
- https://cve.imfht.com/detail/CVE-2025-30774
- https://www.exploit-db.com/exploits/52465
- https://wpscan.com/vulnerability/c2bb9320-c12b-48db-88ec-c8d799fbad12/
- https://patchstack.com/database/wordpress/plugin/quiz-maker/vulnerability/wordpress-quiz-maker-plugin-6-6-8-7-sql-injection-vulnerability
- https://ays-pro.com/changelog-for-quiz-maker-pro
---

# WordPress plugin Quiz Maker Business, Developer, and Agency SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AVhDKtHsFZqZ58tN6-9hP3V0oKyDsjxgcHOHhDnkr7Rp50Ckak6IMq2hctJ2oFG_UKoDeupPONRRipUXpoO4aEtpTkjSMo9jVf0VDHvLfge58MgL6J0iaaCUarAb4MLNTLo1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Quiz Maker Business
- **收录日期**：2025-01-28
- **PoC 状态**：Not yet public

## 描述

WordPress和WordPress plugin都是WordPress基金会的产品。WordPress是一套使用PHP语言开发的博客平台。该平台支持在PHP和MySQL的服务器上架设个人博客网站。WordPress plugin是一个应用插件。 WordPress plugin Quiz Maker Business, Developer, and Agency存在SQL注入漏洞，该漏洞源于用户提供的参数转义不足，使得攻击者可以将额外的SQL查询附加到现有查询中。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wordfence.com/threat-intel/vulnerabilities/detail/quiz-maker-business-developer-and-agency-multiple-versions-unauthenticated-sql-injection-via-id
- https://nvd.nist.gov/vuln/detail/CVE-2024-10628
- https://abrahack.com/posts/quiz-maker-sqli/
- https://www.knowsafe.com/ti/info/0/993180
- https://www.nsfocus.net/vulndb/114788
- https://cve.imfht.com/detail/CVE-2025-30774
- https://www.exploit-db.com/exploits/52465
- https://wpscan.com/vulnerability/c2bb9320-c12b-48db-88ec-c8d799fbad12/
- https://patchstack.com/database/wordpress/plugin/quiz-maker/vulnerability/wordpress-quiz-maker-plugin-6-6-8-7-sql-injection-vulnerability
- https://ays-pro.com/changelog-for-quiz-maker-pro
