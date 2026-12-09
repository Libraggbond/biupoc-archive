---
title: Microsoft Windows和Microsoft Edge PDF 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: microsoft
product: Windows
published: '2016-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-Sp2BV1yh6628RFmsJcl7z16jNKkBJ3D2pxVFO6KMpZ0GUdoWzAXnTWfIqQNUBkLOpuqwIKHB7nW2LC0Cnuj3hvaHx301gwrWZ6WH1E3kH_fTg
references:
- https://avd.aliyun.com/detail?id=AVD-2020-1568
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2017/ms17-009
- https://nvd.nist.gov/vuln/detail/cve-2020-1568
- https://portal.msrc.microsoft.com/en-us/security-guidance/advisory/CVE-2020-1568
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2018-8464/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-068
- https://blog.talosintelligence.com/ms-pdf-vulnerability/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-102
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-009
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-pdf-library-remote-code-execultion-vulnerabilities
---

# Microsoft Windows和Microsoft Edge PDF 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-Sp2BV1yh6628RFmsJcl7z16jNKkBJ3D2pxVFO6KMpZ0GUdoWzAXnTWfIqQNUBkLOpuqwIKHB7nW2LC0Cnuj3hvaHx301gwrWZ6WH1E3kH_fTg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Windows
- **收录日期**：2016-06-16
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows和Microsoft Edge都是美国微软（Microsoft）公司的产品。前者是一系列操作系统；后者是一款Web浏览器，是Windows 10操作系统附带的默认浏览器。 Microsoft Windows和Microsoft Edge中存在远程代码执行漏洞。远程攻击者可借助特制的.pdf文件利用该漏洞在当前用户的上下文中执行任意代码。以下版本受到影响：Microsoft Windows 8.1，Windows Server 2012 Gold和R2，Windows 10 Gold和1511。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2020-1568
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2017/ms17-009
- https://nvd.nist.gov/vuln/detail/cve-2020-1568
- https://portal.msrc.microsoft.com/en-us/security-guidance/advisory/CVE-2020-1568
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2018-8464/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-068
- https://blog.talosintelligence.com/ms-pdf-vulnerability/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-102
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-009
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-pdf-library-remote-code-execultion-vulnerabilities
