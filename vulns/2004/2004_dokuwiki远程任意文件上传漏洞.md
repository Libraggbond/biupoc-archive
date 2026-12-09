---
title: DokuWiki远程任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: dokuwiki
product: DokuWiki
published: '2004-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5c-K44XeUabkjnyhM4JqIaCH0-apLe6MpR-3vSHLTYAOQVy2-gDSJVyd3LxsBMhesLib7JmaKPr9L497l8fztaM
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-33103
- https://github.com/advisories/GHSA-57hj-hrjv-grpg
- https://github.com/dokuwiki/dokuwiki/issues/4267
- https://avd.aliyun.com/detail?id=AVD-2018-15474
- https://zone.ci/aliyun/ali_nonvd/296911.html
- https://www.tenablecloud.cn/plugins/nessus/82485
- https://nvd.nist.gov/vuln/detail/CVE-2014-9253
- https://www.dokuwiki.org/security
- https://qkl.seebug.org/vuldb/ssvid-89112
---

# DokuWiki远程任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5c-K44XeUabkjnyhM4JqIaCH0-apLe6MpR-3vSHLTYAOQVy2-gDSJVyd3LxsBMhesLib7JmaKPr9L497l8fztaM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：DokuWiki
- **收录日期**：2004-12-31
- **PoC 状态**：Not yet public

## 描述

DokuWiki 2004-10-19之前的版本在用于允许基于文件拓展名的执行的web服务器时存在漏洞。远程攻击者可以通过上传带有适当拓展名（如：".php"或".cgi"）的文件来执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-33103
- https://github.com/advisories/GHSA-57hj-hrjv-grpg
- https://github.com/dokuwiki/dokuwiki/issues/4267
- https://avd.aliyun.com/detail?id=AVD-2018-15474
- https://zone.ci/aliyun/ali_nonvd/296911.html
- https://www.tenablecloud.cn/plugins/nessus/82485
- https://nvd.nist.gov/vuln/detail/CVE-2014-9253
- https://www.dokuwiki.org/security
- https://qkl.seebug.org/vuldb/ssvid-89112
