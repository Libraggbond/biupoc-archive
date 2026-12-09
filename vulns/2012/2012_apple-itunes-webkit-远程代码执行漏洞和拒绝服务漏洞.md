---
title: Apple iTunes WebKit 远程代码执行漏洞和拒绝服务漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: apple
product: Apple iTunes WebKit
published: '2012-09-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5Fm9h_W8MJU-Dj4TQqu_sW5bJQs2aV3qx_MTbXXCxniggzN1FUj9Rc-ZIdo0HhSZexAcfQZHPGeiVvktrZhDgRgxTLRbkrn495ng1iFzWVcKPxLH5-FFcA
references:
- https://www.tenable.com/plugins/nessus/95825
- https://cvepremium.circl.lu/vuln/cnvd-2017-16618
- https://www.tenable.com/plugins/nessus/94971
- https://www.hkcert.org/security-bulletin/apple-itunes-remote-code-execution-vulnerability_20240510
- https://nvd.nist.gov/vuln/detail/CVE-2011-0148
- https://support.apple.com/en-us/103085
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-05871
- https://avd.aliyun.com/detail?id=AVD-2018-4121
- https://support.apple.com/en-us/103542
- https://nvd.nist.gov/vuln/detail/CVE-2011-3244
---

# Apple iTunes WebKit 远程代码执行漏洞和拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5Fm9h_W8MJU-Dj4TQqu_sW5bJQs2aV3qx_MTbXXCxniggzN1FUj9Rc-ZIdo0HhSZexAcfQZHPGeiVvktrZhDgRgxTLRbkrn495ng1iFzWVcKPxLH5-FFcA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Apple iTunes WebKit
- **收录日期**：2012-09-13
- **PoC 状态**：Not yet public

## 描述

WebKit是KDE、苹果（Apple）、谷歌（Google）等公司共同开发的一套开源Web浏览器引擎，目前被Apple Safari及Google Chrome等浏览器使用。 使用在Apple iTunes 10.7之前版本中的WebKit中存在漏洞。远程攻击者可利用该漏洞通过特制的网站执行任意代码，或导致拒绝服务（内存破坏和应用程序崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.tenable.com/plugins/nessus/95825
- https://cvepremium.circl.lu/vuln/cnvd-2017-16618
- https://www.tenable.com/plugins/nessus/94971
- https://www.hkcert.org/security-bulletin/apple-itunes-remote-code-execution-vulnerability_20240510
- https://nvd.nist.gov/vuln/detail/CVE-2011-0148
- https://support.apple.com/en-us/103085
- https://www.cnvd.org.cn/flaw/show/CNVD-2013-05871
- https://avd.aliyun.com/detail?id=AVD-2018-4121
- https://support.apple.com/en-us/103542
- https://nvd.nist.gov/vuln/detail/CVE-2011-3244
