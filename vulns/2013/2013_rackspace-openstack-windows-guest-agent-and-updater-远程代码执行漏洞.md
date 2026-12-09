---
title: Rackspace Openstack Windows Guest Agent and Updater 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2013-12-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/utXhpRHMyyCsluLlgBnnSLZByCgXWLV8AvYXnHIwvaiNMqAvFZUixmVa1aqbM9YScQ8DYO2lUGM1gHqC7W-Dm66VESUqXiYMzfkM1gXL6S9x09KFFTELyFhnVQVClIfE0jQdW6M
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-6795
- https://app.opencve.io/cve/?vendor=rackspace
- https://www.suse.com/security/cve/CVE-2013-6795.html
- https://nvd.nist.gov/products/cpe/detail/228300?namingFormat=2.3&orderBy=CPEURI&keyword=windows&status=FINAL
- https://www.secdoctor.com/html/wlrqffzx/26550.html
- https://cxsecurity.com/cvevendor/12448/rackspace/
- https://www.threatquarters.com/cves/CVE-2013-6795
---

# Rackspace Openstack Windows Guest Agent and Updater 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/utXhpRHMyyCsluLlgBnnSLZByCgXWLV8AvYXnHIwvaiNMqAvFZUixmVa1aqbM9YScQ8DYO2lUGM1gHqC7W-Dm66VESUqXiYMzfkM1gXL6S9x09KFFTELyFhnVQVClIfE0jQdW6M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2013-12-25
- **PoC 状态**：Not yet public

## 描述

Rackspace Openstack Windows Guest Agent and Updater是美国Rackspace公司的一套OpenStack Nova中的云服务实例所使用的Windows代理和更新程序。 XenServer 1.2.6.0之前的版本的Rackspace Openstack Windows Guest Agent and Updater中存在安全漏洞，该漏洞源于应用程序没有限制访问代理更新。远程攻击者可通过发送特制的‘.NET ’序列化对象到TCP 1984端口，并提供恶意的更新文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-6795
- https://app.opencve.io/cve/?vendor=rackspace
- https://www.suse.com/security/cve/CVE-2013-6795.html
- https://nvd.nist.gov/products/cpe/detail/228300?namingFormat=2.3&orderBy=CPEURI&keyword=windows&status=FINAL
- https://www.secdoctor.com/html/wlrqffzx/26550.html
- https://cxsecurity.com/cvevendor/12448/rackspace/
- https://www.threatquarters.com/cves/CVE-2013-6795
