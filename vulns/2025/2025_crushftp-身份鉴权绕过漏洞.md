---
title: CrushFTP 身份鉴权绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: FTP
published: '2025-03-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ftp2fvVz6-ZZXKFnRSooBd2E9ezWXyv5MNbaYxQ07xlQvYIeGr2vExEdPbJ_n1oxIWRtyFgkK7kKV8Qt
references:
- https://www.secrss.com/articles/77245?app=1
- https://cloud.tencent.com/developer/article/2632316
- https://zhuanlan.zhihu.com/p/1946995078242477291
- https://tencentcloud.csdn.net/69ea42480a2f6a37c5a3ae97.html
- https://github.com/Lern0n/Lernon-POC/blob/main/wpoc/CrushFTP/CrushFTP%E8%BA%AB%E4%BB%BD%E9%AA%8C%E8%AF%81%E7%BB%95%E8%BF%87(CVE-2025-2825).md
- https://cloud.tencent.com/developer/article/2631200
- https://ddpoc.com/DVB-2025-9025.html
- https://cn-sec.com/archives/3901712.html
- https://www.4hou.com/posts/W1Rx
- https://projectdiscovery.io/blog/crushftp-authentication-bypass
- https://nvd.nist.gov/vuln/detail/CVE-2025-31161
- https://www.huntress.com/blog/crushftp-cve-2025-31161-auth-bypass-and-post-exploitation
- https://horizon3.ai/attack-research/attack-blogs/crushftp-authentication-bypass-indicators-of-compromise/
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/cve-2025-2825-crushftp-authentication-bypass
- https://crushftp.com/crush11wiki/Wiki.jsp?page=Update
---

# CrushFTP 身份鉴权绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ftp2fvVz6-ZZXKFnRSooBd2E9ezWXyv5MNbaYxQ07xlQvYIeGr2vExEdPbJ_n1oxIWRtyFgkK7kKV8Qt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：FTP
- **收录日期**：2025-03-29
- **PoC 状态**：Not yet public

## 描述

鉴权绕过漏洞是指攻击者通过某些手段绕过系统的正常权限验证机制，获取未授权的访问或执行权限。这种漏洞通常存在于身份验证、授权检查、权限控制等环节的不足或缺陷中，使得未经授权的用户能够访问或操作敏感数据、执行关键操作，甚至获取系统控制权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/77245?app=1
- https://cloud.tencent.com/developer/article/2632316
- https://zhuanlan.zhihu.com/p/1946995078242477291
- https://tencentcloud.csdn.net/69ea42480a2f6a37c5a3ae97.html
- https://github.com/Lern0n/Lernon-POC/blob/main/wpoc/CrushFTP/CrushFTP%E8%BA%AB%E4%BB%BD%E9%AA%8C%E8%AF%81%E7%BB%95%E8%BF%87(CVE-2025-2825).md
- https://cloud.tencent.com/developer/article/2631200
- https://ddpoc.com/DVB-2025-9025.html
- https://cn-sec.com/archives/3901712.html
- https://www.4hou.com/posts/W1Rx
- https://projectdiscovery.io/blog/crushftp-authentication-bypass
- https://nvd.nist.gov/vuln/detail/CVE-2025-31161
- https://www.huntress.com/blog/crushftp-cve-2025-31161-auth-bypass-and-post-exploitation
- https://horizon3.ai/attack-research/attack-blogs/crushftp-authentication-bypass-indicators-of-compromise/
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/cve-2025-2825-crushftp-authentication-bypass
- https://crushftp.com/crush11wiki/Wiki.jsp?page=Update
