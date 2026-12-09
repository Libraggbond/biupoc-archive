---
title: Microsoft PowerPoint无效'TimeColorBehaviorContainer'记录远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Microsoft PowerPoint
published: '2011-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RxtRcRxtZNUoOEYVUgJYWnat3gHQdQWQ4UaYy2kSyFj7q9iB0YSKqaGtUI2m25u_lX3ZOcOcm1m1hKM7-ntmTPsPuAerVrif_GPIrcGy80WZIT0sEsLUqCZCQAemQbr1_GHAxD9C1v53iBamrJcE
references:
- https://cve.imfht.com/detail/CVE-2011-0655
- https://www.nsfocus.net/vulndb/16698
- http://cve.scap.org.cn/vulnerability/VHN-47591
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-022
- https://nvd.nist.gov/vuln/detail/CVE-2011-0655
- https://www.cve.org/CVERecord?id=CVE-2011-0655
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-022
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=24362
---

# Microsoft PowerPoint无效'TimeColorBehaviorContainer'记录远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RxtRcRxtZNUoOEYVUgJYWnat3gHQdQWQ4UaYy2kSyFj7q9iB0YSKqaGtUI2m25u_lX3ZOcOcm1m1hKM7-ntmTPsPuAerVrif_GPIrcGy80WZIT0sEsLUqCZCQAemQbr1_GHAxD9C1v53iBamrJcE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft PowerPoint
- **收录日期**：2011-04-14
- **PoC 状态**：Not yet public

## 描述

Microsoft PowerPoint是美国微软（Microsoft）公司的Office套件中的一个文档演示工具。 Microsoft Excel在实现上存在无效"TimeColorBehaviorContainer"记录远程代码执行漏洞，远程攻击者可利用此漏洞以当前用户权限执行任意代码，造成拒绝服务。 Microsoft PowerPoint处理特制PowerPoint文件的方式中存在一个远程代码执行漏洞。攻击者通过创建可作为电子邮件附件包含其中或在特制受控的网站存储的PP文件利用此漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-0655
- https://www.nsfocus.net/vulndb/16698
- http://cve.scap.org.cn/vulnerability/VHN-47591
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-022
- https://nvd.nist.gov/vuln/detail/CVE-2011-0655
- https://www.cve.org/CVERecord?id=CVE-2011-0655
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-022
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=24362
