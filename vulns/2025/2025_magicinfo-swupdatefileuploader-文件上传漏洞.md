---
title: MagicINFO SWUpdateFileUploader 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: MagicINFO SWUpdateFileUploader
published: '2025-09-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JjPt502fZRiiVK45dpWklIY85DDb4U5JGjaTSJA15DALicrh8o76BfDyTe1Pf36BoliElcpKTWygyynT1JxO7eGYW2NMkgvx2nXKkw
references:
- https://www.gm7.org/archives/45980
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-20803
- https://ssd-disclosure.com/ssd-advisory-samsung-magicinfo-unauthenticated-rce/
- https://isc.sans.edu/diary/31920
- https://invidis.com/sixteen-nine/2025/05/01/using-magicinfo-server-a-vulnerability-with-maximum-severity-discovered-and-patched/
- https://cyberpress.org/vulnerability-in-samsung-magicinfo-9/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-4632.yaml
- https://cybersecuritynews.com/samsung-magicinfo-vulnerability/
- https://www.huntress.com/blog/post-exploitation-activities-observed-from-samsung-magicinfo-9-server-flaw
- https://www.bleepingcomputer.com/news/security/samsung-magicinfo-9-server-rce-flaw-now-exploited-in-attacks/
---

# MagicINFO SWUpdateFileUploader 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JjPt502fZRiiVK45dpWklIY85DDb4U5JGjaTSJA15DALicrh8o76BfDyTe1Pf36BoliElcpKTWygyynT1JxO7eGYW2NMkgvx2nXKkw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：MagicINFO SWUpdateFileUploader
- **收录日期**：2025-09-12
- **PoC 状态**：Not yet public

## 描述

MagicINFO是三星（Samsung）推出的​​数字标牌（Digital Signage）综合管理平台​​，旨在帮助企业通过集中化的方式远程创建、部署、管理及优化显示设备内容，同时提供数据洞察和安全保障。&nbsp;MagicINFO 的/MagicInfo/servlet/SWUpdateFileUploader没有严格校验上传文件，攻击者可上传任意JSP 文件来获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/45980
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-20803
- https://ssd-disclosure.com/ssd-advisory-samsung-magicinfo-unauthenticated-rce/
- https://isc.sans.edu/diary/31920
- https://invidis.com/sixteen-nine/2025/05/01/using-magicinfo-server-a-vulnerability-with-maximum-severity-discovered-and-patched/
- https://cyberpress.org/vulnerability-in-samsung-magicinfo-9/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-4632.yaml
- https://cybersecuritynews.com/samsung-magicinfo-vulnerability/
- https://www.huntress.com/blog/post-exploitation-activities-observed-from-samsung-magicinfo-9-server-flaw
- https://www.bleepingcomputer.com/news/security/samsung-magicinfo-9-server-rce-flaw-now-exploited-in-attacks/
