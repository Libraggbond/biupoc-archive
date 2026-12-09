---
title: SearchBlox 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: searchblox
product: SearchBlox
published: '2015-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zHCbxGiCmhpV8H_D9zqv17rAAWOdOwHXOECZRZywidg82UBbgHrhGQC7lpbVsp7NJ9LkU5-EV362VbVFz_A
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2015-02714
- http://202.112.51.190:8080/vuln/VHN-78914
- https://nvd.nist.gov/vuln/detail/CVE-2013-3590
- https://www.cvedetails.com/cve/CVE-2013-3590/
- https://nvd.nist.gov/vuln/detail/CVE-2015-0968
- https://www.cve.org/CVERecord?id=CVE-2015-0968
- https://blog.qualys.com/vulnerabilities-threat-research/2015/04/16/security-issues-discovered-and-fixed-in-searchblox
- https://www.kb.cert.org/vuls/id/697316
- https://cve.akaoma.com/vendor/searchblox
- https://www.acunetix.com/vulnerabilities/web/searchblox-local-file-inclusion-cve-2020-35580/
---

# SearchBlox 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zHCbxGiCmhpV8H_D9zqv17rAAWOdOwHXOECZRZywidg82UBbgHrhGQC7lpbVsp7NJ9LkU5-EV362VbVFz_A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：SearchBlox
- **收录日期**：2015-04-18
- **PoC 状态**：Not yet public

## 描述

SearchBlox是美国SearchBlox公司的一套开源免费的基于Lucene（全文检索引擎工具包）构建的企业搜索和分析解决方案。该方案提供一个基于Web的管理界面，可以管理整个搜索系统。 SearchBlox 8.2之前版本的admin/uploadImage.html页面中存在任意文件上传漏洞。远程攻击者可通过上传特制的可执行文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2015-02714
- http://202.112.51.190:8080/vuln/VHN-78914
- https://nvd.nist.gov/vuln/detail/CVE-2013-3590
- https://www.cvedetails.com/cve/CVE-2013-3590/
- https://nvd.nist.gov/vuln/detail/CVE-2015-0968
- https://www.cve.org/CVERecord?id=CVE-2015-0968
- https://blog.qualys.com/vulnerabilities-threat-research/2015/04/16/security-issues-discovered-and-fixed-in-searchblox
- https://www.kb.cert.org/vuls/id/697316
- https://cve.akaoma.com/vendor/searchblox
- https://www.acunetix.com/vulnerabilities/web/searchblox-local-file-inclusion-cve-2020-35580/
