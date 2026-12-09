---
title: Gitea用户信息泄露
cve: ''
severity: 低危
type: 信息泄漏
vendor: gitea
product: Gitea
published: '2026-05-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QjIo7CxcAD9BJgIfyIwzJHZ-AWoyTAENXr1s_KiXbvUoVnbXmN7XLBFAGkBPmYU9gnQ
references:
- https://avd.aliyun.com/detail?id=AVD-02021-0134
- https://www.sentinelone.com/vulnerability-database/cve-2026-0798/
- https://www.sentinelone.com/vulnerability-database/cve-2026-20800/
- https://github.com/go-gitea/gitea/issues/37435
- https://nvd.nist.gov/vuln/detail/CVE-2026-20800
- https://github.com/go-gitea/gitea/security/advisories/GHSA-g54m-9f6g-wj7q
- https://about.gitea.com/security
- https://github.com/go-gitea/gitea/issues/4417
- https://zhuanlan.zhihu.com/p/486410391
- https://blog.nsfocus.net/gitea-1-4-0-rce/
---

# Gitea用户信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QjIo7CxcAD9BJgIfyIwzJHZ-AWoyTAENXr1s_KiXbvUoVnbXmN7XLBFAGkBPmYU9gnQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：Gitea
- **收录日期**：2026-05-19
- **PoC 状态**：Not yet public

## 描述

Gitea用户信息泄露，在未授权时攻击者可以获取用户名信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-02021-0134
- https://www.sentinelone.com/vulnerability-database/cve-2026-0798/
- https://www.sentinelone.com/vulnerability-database/cve-2026-20800/
- https://github.com/go-gitea/gitea/issues/37435
- https://nvd.nist.gov/vuln/detail/CVE-2026-20800
- https://github.com/go-gitea/gitea/security/advisories/GHSA-g54m-9f6g-wj7q
- https://about.gitea.com/security
- https://github.com/go-gitea/gitea/issues/4417
- https://zhuanlan.zhihu.com/p/486410391
- https://blog.nsfocus.net/gitea-1-4-0-rce/
