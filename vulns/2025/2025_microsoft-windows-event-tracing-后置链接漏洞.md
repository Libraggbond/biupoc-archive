---
title: Microsoft Windows Event Tracing 后置链接漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: microsoft
product: Windows
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LoZCyP6sXmvzgVcMMDeukJuDoLEz1gnOry_D_J3MXK6UbES3a7vYrKDr5YlB8lM4A2sV6emr4sepw0rrMF0FZlcr92Z6rkIg9oZjesc
references:
- https://www.secrss.com/articles/74759?app=1
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-21274
- https://www.hljp.edu.cn/xdjyzx/info/1057/1954.htm
- https://www.sentinelone.com/vulnerability-database/cve-2021-26425/
- https://nvd.nist.gov/vuln/detail/cve-2021-24102
- https://www.secrss.com/articles/67033?app=1
- https://cloud.yovole.com/2402.html
---

# Microsoft Windows Event Tracing 后置链接漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LoZCyP6sXmvzgVcMMDeukJuDoLEz1gnOry_D_J3MXK6UbES3a7vYrKDr5YlB8lM4A2sV6emr4sepw0rrMF0FZlcr92Z6rkIg9oZjesc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Windows
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows Event Tracing是美国微软（Microsoft）公司的一个应用软件。 提供了一种机制来跟踪和记录由用户模式应用程序和内核模式驱动程序引发的事件。 Microsoft Windows Event Tracing存在后置链接漏洞。攻击者利用该漏洞导致系统拒绝服务。以下产品和版本受到影响：Windows Server 2016 (Server Core installation),Windows Server 2012 R2,Windows Server 2012 R2 (Server Core installation),Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 1809 for x64-based Systems,Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025,Windows 10 for 32-bit Systems,Windows 10 for x64-based Systems,Windows 10 Version 1607 for 32-bit Systems,Windows 10 Version 1607 for x64-based Systems,Windows Server 2016。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/74759?app=1
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-21274
- https://www.hljp.edu.cn/xdjyzx/info/1057/1954.htm
- https://www.sentinelone.com/vulnerability-database/cve-2021-26425/
- https://nvd.nist.gov/vuln/detail/cve-2021-24102
- https://www.secrss.com/articles/67033?app=1
- https://cloud.yovole.com/2402.html
