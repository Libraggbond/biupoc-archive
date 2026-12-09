---
title: Microsoft Internet Explorer和Edge 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: microsoft
product: Microsoft Internet Explorer, Edge
published: '2016-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mCXUPA7bPCLzPTPMHpTXpQBrAYRL40MIBMkVW4JMWUk3Imo7BRZVQDQf_d-tehJpxLrgDKx1kGUARPin8TZikdAYLppk8JBtAyNkBAwx-_3cMOBdFTE
references:
- https://www.h3c.com/cn/d_201602/918325_30003_0.htm
- https://xlab.tencent.com/cn/2015/12/29/xlab-15-025/
- https://www1.szu.edu.cn/nc/view.asp?id=450
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-079
- https://www.cnblogs.com/SecurityKid/p/7414028.html
- https://nic.hrbeu.edu.cn/info/1004/1564.htm
- https://developer.aliyun.com/article/116881
- https://xlab.tencent.com/cn/2015/11/30/xlab-15-003/
- https://www.sdfzxy.edu.cn/tsg/info/1251/3941.htm
- https://www.sentinelone.com/vulnerability-database/cve-2020-0878/
- https://www.h3c.com/cn/d_201703/975015_30003_0.htm
- https://www.bit.edu.cn/tzgg17/wlfw/a182727.htm
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2016/ms16-052
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-119
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
- https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnotes-security
- https://www.hkcert.org/security-bulletin/microsoft-edge-remote-code-execution-vulnerability_20260317
- https://zeropath.com/blog/cve-2025-59251-microsoft-edge-rce-summary
---

# Microsoft Internet Explorer和Edge 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mCXUPA7bPCLzPTPMHpTXpQBrAYRL40MIBMkVW4JMWUk3Imo7BRZVQDQf_d-tehJpxLrgDKx1kGUARPin8TZikdAYLppk8JBtAyNkBAwx-_3cMOBdFTE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft Internet Explorer, Edge
- **收录日期**：2016-10-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer（IE）和Microsoft Edge都是美国微软（Microsoft）公司开发的Web浏览器。前者是Windows 10之前操作系统附带的默认浏览器，后者是最新操作系统Windows 10附带的默认浏览器。 Microsoft IE 11和Edge中存在远程代码执行漏洞，该漏洞源于程序没有正确处理内存中的对象。远程攻击者可借助特制的网站利用该漏洞在执行任意代码或造成拒绝服务（内存损坏）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.h3c.com/cn/d_201602/918325_30003_0.htm
- https://xlab.tencent.com/cn/2015/12/29/xlab-15-025/
- https://www1.szu.edu.cn/nc/view.asp?id=450
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-079
- https://www.cnblogs.com/SecurityKid/p/7414028.html
- https://nic.hrbeu.edu.cn/info/1004/1564.htm
- https://developer.aliyun.com/article/116881
- https://xlab.tencent.com/cn/2015/11/30/xlab-15-003/
- https://www.sdfzxy.edu.cn/tsg/info/1251/3941.htm
- https://www.sentinelone.com/vulnerability-database/cve-2020-0878/
- https://www.h3c.com/cn/d_201703/975015_30003_0.htm
- https://www.bit.edu.cn/tzgg17/wlfw/a182727.htm
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2016/ms16-052
- https://nvd.nist.gov/vuln/detail/cve-2018-8631
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-119
- https://www.sentinelone.com/vulnerability-database/cve-2020-0674/
- https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnotes-security
- https://www.hkcert.org/security-bulletin/microsoft-edge-remote-code-execution-vulnerability_20260317
- https://zeropath.com/blog/cve-2025-59251-microsoft-edge-rce-summary
