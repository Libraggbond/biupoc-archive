---
title: OIC Exponent CMS 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: OIC Exponent CMS
published: '2017-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1Lma7iJw-YENC9LnUE-3MWuRPSE8ZNQ0s1eb3WPJ0wnR1RDV4LLPnVopHCBqtKecpk39wiSqJIMN9evrN4dg2JTxz3o
references:
- https://zone.ci/aliyun/ali_nvd/158092.html
- https://cve.imfht.com/product/Exponent%20CMS
- https://nvd.nist.gov/vuln/detail/CVE-2016-7790
- https://nvd.nist.gov/vuln/detail/CVE-2016-7791
- https://github.com/advisories/GHSA-33hm-x4hv-3825
- https://fluidattacks.com/advisories/dylan
- https://www.immuniweb.com/advisory/HTB23290
- https://github.com/exponentcms/exponent-cms/blob/master/CHANGELOG.md
- https://cve.imfht.com/detail/CVE-2022-23048
- https://www.openwall.com/lists/oss-security/2016/09/22/6
---

# OIC Exponent CMS 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1Lma7iJw-YENC9LnUE-3MWuRPSE8ZNQ0s1eb3WPJ0wnR1RDV4LLPnVopHCBqtKecpk39wiSqJIMN9evrN4dg2JTxz3o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：OIC Exponent CMS
- **收录日期**：2017-02-14
- **PoC 状态**：Not yet public

## 描述

OIC Exponent CMS是美国OIC集团公司的一套基于PHP的免费、开源的模块化内容管理系统（CMS）。该系统支持在页面中直接进行编辑，并提供用户管理、网站配置、内容编辑等功能。 OIC Exponent CMS 2.3.9版本中存在远程代码执行漏洞。攻击者可利用该漏洞上传任意文件到服务器，或在受影响的应用程序上下文中执行任意代码，也可能造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/158092.html
- https://cve.imfht.com/product/Exponent%20CMS
- https://nvd.nist.gov/vuln/detail/CVE-2016-7790
- https://nvd.nist.gov/vuln/detail/CVE-2016-7791
- https://github.com/advisories/GHSA-33hm-x4hv-3825
- https://fluidattacks.com/advisories/dylan
- https://www.immuniweb.com/advisory/HTB23290
- https://github.com/exponentcms/exponent-cms/blob/master/CHANGELOG.md
- https://cve.imfht.com/detail/CVE-2022-23048
- https://www.openwall.com/lists/oss-security/2016/09/22/6
