---
title: McAfee SaaS Endpoint Protection MyAsUtil5.2.0.603.dll MyASUtil.InstallInfo实例化设计远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: McAfee SaaS Endpoint Protection
published: '2011-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1qDpDCveZbFHMHmB5dXzMZprhxVLj28Bdgmome1MODNIuQNiHPSNhmiWdt8npMi5UcQxY2PbTCGyG1SHH9UgY4LumN1jkAygyPMr0l2dyH_f232h7MBCAEltjHm40hOnUd8QddBz7VELtzNwAxcJ-lYzXnCOSI_jU1UyJeySqvw6wo8-gt3yNA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-3006
- https://cve.imfht.com/detail/CVE-2011-3006
- https://cve.imfht.com/detail/CVE-2011-3006?lang=en
- https://www.cisa.gov/news-events/bulletins/sb11-228
- https://cve.imfht.com/tag/type:xss?page=1407
---

# McAfee SaaS Endpoint Protection MyAsUtil5.2.0.603.dll MyASUtil.InstallInfo实例化设计远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1qDpDCveZbFHMHmB5dXzMZprhxVLj28Bdgmome1MODNIuQNiHPSNhmiWdt8npMi5UcQxY2PbTCGyG1SHH9UgY4LumN1jkAygyPMr0l2dyH_f232h7MBCAEltjHm40hOnUd8QddBz7VELtzNwAxcJ-lYzXnCOSI_jU1UyJeySqvw6wo8-gt3yNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：McAfee SaaS Endpoint Protection
- **收录日期**：2011-08-11
- **PoC 状态**：Not yet public

## 描述

McAfee SaaS Endpoint Protection Suite之前名为Total Protection Service，可有效防护病毒、间谍软件、Web威胁和黑客攻击。 McAfee SaaS Endpoint Protection 5.2.1版本和之前版本的MyAsUtil5.2.0.603.dll中的MyAsUtil ActiveX控件中存在漏洞。远程攻击者可使用跨站脚本攻击绕过MyASUtil.SecureObjectFactory.CreateSecureObject域执行策略，以创建MyASUtil.InstallInfo实例。可使用MyASUtil.InstallInfo.RunUserProgram函数执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-3006
- https://cve.imfht.com/detail/CVE-2011-3006
- https://cve.imfht.com/detail/CVE-2011-3006?lang=en
- https://www.cisa.gov/news-events/bulletins/sb11-228
- https://cve.imfht.com/tag/type:xss?page=1407
