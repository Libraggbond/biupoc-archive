---
title: Microsoft IE未初始化内存远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft IE
published: '2010-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ihPptPOD91Emtph6v_G3HL9ufidqTdcBrVPgJ3M4k89qSmpAqCuN5z-vBQnC8Pv2dUVvMbc3BrUBwIVDxRN2n_1_xD6rBn49AWFqrkycKKbB
references:
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-106
- https://avd.aliyun.com/detail?id=AVD-2011-1262
- https://zone.ci/aliyun/ali_nvd/214050.html
- https://www.nsfocus.net/vulndb/16984
- https://zone.ci/aliyun/ali_nvd/214054.html
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-018
- https://nvd.nist.gov/vuln/detail/CVE-2010-3326
- https://exchange.xforce.ibmcloud.com/vulnerabilities/45564
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-003
- https://vulners.com/seebug/SSV:20170
---

# Microsoft IE未初始化内存远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ihPptPOD91Emtph6v_G3HL9ufidqTdcBrVPgJ3M4k89qSmpAqCuN5z-vBQnC8Pv2dUVvMbc3BrUBwIVDxRN2n_1_xD6rBn49AWFqrkycKKbB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft IE
- **收录日期**：2010-06-09
- **PoC 状态**：Not yet public

## 描述

Internet Explorer是Windows操作系统中默认捆绑的web浏览器。 Internet Explorer访问尚未正确初始化对象的方式中存在一个远程执行代码漏洞。攻击者可以通过构建特制的网页来利用该漏洞，当用户查看网页时，该漏洞可能允许远程执行代码。成功利用此漏洞的攻击者可以获得与登录用户相同的用户权限。如果用户使用管理用户权限登录，成功利用此漏洞的攻击者便可完全控制受影响的系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-106
- https://avd.aliyun.com/detail?id=AVD-2011-1262
- https://zone.ci/aliyun/ali_nvd/214050.html
- https://www.nsfocus.net/vulndb/16984
- https://zone.ci/aliyun/ali_nvd/214054.html
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2015/ms15-018
- https://nvd.nist.gov/vuln/detail/CVE-2010-3326
- https://exchange.xforce.ibmcloud.com/vulnerabilities/45564
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-003
- https://vulners.com/seebug/SSV:20170
