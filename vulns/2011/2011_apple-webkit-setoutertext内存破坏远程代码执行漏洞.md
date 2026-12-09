---
title: Apple Webkit setOuterText内存破坏远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: apple
product: Apple Webkit
published: '2011-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wx4o2qnRaClDiuXajJHWRVq2JnmMcAP7MR7xv5wlfIb-AApXX_ijbPD9AMnXEaCqN9ch-lrjaZZkQ_bL-qizYK7FSWPg5wN49LpXR8oMjrEzjAFZ0wsgng
references:
- https://zone.ci/aliyun/ali_nvd/215079.html
- https://seclists.org/fulldisclosure/2011/Mar/29
- https://nvd.nist.gov/vuln/detail/CVE-2011-0116
- https://www.zerodayinitiative.com/advisories/ZDI-11-097/
- https://issues.chromium.org/issues/40086764
- https://cve.imfht.com/detail/CVE-2011-0116?lang=en
---

# Apple Webkit setOuterText内存破坏远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wx4o2qnRaClDiuXajJHWRVq2JnmMcAP7MR7xv5wlfIb-AApXX_ijbPD9AMnXEaCqN9ch-lrjaZZkQ_bL-qizYK7FSWPg5wN49LpXR8oMjrEzjAFZ0wsgng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Apple Webkit
- **收录日期**：2011-03-04
- **PoC 状态**：Not yet public

## 描述

WebKit是KDE、苹果（Apple）、谷歌（Google）等公司共同开发的一套开源Web浏览器引擎，目前被Apple Safari及Google Chrome等浏览器使用。 Apple的iPhone Webkit库在实现上存在漏洞，远程攻击者可利用此漏洞在安装有影响系统中执行任意代码。此漏洞源于Webkit htmlelement库的setOuterText方法，由于错误地跟踪了浏览器中的DOM操作，可能会导致利用之前释放的指针和远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nvd/215079.html
- https://seclists.org/fulldisclosure/2011/Mar/29
- https://nvd.nist.gov/vuln/detail/CVE-2011-0116
- https://www.zerodayinitiative.com/advisories/ZDI-11-097/
- https://issues.chromium.org/issues/40086764
- https://cve.imfht.com/detail/CVE-2011-0116?lang=en
