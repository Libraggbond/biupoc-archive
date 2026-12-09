---
title: Microsoft Windows组策略远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: microsoft
product: Windows
published: '2015-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gjykZw5tz6mYmDNSGDJPhiidVADDlFI8nDkOxyO0VuIm86HX3ua_FBlejyzIFp02yZJbO9v-41-v6VPlqbx6oVtIcBXDfnXS3L1etgA
references:
- https://support.microsoft.com/zh-cn/topic/ms15-011-%E7%BB%84%E7%AD%96%E7%95%A5%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2015-%E5%B9%B4-2-%E6%9C%88-10-%E6%97%A5-91b4bda2-945d-455b-ebbb-01d1ec191328
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-011
- https://support.microsoft.com/en-us/topic/ms15-011-vulnerability-in-group-policy-could-allow-remote-code-execution-february-10-2015-91b4bda2-945d-455b-ebbb-01d1ec191328
- https://www.tenablecloud.cn/plugins/nessus/81264
- https://cve.imfht.com/detail/CVE-2015-0008
- https://www.h3c.com/cn/d_201502/856679_30003_0.htm
- https://www.hkcert.org/security-bulletin/microsoft-windows-group-policy-remote-code-execution-vulnerability
---

# Microsoft Windows组策略远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gjykZw5tz6mYmDNSGDJPhiidVADDlFI8nDkOxyO0VuIm86HX3ua_FBlejyzIFp02yZJbO9v-41-v6VPlqbx6oVtIcBXDfnXS3L1etgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Windows
- **收录日期**：2015-02-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 当已加入域的系统连接到域控制器时，在组策略如何接收和应用策略数据方面存在远程代码执行漏洞。成功利用此漏洞的攻击者可以完全控制受影响的系统。以下版本受到影响：Microsoft Windows Server 2003 SP2，Windows Vista SP2，Windows Server 2008 SP2和R2 SP1，Windows 7 SP1，Windows 8，Windows 8.1，Windows Server 2012 Gold和R2，Windows RT Gold和8.1。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/ms15-011-%E7%BB%84%E7%AD%96%E7%95%A5%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2015-%E5%B9%B4-2-%E6%9C%88-10-%E6%97%A5-91b4bda2-945d-455b-ebbb-01d1ec191328
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-011
- https://support.microsoft.com/en-us/topic/ms15-011-vulnerability-in-group-policy-could-allow-remote-code-execution-february-10-2015-91b4bda2-945d-455b-ebbb-01d1ec191328
- https://www.tenablecloud.cn/plugins/nessus/81264
- https://cve.imfht.com/detail/CVE-2015-0008
- https://www.h3c.com/cn/d_201502/856679_30003_0.htm
- https://www.hkcert.org/security-bulletin/microsoft-windows-group-policy-remote-code-execution-vulnerability
