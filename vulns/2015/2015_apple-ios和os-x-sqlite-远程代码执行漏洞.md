---
title: Apple iOS和OS X SQLite 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apple
product: Apple iOSOSXSQLite
published: '2015-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/b6V4VxLWuiyw-VuxKww70S9P0Vp4vEb4Cpd_CA6ivItn9QR7qa1SgXHRjOhRb-wL2HDx2SDYvzYWSkNGX2ZswvRJ6uDVWoHx1c9w
references:
- https://nvd.nist.gov/vuln/detail/CVE-2015-7036
- https://www.zerodayinitiative.com/advisories/ZDI-15-570/
- https://research.checkpoint.com/2019/select-code_execution-from-using-sqlite/
- https://cve.imfht.com/detail/CVE-2017-7000
- https://appleinsider.com/articles/19/08/10/apples-ios-contacts-app-claimed-to-be-vulnerable-to-sqlite-hack
- https://support.apple.com/zh-cn/102846
- https://www.cvedetails.com/cve/CVE-2015-3717/
- https://zone.ci/aliyun/ali_nvd/141135.html
- https://www.securityweek.com/sqlite-vulnerabilities-demoed-hacking-iphone-malware-cc/
- https://threatpost.com/sqlite-exploits-iphone-hack/147203/
---

# Apple iOS和OS X SQLite 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b6V4VxLWuiyw-VuxKww70S9P0Vp4vEb4Cpd_CA6ivItn9QR7qa1SgXHRjOhRb-wL2HDx2SDYvzYWSkNGX2ZswvRJ6uDVWoHx1c9w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Apple iOSOSXSQLite
- **收录日期**：2015-11-22
- **PoC 状态**：Not yet public

## 描述

Apple iOS和OS X都是美国苹果（Apple）公司的操作系统。Apple iOS是为移动设备所开发；OS X是为Mac计算机所开发。SQLite是美国软件开发者D.Richard Hipp所研发的一套基于C语言的开源嵌入式关系数据库管理系统。 Apple iOS 8.4之前版本和OS X 10.10.4之前版本中使用的SQLite中的‘fts3_tokenizer’函数存在安全漏洞。远程攻击者可借助触发特制API调用（第二个参数中包含特制的指针值）的SQL命令利用该漏洞执行任意代码，或造成拒绝服务（应用程序崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2015-7036
- https://www.zerodayinitiative.com/advisories/ZDI-15-570/
- https://research.checkpoint.com/2019/select-code_execution-from-using-sqlite/
- https://cve.imfht.com/detail/CVE-2017-7000
- https://appleinsider.com/articles/19/08/10/apples-ios-contacts-app-claimed-to-be-vulnerable-to-sqlite-hack
- https://support.apple.com/zh-cn/102846
- https://www.cvedetails.com/cve/CVE-2015-3717/
- https://zone.ci/aliyun/ali_nvd/141135.html
- https://www.securityweek.com/sqlite-vulnerabilities-demoed-hacking-iphone-malware-cc/
- https://threatpost.com/sqlite-exploits-iphone-hack/147203/
