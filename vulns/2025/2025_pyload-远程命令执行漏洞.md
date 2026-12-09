---
title: pyLoad 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: pyload
product: pyLoad
published: '2025-08-05 17:37:17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z4LaJXYXBqYp3oXcnYQExvPtUWWvumnHtdOgQojNY0Egiw2OId1nL2yvKFU7mM8vFTmeBN5aJdtjRQ
references:
- https://github.com/adysec/POC/blob/main/wpoc/pyLoad/pyLoad%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xhscxj/article/details/128969202
- https://www.cnblogs.com/alfrodull/p/17479254.html
- https://avd.aliyun.com/detail?id=AVD-2024-47821
- https://www.secrss.com/articles/51393
- https://blog.csdn.net/weixin_43567873/article/details/137345696
- https://www.h3c.com/cn/d_202302/1782215_30003_0.htm
- https://github.com/pyload/pyload/security/advisories/GHSA-w7hq-f2pj-c53g
- https://www.exploit-db.com/exploits/51532
- https://nvd.nist.gov/vuln/detail/CVE-2023-0297
- https://nvd.nist.gov/vuln/detail/CVE-2024-47821
- https://nvd.nist.gov/vuln/detail/CVE-2024-39205
- https://github.com/pyload/pyload/security/advisories/GHSA-8w3f-4r8f-pf53
---

# pyLoad 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z4LaJXYXBqYp3oXcnYQExvPtUWWvumnHtdOgQojNY0Egiw2OId1nL2yvKFU7mM8vFTmeBN5aJdtjRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：pyLoad
- **收录日期**：2025-08-05 17:37:17
- **PoC 状态**：Not yet public

## 描述

命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/pyLoad/pyLoad%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xhscxj/article/details/128969202
- https://www.cnblogs.com/alfrodull/p/17479254.html
- https://avd.aliyun.com/detail?id=AVD-2024-47821
- https://www.secrss.com/articles/51393
- https://blog.csdn.net/weixin_43567873/article/details/137345696
- https://www.h3c.com/cn/d_202302/1782215_30003_0.htm
- https://github.com/pyload/pyload/security/advisories/GHSA-w7hq-f2pj-c53g
- https://www.exploit-db.com/exploits/51532
- https://nvd.nist.gov/vuln/detail/CVE-2023-0297
- https://nvd.nist.gov/vuln/detail/CVE-2024-47821
- https://nvd.nist.gov/vuln/detail/CVE-2024-39205
- https://github.com/pyload/pyload/security/advisories/GHSA-8w3f-4r8f-pf53
