---
title: Layton HelpBox 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Layton HelpBox
published: '2008-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/20xPQHowoJQwHzvaZHkqenRCVjxWlPqUUnunlC0VXAZeUtYs6SDiUiQgq6QMWdbXQ5Z0U3Ocswo6dqy_sD8wqXm6
references:
- https://zone.ci/aliyun/ali_nvd/221824.html
- https://cxsecurity.com/cveshow/CVE-2007-5401/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/39536
- https://cve.komodosec.com/cve-list.php?search=&year=&has_exploit=&results_per_page=15&sort=cve_id&order=ascending&page_number=1882
---

# Layton HelpBox 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/20xPQHowoJQwHzvaZHkqenRCVjxWlPqUUnunlC0VXAZeUtYs6SDiUiQgq6QMWdbXQ5Z0U3Ocswo6dqy_sD8wqXm6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Layton HelpBox
- **收录日期**：2008-01-10
- **PoC 状态**：Not yet public

## 描述

Layton Helpbox是一套基于Web的桌面帮助系统。 Layton HelpBox 3.7.1版本的uploadrequest.asp文件中存在任意文件上传漏洞，该漏洞源于程序没有正确验证文件扩展名。远程攻击者可利用该漏洞上传并执行任意ASP文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/221824.html
- https://cxsecurity.com/cveshow/CVE-2007-5401/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/39536
- https://cve.komodosec.com/cve-list.php?search=&year=&has_exploit=&results_per_page=15&sort=cve_id&order=ascending&page_number=1882
