---
title: X.Org libXxf86vm ‘XF86VidModeGetGammaRamp()’函数远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: X.Org libXxf86vm
published: '2013-06-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Rsx-a28oMDA2rOSD-bZWJPmVh0DnSZDOcQSjNkuIEEnZVbUakM9K2lcKUxFfR9SQLw_4A6wyr9J20tQhnJpVK8hCyHgFpNl5UesoHy5nQzAKGyaDHGkZpoiG6mnKWERfGHb0xjGXJzEe
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-2001
- https://cve.imfht.com/detail/CVE-2013-2001
- https://ubuntu.com/security/CVE-2013-2001
- https://access.redhat.com/security/cve/cve-2013-2001
- https://lists.x.org/archives/xorg-announce/2013-May/002236.html
- https://bugzilla.redhat.com/show_bug.cgi?id=960350
- http://202.112.51.190:8080/vulns?related=VHN-61996
---

# X.Org libXxf86vm ‘XF86VidModeGetGammaRamp()’函数远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Rsx-a28oMDA2rOSD-bZWJPmVh0DnSZDOcQSjNkuIEEnZVbUakM9K2lcKUxFfR9SQLw_4A6wyr9J20tQhnJpVK8hCyHgFpNl5UesoHy5nQzAKGyaDHGkZpoiG6mnKWERfGHb0xjGXJzEe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：X.Org libXxf86vm
- **收录日期**：2013-06-16
- **PoC 状态**：Not yet public

## 描述

libXxf86vm是X.Org软件基金会运作的一个XFree86-VidModeExtension扩展的接口，允许客户端应用程序获取和设置视频模式时序。 X.org libXxf86vm 1.1.2以及更早版本中存在缓冲区溢出漏洞。具有X servers权限的攻击者可通过向XF86VidModeGetGammaRamp函数发送特制的长度值或索引值，从而利用该漏洞导致拒绝服务（崩溃）亦有可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-2001
- https://cve.imfht.com/detail/CVE-2013-2001
- https://ubuntu.com/security/CVE-2013-2001
- https://access.redhat.com/security/cve/cve-2013-2001
- https://lists.x.org/archives/xorg-announce/2013-May/002236.html
- https://bugzilla.redhat.com/show_bug.cgi?id=960350
- http://202.112.51.190:8080/vulns?related=VHN-61996
