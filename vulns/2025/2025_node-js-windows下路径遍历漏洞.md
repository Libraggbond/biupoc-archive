---
title: Node.js Windows下路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: nodejs
product: Node.js
published: '2025-07-18 17:16:00'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Swrcb6S2j9n_UuHDzXh6Sav7KyZNe4byenv5F_Njv50zBdkDs2nVXJIYvqoEYPFCD4csu4sRfZkNON2puw
references:
- https://cloud.tencent.com/developer/article/2570577
- https://www.cnblogs.com/sexintercourse/p/19081952
- https://cloud.tencent.com/developer/article/2626683
- https://zeropath.com/blog/cve-2025-27210-nodejs-path-traversal-windows
- https://avd.aliyun.com/detail?id=AVD-2025-23084
- https://www.sohu.com/a/914548453_121124359
- https://security.snyk.io/vuln/SNYK-UPSTREAM-NODE-8651420
- https://www.sentinelone.com/vulnerability-database/cve-2025-27210/
- https://hackerone.com/reports/2307225
- https://vuldb.com/?id.293220
---

# Node.js Windows下路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Swrcb6S2j9n_UuHDzXh6Sav7KyZNe4byenv5F_Njv50zBdkDs2nVXJIYvqoEYPFCD4csu4sRfZkNON2puw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Node.js
- **收录日期**：2025-07-18 17:16:00
- **PoC 状态**：Not yet public

## 描述

Node.js是Node.js开源的一个开源、跨平台的 JavaScript 运行时环境。 Node.js存在安全漏洞，该漏洞源于在攻击者发送恶意 URL 的情况下，系统可能无法正确处理设备名称，导致路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2570577
- https://www.cnblogs.com/sexintercourse/p/19081952
- https://cloud.tencent.com/developer/article/2626683
- https://zeropath.com/blog/cve-2025-27210-nodejs-path-traversal-windows
- https://avd.aliyun.com/detail?id=AVD-2025-23084
- https://www.sohu.com/a/914548453_121124359
- https://security.snyk.io/vuln/SNYK-UPSTREAM-NODE-8651420
- https://www.sentinelone.com/vulnerability-database/cve-2025-27210/
- https://hackerone.com/reports/2307225
- https://vuldb.com/?id.293220
