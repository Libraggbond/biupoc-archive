---
title: Lucee Admin 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Lucee
published: '2021-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ISzfPFNlTYzQTXxXHTDYytmD9yhXRHgTRWrC0BmEB_sInt-JyXK7VIMyhMNZXDFj7oiy9Rtra_AS6Jk4BRsG
references:
- https://avd.aliyun.com/detail?id=AVD-2021-21307
- https://www.sentinelone.com/vulnerability-database/cve-2021-21307/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-21307.yaml
- https://ine.com/blog/cve-2021-21307-lucee-server-arbitrary-file-write
- https://dev.lucee.org/t/lucee-vulnerability-alert-november-2020-cve-2021-21307/7643
- https://www.rapid7.com/db/vulnerabilities/http-lucee-admin-cve-2021-21307/
- https://nvd.nist.gov/vuln/detail/CVE-2021-21307
- https://github.com/lucee/Lucee/security/advisories/GHSA-2xvv-723c-8p7r
- https://github.com/httpvoid/writeups/blob/main/Apple-RCE.md
- https://zone.ci/aliyun/ali_highrisk/11639.html
---

# Lucee Admin 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ISzfPFNlTYzQTXxXHTDYytmD9yhXRHgTRWrC0BmEB_sInt-JyXK7VIMyhMNZXDFj7oiy9Rtra_AS6Jk4BRsG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Lucee
- **收录日期**：2021-02-12
- **PoC 状态**：Not yet public

## 描述

lucee服务器（简称lucee）是一种动态的、基于java的标记和脚本语言，用于快速的web应用程序开发。其旧版本某些文件存在未授权访问，攻击者可构造恶意请求造成远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2021-21307
- https://www.sentinelone.com/vulnerability-database/cve-2021-21307/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-21307.yaml
- https://ine.com/blog/cve-2021-21307-lucee-server-arbitrary-file-write
- https://dev.lucee.org/t/lucee-vulnerability-alert-november-2020-cve-2021-21307/7643
- https://www.rapid7.com/db/vulnerabilities/http-lucee-admin-cve-2021-21307/
- https://nvd.nist.gov/vuln/detail/CVE-2021-21307
- https://github.com/lucee/Lucee/security/advisories/GHSA-2xvv-723c-8p7r
- https://github.com/httpvoid/writeups/blob/main/Apple-RCE.md
- https://zone.ci/aliyun/ali_highrisk/11639.html
