---
title: Microsoft Windows HTTP.sys 拒绝服务漏洞
cve: ''
severity: 中危
type: Dos
vendor: microsoft
product: Windows
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9TO6fsNsIYB48oBUtph1RdAMB6PNigcT4y-SGMQXOI3EGTFLwkmLRPndggUbqRZee6zry_5teYpoW5VtVrcQlItoMeZISA
references:
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2013/ms13-039
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-httpsys-denial-of-service-vulnerability
- https://support.microsoft.com/en-gb/topic/ms15-034-vulnerability-in-http-sys-could-allow-remote-code-execution-april-14-2015-e8755c1e-c5a8-fa75-c7b1-32087b127850
- https://nvd.nist.gov/vuln/detail/cve-2015-1635
- https://isc.sans.edu/diary/19583
- https://support.microsoft.com/zh-cn/topic/ms16-049-http-sys-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E7%A8%8B%E5%BA%8F-2016-%E5%B9%B4-4-%E6%9C%88-12-%E6%97%A5-a73e8caf-b36d-b60f-e1be-19c79464ee4c
- https://www.nsfocus.net/vulndb/143865
- https://www.sbr-info.com/fuwu/ld/639.html
- https://www.secrss.com/articles/54184
- https://www.sentinelone.com/vulnerability-database/cve-2026-33096/
- https://windowsforum.com/threads/cve-2026-49160-http-sys-dos-patch-tuesday-urgency-for-windows-web-stack.424687/
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2023-32084/
---

# Microsoft Windows HTTP.sys 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9TO6fsNsIYB48oBUtph1RdAMB6PNigcT4y-SGMQXOI3EGTFLwkmLRPndggUbqRZee6zry_5teYpoW5VtVrcQlItoMeZISA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dos
- **影响产品**：Windows
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows HTTP.sys 中存在拒绝服务漏洞，该漏洞是由于对特定数据验证不充分，可能导致系统进入无限循环状态引起的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2013/ms13-039
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-httpsys-denial-of-service-vulnerability
- https://support.microsoft.com/en-gb/topic/ms15-034-vulnerability-in-http-sys-could-allow-remote-code-execution-april-14-2015-e8755c1e-c5a8-fa75-c7b1-32087b127850
- https://nvd.nist.gov/vuln/detail/cve-2015-1635
- https://isc.sans.edu/diary/19583
- https://support.microsoft.com/zh-cn/topic/ms16-049-http-sys-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E7%A8%8B%E5%BA%8F-2016-%E5%B9%B4-4-%E6%9C%88-12-%E6%97%A5-a73e8caf-b36d-b60f-e1be-19c79464ee4c
- https://www.nsfocus.net/vulndb/143865
- https://www.sbr-info.com/fuwu/ld/639.html
- https://www.secrss.com/articles/54184
- https://www.sentinelone.com/vulnerability-database/cve-2026-33096/
- https://windowsforum.com/threads/cve-2026-49160-http-sys-dos-patch-tuesday-urgency-for-windows-web-stack.424687/
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2023-32084/
