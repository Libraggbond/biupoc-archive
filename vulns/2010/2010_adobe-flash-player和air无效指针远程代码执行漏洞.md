---
title: Adobe Flash Player和AIR无效指针远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: adobe
product: Adobe Flash Player AIR
published: '2010-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1OsDrtkU3QWLDMQ0L2dbZRjGfaV32yciypIdGOYl9a1zegq4R80CqTfEiYUo-WV6Lqp8Hm4j8zAMMnJeWvt3V4ynq3evoJw9iMkMgYq4lvxfNP1GID59
references:
- https://www.h3c.com/cn/d_201505/869529_30003_0.htm
- https://cve.imfht.com/detail/CVE-2010-2174
- https://www.cnvd.org.cn/flaw/flawListByManu/49517?max=20&offset=0
- https://www.hkcert.org/tc/security-bulletin/apple-mac-os-x-multiple-vulnerabilities-9
- https://www1.szu.edu.cn/nc/view.asp?id=278
- https://nvd.nist.gov/vuln/detail/cve-2014-8439
- https://exchange.xforce.ibmcloud.com/vulnerabilities/59323
- https://www.hkcert.org/security-bulletin/adobe-flash-player-and-air-multiple-code-execution-vulnerabilities
- https://helpx.adobe.com/security/products/flash-player/apsb15-16.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-3077
---

# Adobe Flash Player和AIR无效指针远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1OsDrtkU3QWLDMQ0L2dbZRjGfaV32yciypIdGOYl9a1zegq4R80CqTfEiYUo-WV6Lqp8Hm4j8zAMMnJeWvt3V4ynq3evoJw9iMkMgYq4lvxfNP1GID59) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Adobe Flash Player AIR
- **收录日期**：2010-06-16
- **PoC 状态**：Not yet public

## 描述

Adobe Flash Player是美国奥多比（Adobe）公司的一款跨平台、基于浏览器的多媒体播放器产品。该产品支持跨屏幕和浏览器查看应用程序、内容和视频。 Adobe Flash Player 9.0.277.0之前的版本和10.1.53.64之前的10.x版本，Adobe AIR 2.0.2.12610版本中存在漏洞。攻击者可借助与“无效指针漏洞”和新类(0x58)运算符有关的未明向量执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.h3c.com/cn/d_201505/869529_30003_0.htm
- https://cve.imfht.com/detail/CVE-2010-2174
- https://www.cnvd.org.cn/flaw/flawListByManu/49517?max=20&offset=0
- https://www.hkcert.org/tc/security-bulletin/apple-mac-os-x-multiple-vulnerabilities-9
- https://www1.szu.edu.cn/nc/view.asp?id=278
- https://nvd.nist.gov/vuln/detail/cve-2014-8439
- https://exchange.xforce.ibmcloud.com/vulnerabilities/59323
- https://www.hkcert.org/security-bulletin/adobe-flash-player-and-air-multiple-code-execution-vulnerabilities
- https://helpx.adobe.com/security/products/flash-player/apsb15-16.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-3077
