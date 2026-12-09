---
title: GetSimple CMS 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: get-simple.
product: GetSimple CMS
published: '2022-10-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lNlP1nHVzrR1yOs7KNeq4joWvb51fbvXAufgLUkID4XBnhtEB_2rYwkYrR8GjnL2ud_tWJ7Y8CRw8-QLIiaW6Lk
references:
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/GetSimple%20CMS/%EF%BC%88CVE-2019-11231%EF%BC%89GetSimple%20CMS%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C/
- https://github.com/boku7/CVE-2020-23839
- https://www.exploit-db.com/exploits/52168
- https://www.rapid7.com/db/modules/exploit/multi/http/getsimplecms_unauth_code_exec/
- https://nvd.nist.gov/vuln/detail/CVE-2022-41544
- https://www.vicarius.io/vsociety/posts/cve-2022-41544-unauthenticated-rce-in-get-simple
- https://ssd-disclosure.com/ssd-advisory-getcms-unauthenticated-remote-code-execution/
- https://github.com/cybersecaware/GetSimpleCMS-RCE
- https://www.exploit-db.com/exploits/51475
- https://nvd.nist.gov/vuln/detail/CVE-2019-11231
---

# GetSimple CMS 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lNlP1nHVzrR1yOs7KNeq4joWvb51fbvXAufgLUkID4XBnhtEB_2rYwkYrR8GjnL2ud_tWJ7Y8CRw8-QLIiaW6Lk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：GetSimple CMS
- **收录日期**：2022-10-19
- **PoC 状态**：Not yet public

## 描述

GetSimple CMS是一套使用PHP语言编写的内容管理系统（CMS）。 GetSimple CMS v3.3.16版本存在安全漏洞，该漏洞源于通过admin/theme-edit.php中的edited_file参数发现包含远程代码执行（RCE）漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/GetSimple%20CMS/%EF%BC%88CVE-2019-11231%EF%BC%89GetSimple%20CMS%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C/
- https://github.com/boku7/CVE-2020-23839
- https://www.exploit-db.com/exploits/52168
- https://www.rapid7.com/db/modules/exploit/multi/http/getsimplecms_unauth_code_exec/
- https://nvd.nist.gov/vuln/detail/CVE-2022-41544
- https://www.vicarius.io/vsociety/posts/cve-2022-41544-unauthenticated-rce-in-get-simple
- https://ssd-disclosure.com/ssd-advisory-getcms-unauthenticated-remote-code-execution/
- https://github.com/cybersecaware/GetSimpleCMS-RCE
- https://www.exploit-db.com/exploits/51475
- https://nvd.nist.gov/vuln/detail/CVE-2019-11231
