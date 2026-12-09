---
title: GLPI 未授权SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: glpi-project
product: GLPI
published: '2025-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xneH9AOpfhdy_Lb69Uq5xrDUgZrY3ceKdNuCdgJS0E07QNGuU2Y-IIiFaKhyIbyL6E7YEvsKp28
references:
- https://www.secevery.com/toBugInfo?id=1909184249485639681
- https://stack.chaitin.com/vuldb/detail/9c9d67d1-a483-4c2f-bbaa-75b57c07ea33
- https://cve.imfht.com/poc_detail/dfc3a11d88209edc2b59085a01f2baafa18887a0?lang=en
- https://www.anquanke.com/post/id/305986
- https://cn-sec.com/archives/3930830.html
- https://cve.imfht.com/detail/CVE-2025-24799
- https://github.com/glpi-project/glpi/security/advisories/GHSA-p467-682w-9cc9
- https://nvd.nist.gov/vuln/detail/CVE-2025-24799
- https://blog.lexfo.fr/glpi-sql-to-rce.html
- https://pentest-tools.com/vulnerabilities-exploits/glpi-10017-pre-auth-sql-injection_26946
---

# GLPI 未授权SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xneH9AOpfhdy_Lb69Uq5xrDUgZrY3ceKdNuCdgJS0E07QNGuU2Y-IIiFaKhyIbyL6E7YEvsKp28) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：GLPI
- **收录日期**：2025-04-07
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1909184249485639681
- https://stack.chaitin.com/vuldb/detail/9c9d67d1-a483-4c2f-bbaa-75b57c07ea33
- https://cve.imfht.com/poc_detail/dfc3a11d88209edc2b59085a01f2baafa18887a0?lang=en
- https://www.anquanke.com/post/id/305986
- https://cn-sec.com/archives/3930830.html
- https://cve.imfht.com/detail/CVE-2025-24799
- https://github.com/glpi-project/glpi/security/advisories/GHSA-p467-682w-9cc9
- https://nvd.nist.gov/vuln/detail/CVE-2025-24799
- https://blog.lexfo.fr/glpi-sql-to-rce.html
- https://pentest-tools.com/vulnerabilities-exploits/glpi-10017-pre-auth-sql-injection_26946
