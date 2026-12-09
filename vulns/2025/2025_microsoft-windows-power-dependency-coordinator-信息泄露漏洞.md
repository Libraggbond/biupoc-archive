---
title: Microsoft Windows Power Dependency Coordinator 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: microsoft
product: Windows
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VWJDMQo1Gdhi3MjnTLQXgGvaE1bLU5fa3AgeLsj-OfHCP3CT2xPm_KlZk9ShkmKSs39TQ4xCHxcLWQug5k14F5uAMh5hk5je9-ZKEChisgiAHZspXs7r-qy2d8Y
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-27736
- https://www.cve.org/CVERecord?id=CVE-2025-27736
- https://vulners.com/redhatcve/RH:CVE-2025-27736
- https://www.secrss.com/articles/77496
- https://cve.imfht.com/detail/CVE-2025-27736?lang=en
- https://www.rapid7.com/db/vulnerabilities/microsoft-windows-cve-2025-27736/
- https://windowsforum.com/threads/cve-2025-27736-windows-power-dependency-coordinator-vulnerability-explained.360005/
- https://zhuanlan.zhihu.com/p/1893338240599188592
---

# Microsoft Windows Power Dependency Coordinator 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VWJDMQo1Gdhi3MjnTLQXgGvaE1bLU5fa3AgeLsj-OfHCP3CT2xPm_KlZk9ShkmKSs39TQ4xCHxcLWQug5k14F5uAMh5hk5je9-ZKEChisgiAHZspXs7r-qy2d8Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Windows
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows Power Dependency Coordinator是美国微软（Microsoft）公司的Windows系统中的一个组件，负责协调电源管理相关操作。 Microsoft Windows Power Dependency Coordinator存在信息泄露漏洞。攻击者利用该漏洞可以获取敏感信息。以下产品和版本受到影响：Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 1809 for x64-based Systems,Windows 10 Version 1607 for x64-based Systems,Windows Server 2016,Windows Server 2016 (Server Core installation),Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025,Windows 10 Version 1607 for 32-bit Systems,Windows 11 Version 24H2 for ARM64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-27736
- https://www.cve.org/CVERecord?id=CVE-2025-27736
- https://vulners.com/redhatcve/RH:CVE-2025-27736
- https://www.secrss.com/articles/77496
- https://cve.imfht.com/detail/CVE-2025-27736?lang=en
- https://www.rapid7.com/db/vulnerabilities/microsoft-windows-cve-2025-27736/
- https://windowsforum.com/threads/cve-2025-27736-windows-power-dependency-coordinator-vulnerability-explained.360005/
- https://zhuanlan.zhihu.com/p/1893338240599188592
