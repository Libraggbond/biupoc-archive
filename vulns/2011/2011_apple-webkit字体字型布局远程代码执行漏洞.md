---
title: Apple Webkit字体字型布局远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apple
product: Apple Webkit
published: '2011-03-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SO_kgRV_OaTwYOl2KP_puwVG5EMkjl1CfkXTFPH1dQz8dggf5pl8tqxD8QfmbwxA4r6rfVgNaQKDVk2UsU6iVgHEql7tfYwte1FJsULYA0Z5
references:
- https://nic.seu.edu.cn/info/1047/1337.htm
- https://www.secrss.com/articles/56520
- https://support.apple.com/zh-cn/103656
- https://www.hkcert.org/tc/security-bulletin/apple-products-remote-code-execution-vulnerabilities_20230411
- https://nvd.nist.gov/vuln/detail/cve-2016-4657
- https://www.zerodayinitiative.com/advisories/ZDI-12-054/
- https://talosintelligence.com/vulnerability_reports/TALOS-2019-0967
- https://support.apple.com/zh-cn/103815
- https://nsfocusglobal.com/apple-webkit-remote-code-execution-vulnerability-cvs-2023-37450-notification/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/59214
---

# Apple Webkit字体字型布局远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SO_kgRV_OaTwYOl2KP_puwVG5EMkjl1CfkXTFPH1dQz8dggf5pl8tqxD8QfmbwxA4r6rfVgNaQKDVk2UsU6iVgHEql7tfYwte1FJsULYA0Z5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Apple Webkit
- **收录日期**：2011-03-04
- **PoC 状态**：Not yet public

## 描述

WebKit是KDE、苹果（Apple）、谷歌（Google）等公司共同开发的一套开源Web浏览器引擎，目前被Apple Safari及Google Chrome等浏览器使用。 Apple的iPhone Webkit库在实现上存在漏洞，远程攻击者可利用此漏洞在安装有影响系统中执行任意代码。此漏洞源于应用程序处理某些情况下的浮动块的方式，在执行伪元素生成的浮动块的布局操作时，应用程序将试图访问没有完全分配给字型数据哈希图的字型数据。因为此类型不完整，可导致任意代码的执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nic.seu.edu.cn/info/1047/1337.htm
- https://www.secrss.com/articles/56520
- https://support.apple.com/zh-cn/103656
- https://www.hkcert.org/tc/security-bulletin/apple-products-remote-code-execution-vulnerabilities_20230411
- https://nvd.nist.gov/vuln/detail/cve-2016-4657
- https://www.zerodayinitiative.com/advisories/ZDI-12-054/
- https://talosintelligence.com/vulnerability_reports/TALOS-2019-0967
- https://support.apple.com/zh-cn/103815
- https://nsfocusglobal.com/apple-webkit-remote-code-execution-vulnerability-cvs-2023-37450-notification/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/59214
