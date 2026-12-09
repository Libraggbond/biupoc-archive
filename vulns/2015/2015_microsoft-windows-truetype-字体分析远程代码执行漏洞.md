---
title: Microsoft Windows TrueType 字体分析远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Windows
published: '2015-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ClxGdGbUX6OtxRGzYCL-BVw6-IwvlSbLxk6Y59VK-0775uhlcc7Mq8Tcxd500DWQVdiMTJZ89v2xL-GNjYmq-ttJPULiO47C8k0gNeRIgkYtM9Wiz52PE993
references:
- https://www.h3c.com/cn/d_201508/889696_30003_0.htm
- https://www.cnblogs.com/mrhonest/p/10907212.html
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2013/ms13-053
- https://cve.imfht.com/detail/CVE-2015-0059
- https://www.hkcert.org/tc/security-bulletin/microsoft-font-drivers-remote-code-execution-vulnerabilities
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-058
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-087
- https://nvd.nist.gov/vuln/detail/CVE-2015-2455
- https://www.kb.cert.org/vuls/id/316553
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-044
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-080
---

# Microsoft Windows TrueType 字体分析远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ClxGdGbUX6OtxRGzYCL-BVw6-IwvlSbLxk6Y59VK-0775uhlcc7Mq8Tcxd500DWQVdiMTJZ89v2xL-GNjYmq-ttJPULiO47C8k0gNeRIgkYtM9Wiz52PE993) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Windows
- **收录日期**：2015-02-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。win32k.sys是Windows子系统的内核部分，是一个内核模式设备驱动程序，它包含有窗口管理器、后台控制窗口和屏幕输出管理等。TrueType Font Parsing是一个TrueType字体分析器。 由于Microsoft Windows内核模式驱动程序(Win32k.sys)没有正确处理TrueType字体，因此驱动程序中存在一个远程代码执行漏洞。成功利用此漏洞的攻击者可以运行内核模式中的任意代码。攻击者随后可安装程序；查看、更改或删除数据；或者创建拥有完全管理权限的新帐户。以下版本受到影响：Microsoft Windows Server 2008 R2 SP1，Windows 7 SP1，Windows 8，Windows 8.1，Windows Server 2012 Gold和R2，Windows RT Gold和8.1。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.h3c.com/cn/d_201508/889696_30003_0.htm
- https://www.cnblogs.com/mrhonest/p/10907212.html
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2013/ms13-053
- https://cve.imfht.com/detail/CVE-2015-0059
- https://www.hkcert.org/tc/security-bulletin/microsoft-font-drivers-remote-code-execution-vulnerabilities
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2014/ms14-058
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-087
- https://nvd.nist.gov/vuln/detail/CVE-2015-2455
- https://www.kb.cert.org/vuls/id/316553
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-044
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-080
