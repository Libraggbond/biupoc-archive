---
title: ScriptsFeed Realtor Classifieds System 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: ScriptsFeed Realtor Classifieds System
published: '2009-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Lm8l5a7PvDG30dTbvtxQtbmeIZaF_v_u7BmYPytRt9lxS0VYJvkg3eHeYzXi1bQnlN2hyWd_4ogCEqYel3Wg-0JTe7NUdFAUrGV70OL6c5UUzh3h2sahgC_y
references:
- https://cve.imfht.com/detail/CVE-2008-6942
- https://cxsecurity.com/cvepokaz/CVE-2008-6942
- https://www.threatquarters.com/cves/CVE-2008-6942
- https://www.exploit-db.com/exploits/7111
- https://www.securitylab.ru/vulnerability/363175.php
- https://cve.komodosec.com/cve-list?cvss_score_range=&search=quest&page_number=1945&sort_by=cwe_id&order=ascending&sort=cvss_score2
---

# ScriptsFeed Realtor Classifieds System 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lm8l5a7PvDG30dTbvtxQtbmeIZaF_v_u7BmYPytRt9lxS0VYJvkg3eHeYzXi1bQnlN2hyWd_4ogCEqYel3Wg-0JTe7NUdFAUrGV70OL6c5UUzh3h2sahgC_y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：ScriptsFeed Realtor Classifieds System
- **收录日期**：2009-08-12
- **PoC 状态**：Not yet public

## 描述

ScriptsFeed Realtor Classifieds System (又称作 Real Estate Classifieds)的任意文件上传漏洞。远程认证用户通过会上传一个具有例如logo那样的可执行扩展名的一个文件并向classifieds1/yellow_images/的文件提交一个直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2008-6942
- https://cxsecurity.com/cvepokaz/CVE-2008-6942
- https://www.threatquarters.com/cves/CVE-2008-6942
- https://www.exploit-db.com/exploits/7111
- https://www.securitylab.ru/vulnerability/363175.php
- https://cve.komodosec.com/cve-list?cvss_score_range=&search=quest&page_number=1945&sort_by=cwe_id&order=ascending&sort=cvss_score2
