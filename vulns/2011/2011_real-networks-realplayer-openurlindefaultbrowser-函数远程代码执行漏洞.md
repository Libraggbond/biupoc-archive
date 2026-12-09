---
title: Real Networks RealPlayer 'OpenURLInDefaultBrowser()'函数远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Real Networks RealPlayer
published: '2011-04-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Jxc6E5IvTbTdOFJHCf4eTLsgUFHUWeQr3AaoCr_462stZNvMhUCuwRlAXclTkb_zNsHMlvRkEhZX9FL2NSfFKmTAG1gvXuP11vGnpLQDwmlF-yUtBMI6GlBmwyl9ymsf_RjfIi__Wdh-efA
references:
- https://www.hkcert.org/security-bulletin/realnetworks-realplayer-openurlindefaultbrowser-vulnerability
- https://www.hkcert.org/tc/security-bulletin/realnetworks-realplayer-openurlindefaultbrowser-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2011-1426
- https://www.zerodayinitiative.com/advisories/ZDI-11-122/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/66728
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2011/msvr11-003
- https://cve.imfht.com/detail/CVE-2011-1426?lang=en
---

# Real Networks RealPlayer 'OpenURLInDefaultBrowser()'函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jxc6E5IvTbTdOFJHCf4eTLsgUFHUWeQr3AaoCr_462stZNvMhUCuwRlAXclTkb_zNsHMlvRkEhZX9FL2NSfFKmTAG1gvXuP11vGnpLQDwmlF-yUtBMI6GlBmwyl9ymsf_RjfIi__Wdh-efA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Real Networks RealPlayer
- **收录日期**：2011-04-19
- **PoC 状态**：Not yet public

## 描述

RealNetworks RealNetworks RealPlayer是美国RealNetworks公司开发的一套媒体播放器产品。该产品提供下载/转换视频（在网页中）、编辑视频、管理媒体文件等功能。 RealNetworks RealPlayer 11.0至11.1，14.0.0至14.0.2，以及RealPlayer SP 1.0至1.1.5版本中的OpenURLInDefaultBrowser方法在调用时，会根据操作系统的文件类型默认处理程序，打开并执行第一个参数。远程攻击者可以通过特制的.rnx文件到达RealPlayer的内部浏览器，在用户使用RealPlayer时执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/security-bulletin/realnetworks-realplayer-openurlindefaultbrowser-vulnerability
- https://www.hkcert.org/tc/security-bulletin/realnetworks-realplayer-openurlindefaultbrowser-vulnerability
- https://www.cve.org/CVERecord?id=CVE-2011-1426
- https://www.zerodayinitiative.com/advisories/ZDI-11-122/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/66728
- https://learn.microsoft.com/zh-cn/security-updates/vulnerabilityresearchadvisories/2011/msvr11-003
- https://cve.imfht.com/detail/CVE-2011-1426?lang=en
