---
title: HPE Network Automation软件远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: HPE Network Automation
published: '2016-09-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gVtXyqTysEviRVJWSczamh9kGN2ZAY6H8bVnWcrr-v6wQuDjR4rMNPuypbIIVpP5d-qCY-NIavWudAY6CIiqjv_aDuj4hFVxLQPevXcTZQ
references:
- https://www.sonicwall.com/blog/hpe-network-automation-rce-vulnerability-sept-30-2016
- https://support.hpe.com/hpesc/public/docDisplay?docId=c05030906&docLocale=en_US
- https://support.microfocus.com/kb/kmdoc.php?id=KM02994098
- https://www.cvedetails.com/cve/CVE-2016-8511/
- https://www.nsfocus.net/vulndb/32679
- https://app.opencve.io/cve/?vendor=hp&product=442085-b21&page=119
- https://support.hpe.com/hpsc/doc/public/display?docId=emr_na-c05279098
- https://www.icsisia.com/industry/content-834.html
---

# HPE Network Automation软件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gVtXyqTysEviRVJWSczamh9kGN2ZAY6H8bVnWcrr-v6wQuDjR4rMNPuypbIIVpP5d-qCY-NIavWudAY6CIiqjv_aDuj4hFVxLQPevXcTZQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：HPE Network Automation
- **收录日期**：2016-09-29
- **PoC 状态**：Not yet public

## 描述

HPE Network Automation是美国惠普企业（Hewlett Packard Enterprise，HPE）公司的一套网络自动化软件。该软件支持通过识别和修复安全漏洞避免影响网络，从而提高网络安全性、通过预防配置错误，提高网络稳定性和正常运行时间等。 HPE Network Automation软件中存在远程代码执行漏洞。远程攻击者可借助特制的序列化Java对象利用该漏洞执行任意代码。以下版本受到影响：HPE Network Automation Software 9.1x，9.2x，10.0x，10.1x。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sonicwall.com/blog/hpe-network-automation-rce-vulnerability-sept-30-2016
- https://support.hpe.com/hpesc/public/docDisplay?docId=c05030906&docLocale=en_US
- https://support.microfocus.com/kb/kmdoc.php?id=KM02994098
- https://www.cvedetails.com/cve/CVE-2016-8511/
- https://www.nsfocus.net/vulndb/32679
- https://app.opencve.io/cve/?vendor=hp&product=442085-b21&page=119
- https://support.hpe.com/hpsc/doc/public/display?docId=emr_na-c05279098
- https://www.icsisia.com/industry/content-834.html
