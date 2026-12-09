---
title: W2B phpAdBoard 'index.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: php
product: PHP
published: '2009-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2oVO8Uw0dz62AWgAnQrswdrRgzHfjdT7M4ktiF9oaSMuJJn8epF3g_rlTrsTzPgm14ZqHtI6qQ050LEZeBgi4XILoiyXgC3JvaOw
references:
- https://www.exploit-db.com/exploits/7562
- https://www.cvedetails.com/cve/CVE-2008-6921/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47593
- https://cxsecurity.com/cveproduct/3583/15151/phpadboard/
---

# W2B phpAdBoard 'index.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2oVO8Uw0dz62AWgAnQrswdrRgzHfjdT7M4ktiF9oaSMuJJn8epF3g_rlTrsTzPgm14ZqHtI6qQ050LEZeBgi4XILoiyXgC3JvaOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2009-08-11
- **PoC 状态**：Not yet public

## 描述

phpAdBoard 1.8版本的index.php中存在任意文件上传漏洞。远程攻击者可以通过上传一个具有可执行扩展名的文件并通过一个对photoes/的文件的直接请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/7562
- https://www.cvedetails.com/cve/CVE-2008-6921/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47593
- https://cxsecurity.com/cveproduct/3583/15151/phpadboard/
