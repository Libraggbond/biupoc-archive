---
title: Microsoft PowerPoint无效'PersistDirectoryEntry'记录远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Microsoft PowerPoint
published: '2011-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oWrukyMh9d36xqRsPMIBqDqE5zTqbb91Tp8nlF-IY5boC-biIfza4oDEp8FqhWWuIBokkVChsL3o4wXXEJiUv6InDvzs6NaVtshGkpzInSlzf_7sQog1CprgYfdnen45UDnl8xS3VlMHKw
references:
- https://www.nsfocus.net/vulndb/16699
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-022
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-022
- https://nvd.nist.gov/vuln/detail/CVE-2011-0656
- https://www.zerodayinitiative.com/advisories/ZDI-11-125/
- https://www.cvedetails.com/microsoft-bulletin/ms11-022/
- https://cve.imfht.com/detail/CVE-2011-0656?lang=en
---

# Microsoft PowerPoint无效'PersistDirectoryEntry'记录远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oWrukyMh9d36xqRsPMIBqDqE5zTqbb91Tp8nlF-IY5boC-biIfza4oDEp8FqhWWuIBokkVChsL3o4wXXEJiUv6InDvzs6NaVtshGkpzInSlzf_7sQog1CprgYfdnen45UDnl8xS3VlMHKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft PowerPoint
- **收录日期**：2011-04-14
- **PoC 状态**：Not yet public

## 描述

Microsoft PowerPoint是美国微软（Microsoft）公司的Office套件中的一个文档演示工具。 Microsoft PowerPoint 2002 SP3，2003 SP3，2007 SP2和2010；基于Mac的Office 2004，2008和2011；基于Mac的Open XML File Format Converter；Word，Excel和PowerPoint 2007 File Formats SP2的Office Compatibility Pack；PowerPoint Viewer；PowerPoint Viewer 2007 SP2；以及PowerPoint Web App不能正确验证PowerPoint文档中的PersistDirectoryEntry记录。远程攻击者可借助带有畸形记录的Slide以当前用户权限执行任意代码，造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/16699
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-022
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-022
- https://nvd.nist.gov/vuln/detail/CVE-2011-0656
- https://www.zerodayinitiative.com/advisories/ZDI-11-125/
- https://www.cvedetails.com/microsoft-bulletin/ms11-022/
- https://cve.imfht.com/detail/CVE-2011-0656?lang=en
