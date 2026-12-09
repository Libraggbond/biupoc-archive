---
title: Horde‘_formvars’表单远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: debian
product: Horde
published: '2014-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Lf7wbo09O7NYvtOgDE985A76aokIKQdpoMlEWA8kHUbFmSmNTKMgHH64M_crQVWBN4wF6K8KgfNcW09oteAxHodnl4tVv7sOIhMu3UI
references:
- https://www.nsfocus.net/vulndb/28573
- https://www.netentsec.com/service/show-153-684.html
- https://www.exploit-db.com/exploits/32439
- https://www.invicti.com/web-application-vulnerabilities/horde-remote-code-execution
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2014-1691
- https://cardaci.xyz/advisories/2020/03/10/horde-groupware-webmail-edition-5.2.22-rce-in-csv-data-import/
---

# Horde‘_formvars’表单远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lf7wbo09O7NYvtOgDE985A76aokIKQdpoMlEWA8kHUbFmSmNTKMgHH64M_crQVWBN4wF6K8KgfNcW09oteAxHodnl4tVv7sOIhMu3UI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Horde
- **收录日期**：2014-04-01
- **PoC 状态**：Not yet public

## 描述

Horde是美国Horde公司的一套基于PHP的Web应用框架，它主要用于创建网络应用程序，并支持用户偏好设计、浏览器类型检测和连接跟踪等。 Horde 5.1.0及之前版本的Util库中的framework/Util/lib/Horde/Variables.php脚本存在安全漏洞。远程攻击者可借助_formvars表单中特制的序列化的对象利用该漏洞实施对象注入攻击，并执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/28573
- https://www.netentsec.com/service/show-153-684.html
- https://www.exploit-db.com/exploits/32439
- https://www.invicti.com/web-application-vulnerabilities/horde-remote-code-execution
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2014-1691
- https://cardaci.xyz/advisories/2020/03/10/horde-groupware-webmail-edition-5.2.22-rce-in-csv-data-import/
