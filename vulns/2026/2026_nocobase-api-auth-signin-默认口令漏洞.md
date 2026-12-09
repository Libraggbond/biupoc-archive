---
title: NocoBase /api/auth:signIn 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: nocobase
product: NocoBase
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0jHgc23c3I767OwoDN-UoS3SaWrQK7VAEq88f7e-IBPZ6ELeX5T-ymvT2BbjP6PfJ8l_2DJyI7s42lR6wnaLSb89r3fNfSE
references:
- https://pentest-tools.com/vulnerabilities-exploits/nocobase-default-login_27061
- https://s4e.io/tools/nocobase-default-login-detection-scanner
- https://forum.nocobase.com/t/topic/6281
- https://docs.nocobase.com/security/guide
- https://github.com/advisories/GHSA-mv7p-34fv-4874
- https://advisories.gitlab.com/pkg/npm/@nocobase/auth/CVE-2025-13877/
- https://www.exploit-db.com/exploits/52552
- https://forum.nocobase.com/t/nocobase-security-recommendations-and-best-practices-suspicious-activity/8704
---

# NocoBase /api/auth:signIn 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0jHgc23c3I767OwoDN-UoS3SaWrQK7VAEq88f7e-IBPZ6ELeX5T-ymvT2BbjP6PfJ8l_2DJyI7s42lR6wnaLSb89r3fNfSE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：NocoBase
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

NocoBase 是一个极易扩展的开源无代码开发平台。该平台存在默认管理账户admin@nocobase.com/admin123。攻击者可通过默认口令漏洞控制整个平台，使用超级管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/nocobase-default-login_27061
- https://s4e.io/tools/nocobase-default-login-detection-scanner
- https://forum.nocobase.com/t/topic/6281
- https://docs.nocobase.com/security/guide
- https://github.com/advisories/GHSA-mv7p-34fv-4874
- https://advisories.gitlab.com/pkg/npm/@nocobase/auth/CVE-2025-13877/
- https://www.exploit-db.com/exploits/52552
- https://forum.nocobase.com/t/nocobase-security-recommendations-and-best-practices-suspicious-activity/8704
