---
title: X.Org libXv ‘XvQueryPortAttributes()’函数远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: X.Org libXv
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2SAEp4oYihmNGaVL1V6sqtamy10xJatfYowvMmbkw3saQOTr_XayJBUWBK2RnR_BHOxopM2vgkEtexy0XdEu8bmUZn2hocN7VV0gDmohQIngcom_CNsblixuSLsjLrS6Jtk
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-2066
- https://access.redhat.com/security/cve/cve-2013-2066
- https://nvd.nist.gov/vuln/detail/CVE-2013-1989
- https://lists.x.org/archives/xorg-announce/2013-May/002242.html
- https://ubuntu.com/security/CVE-2013-2066
- https://explore.alas.aws.amazon.com/CVE-2013-2066.html
- http://202.112.51.190:8080/vulns/2?related=VHN-62003
---

# X.Org libXv ‘XvQueryPortAttributes()’函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2SAEp4oYihmNGaVL1V6sqtamy10xJatfYowvMmbkw3saQOTr_XayJBUWBK2RnR_BHOxopM2vgkEtexy0XdEu8bmUZn2hocN7VV0gDmohQIngcom_CNsblixuSLsjLrS6Jtk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：X.Org libXv
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

X.Org libXv是X.Org基金会运作的一个X Video扩展专属的基于Xlib的客户端库。 X.org libXv 1.0.7以及更早版本中存在缓冲区溢出漏洞。具有X servers权限的攻击者可通过将特制的长度值或索引值发送至XvQueryPortAttributes函数，从而利用该漏洞导致拒绝服务（崩溃），亦有可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-2066
- https://access.redhat.com/security/cve/cve-2013-2066
- https://nvd.nist.gov/vuln/detail/CVE-2013-1989
- https://lists.x.org/archives/xorg-announce/2013-May/002242.html
- https://ubuntu.com/security/CVE-2013-2066
- https://explore.alas.aws.amazon.com/CVE-2013-2066.html
- http://202.112.51.190:8080/vulns/2?related=VHN-62003
