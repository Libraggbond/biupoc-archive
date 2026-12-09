---
title: SuiteCRM delegate SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SuiteCRM
published: '2024-09-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CQNKos7ppwYkUran2bj1fOpzCmSuyY_L6BjRvOQdhQx6-UVIRKJYIZWjyt3WizWpbIO0J3Vjlwq48g
references:
- https://avd.aliyun.com/detail?id=AVD-2024-36412
- https://zone.ci/aliyun/ali_highrisk/374467.html
- https://www.sonicwall.com/blog/critical-sql-injection-vulnerability-in-suitecrm-cve-2024-36412
- https://www.sentinelone.com/vulnerability-database/cve-2026-33288/
- https://www.tenablecloud.cn/plugins/was/114462
- https://avd.aliyun.com/product?prod=suitecrm&page=-3
- https://nvd.nist.gov/vuln/detail/CVE-2024-49773
- https://github.com/SuiteCRM/SuiteCRM/security/advisories/GHSA-7g39-m4fg-vrq7
- https://github.com/salesagility/SuiteCRM/security/advisories/GHSA-xjx2-38hv-5hh8
---

# SuiteCRM delegate SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CQNKos7ppwYkUran2bj1fOpzCmSuyY_L6BjRvOQdhQx6-UVIRKJYIZWjyt3WizWpbIO0J3Vjlwq48g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SuiteCRM
- **收录日期**：2024-09-10
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-36412
- https://zone.ci/aliyun/ali_highrisk/374467.html
- https://www.sonicwall.com/blog/critical-sql-injection-vulnerability-in-suitecrm-cve-2024-36412
- https://www.sentinelone.com/vulnerability-database/cve-2026-33288/
- https://www.tenablecloud.cn/plugins/was/114462
- https://avd.aliyun.com/product?prod=suitecrm&page=-3
- https://nvd.nist.gov/vuln/detail/CVE-2024-49773
- https://github.com/SuiteCRM/SuiteCRM/security/advisories/GHSA-7g39-m4fg-vrq7
- https://github.com/salesagility/SuiteCRM/security/advisories/GHSA-xjx2-38hv-5hh8
