---
title: CA Total Defense Heartbeat Web服务远程代码执行漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: CA Total Defense Heartbeat
published: '2011-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PJGkCLuXXpI53OtPX7KXXKZqdT6fR6hd8csVYpsAPwDmR6rAaxG_BwOsYsgTEb2RKcg05E0ys54fHfNUY2TZd2cMYnqAbEPkeLGmdLFWHc5Qql94cLNH
references:
- https://www.zerodayinitiative.com/advisories/ZDI-11-126/
- https://cve.imfht.com/detail/CVE-2011-1654
- https://www.cvedetails.com/cve/CVE-2011-1654/
- https://www.cve.org/CVERecord?id=CVE-2011-1654
- https://www.nsfocus.net/vulndb/16720
- https://seclists.org/fulldisclosure/2011/Apr/233
- https://avd.aliyun.com/product?prod=total_defense&page=-132
- https://cve.imfht.com/detail/CVE-2011-1654?lang=en
- https://vulnerability.circl.lu/vuln/CVE-2011-1654
---

# CA Total Defense Heartbeat Web服务远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PJGkCLuXXpI53OtPX7KXXKZqdT6fR6hd8csVYpsAPwDmR6rAaxG_BwOsYsgTEb2RKcg05E0ys54fHfNUY2TZd2cMYnqAbEPkeLGmdLFWHc5Qql94cLNH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：CA Total Defense Heartbeat
- **收录日期**：2011-04-18
- **PoC 状态**：Not yet public

## 描述

Computer Associates Total Defense是集成了反病毒、反间谍、网关安全、主机入侵防护系统等网络安全服务为一体的多层防护系统。 CA Total Defense（TD）SE2之前的r12版本中的Management Server的Heartbeat Web Service中存在目录遍历攻击漏洞。由于CA.Itm.Server.ManagementWS.dll错误过滤了用户控制的输入，远程攻击者可以借助FileUploadHandler.ashx上传请求中的GUID参数中的目录遍历序列，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/ZDI-11-126/
- https://cve.imfht.com/detail/CVE-2011-1654
- https://www.cvedetails.com/cve/CVE-2011-1654/
- https://www.cve.org/CVERecord?id=CVE-2011-1654
- https://www.nsfocus.net/vulndb/16720
- https://seclists.org/fulldisclosure/2011/Apr/233
- https://avd.aliyun.com/product?prod=total_defense&page=-132
- https://cve.imfht.com/detail/CVE-2011-1654?lang=en
- https://vulnerability.circl.lu/vuln/CVE-2011-1654
