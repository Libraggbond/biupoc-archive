---
title: Pre Projects Pre Real Estate Listings 'profile.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Pre Projects Pre Real Estate Listings
published: '2009-08-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IW9nMFmNYXUM8tHRozduzFZaGZVzOr6TlVgFq94ZjQoK6URYlFlGpK9us38FKifaB2L16WCyXcstEUtBYOyf8eu-S6iM2Kk-8KMJE-OD0KD8r6rOq-TNdU8kR-2DT5SjwoWpxzw
references:
- https://www.exploit-db.com/exploits/7094
- https://nvd.nist.gov/vuln/detail/CVE-2008-7052
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46564
- https://www.cve.org/CVERecord?id=CVE-2008-7052
- https://cxsecurity.com/cveproduct/8030/13857/pre_real_estate_listings/
---

# Pre Projects Pre Real Estate Listings 'profile.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IW9nMFmNYXUM8tHRozduzFZaGZVzOr6TlVgFq94ZjQoK6URYlFlGpK9us38FKifaB2L16WCyXcstEUtBYOyf8eu-S6iM2Kk-8KMJE-OD0KD8r6rOq-TNdU8kR-2DT5SjwoWpxzw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Pre Projects Pre Real Estate Listings
- **收录日期**：2009-08-24
- **PoC 状态**：Not yet public

## 描述

Pre Projects Pre Real Estate Listings中的profile.php存在未限制文件上传漏洞。远程认证用户可以通过上传一个带有可执行性扩展名的文件作为一个侧面标识，然后再借助一个对re_images/中的文件的直接请求来访问它，从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/7094
- https://nvd.nist.gov/vuln/detail/CVE-2008-7052
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46564
- https://www.cve.org/CVERecord?id=CVE-2008-7052
- https://cxsecurity.com/cveproduct/8030/13857/pre_real_estate_listings/
