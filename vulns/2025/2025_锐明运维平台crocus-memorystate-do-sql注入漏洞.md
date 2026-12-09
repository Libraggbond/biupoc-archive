---
title: 锐明运维平台Crocus MemoryState.do SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 锐明运维平台
published: '2025-08-06 11:24:28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BV5d9mcF0DEzvo3PdLi4wdx1T--g1Z_TgkJpy5FGW-yJkLOgO_KSesVfcQ8VIgi20KyNJHdfbfS4PCondAiMIEfCcUGumvkePmTAdotUPRtYrA
references:
- https://www.gm7.org/archives/39429
- https://zone.ci/secarticles/wx/494787.html
- https://avd.aliyun.com/detail?id=AVD-2025-11910
- https://starmap.dbappsecurity.com.cn/info/7222
- https://vuldb.com/zh/vuln/328920
- https://cve.imfht.com/detail/CVE-2025-11910?lang=en
- https://starmap.dbappsecurity.com.cn/info/7223
---

# 锐明运维平台Crocus MemoryState.do SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BV5d9mcF0DEzvo3PdLi4wdx1T--g1Z_TgkJpy5FGW-yJkLOgO_KSesVfcQ8VIgi20KyNJHdfbfS4PCondAiMIEfCcUGumvkePmTAdotUPRtYrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：锐明运维平台
- **收录日期**：2025-08-06 11:24:28
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/39429
- https://zone.ci/secarticles/wx/494787.html
- https://avd.aliyun.com/detail?id=AVD-2025-11910
- https://starmap.dbappsecurity.com.cn/info/7222
- https://vuldb.com/zh/vuln/328920
- https://cve.imfht.com/detail/CVE-2025-11910?lang=en
- https://starmap.dbappsecurity.com.cn/info/7223
