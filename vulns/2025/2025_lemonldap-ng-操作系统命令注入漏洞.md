---
title: LemonLDAP::NG 操作系统命令注入漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: LemonLDAP::NG
published: '2025-09-20 00:03:21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0hfhrSCASbf1LHbjoKRHTLb5TZZhmmGmfBeWk62YIzEaVw7ttCM027tWN3yfwLh14jYk4pA9D89ljFMtbhO2BWTGDSuAGkc
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-59518
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2025-59518
- https://www.nsfocus.net/vulndb/129452
- https://security.snyk.io/vuln/SNYK-DEBIAN11-LEMONLDAPNG-12869223
- https://access.redhat.com/security/cve/cve-2025-59518
- https://app.opencve.io/cve/CVE-2025-59518
- https://www.ameeba.com/blog/cve-2025-59518-os-command-injection-vulnerability-in-lemonldap-ng/
- https://cve.imfht.com/detail/CVE-2025-59518
- https://www.xtcaq.com/nd.jsp?id=9839
- https://osv.dev/vulnerability/UBUNTU-CVE-2025-59518
---

# LemonLDAP::NG 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0hfhrSCASbf1LHbjoKRHTLb5TZZhmmGmfBeWk62YIzEaVw7ttCM027tWN3yfwLh14jYk4pA9D89ljFMtbhO2BWTGDSuAGkc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：LemonLDAP::NG
- **收录日期**：2025-09-20 00:03:21
- **PoC 状态**：Not yet public

## 描述

LemonLDAP::NG是LemonLDAP::NG开源的一套Web单点登录和访问管理软件。 LemonLDAP::NG 2.16.7之前版本和2.17版本至2.21.3之前版本存在操作系统命令注入漏洞，该漏洞源于Safe jail未在规则评估期间本地化，可能导致OS命令注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-59518
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2025-59518
- https://www.nsfocus.net/vulndb/129452
- https://security.snyk.io/vuln/SNYK-DEBIAN11-LEMONLDAPNG-12869223
- https://access.redhat.com/security/cve/cve-2025-59518
- https://app.opencve.io/cve/CVE-2025-59518
- https://www.ameeba.com/blog/cve-2025-59518-os-command-injection-vulnerability-in-lemonldap-ng/
- https://cve.imfht.com/detail/CVE-2025-59518
- https://www.xtcaq.com/nd.jsp?id=9839
- https://osv.dev/vulnerability/UBUNTU-CVE-2025-59518
