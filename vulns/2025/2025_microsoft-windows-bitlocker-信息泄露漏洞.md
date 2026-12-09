---
title: Microsoft Windows BitLocker 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: microsoft
product: Windows
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F_fjiuFoPiCwBDZtmxGyT57JQVPa0ThRxInbPjeEAHZgouHuIhApfJWgHOyGWl_QC36DQwqGDMjaEOMSKMRp5eCyRD2KUllWpA
references:
- https://www.bleepingcomputer.com/news/security/windows-bitlocker-zero-day-gives-access-to-protected-drives-poc-released/
- https://www.gm7.org/archives/102669
- https://www.51cto.com/article/807194.html
- https://win11.ithome.com/archiver/827/482.htm
- https://cve.imfht.com/detail/CVE-2025-54912
- https://cve.imfht.com/detail/CVE-2025-48818
- https://www.tomshardware.com/tech-industry/cyber-security/microsoft-bitlocker-protected-drives-can-now-be-opened-with-just-some-files-on-a-usb-stick-yellowkey-zero-day-exploit-demonstrates-an-apparent-backdoor
- https://cybernews.com/security/researcher-releases-bitlocker-bypass-and-privilege-escalation-exploit/
- https://www.sentinelone.com/vulnerability-database/cve-2025-21210/
- https://techcommunity.microsoft.com/blog/microsoft-security-blog/bitunlocker-leveraging-windows-recovery-to-extract-bitlocker-secrets/4442806
- https://gbhackers.com/windows-bitlocker-0-day-vulnerability/
- https://www.hkepc.com/25744/Microsoft_BitLocker_%E9%A9%9A%E7%8F%BE%E9%9B%B6%E6%97%A5%E6%BC%8F%E6%B4%9E_%E4%B8%80%E6%94%AF_USB_%E9%9A%A8%E8%BA%AB%E7%A2%9F___%E5%8D%B3%E5%8F%AF%E7%B9%9E%E9%81%8E%E5%8A%A0%E5%AF%86%E5%AD%98%E5%8F%96%E8%B3%87%E6%96%99
- https://www.notebookcheck-cn.com/YellowKey-Windows-PC-Microsoft-BitLocker.1296502.0.html
---

# Microsoft Windows BitLocker 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F_fjiuFoPiCwBDZtmxGyT57JQVPa0ThRxInbPjeEAHZgouHuIhApfJWgHOyGWl_QC36DQwqGDMjaEOMSKMRp5eCyRD2KUllWpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Windows
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows BitLocker是美国微软（Microsoft）公司的BitLocker 确保在激活保护之前安全备份恢复密钥。 Microsoft Windows BitLocker存在信息泄露漏洞。攻击者利用该漏洞可以获取敏感信息。以下产品和版本受到影响：Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 1809 for x64-based Systems,Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025,Windows 10 for 32-bit Systems,Windows 10 for x64-based Systems,Windows 10 Version 1607 for 32-bit Systems,Windows 10 Version 1607 for x64-based Systems,Windows Server 2016,Windows Server 2016 (Server Core installation),Windows Server 2008 for 32-bit Systems Service Pack 2,Windows Server 2008 for 32-bit Systems Service Pack 2 (Server Core installation),Windows Server 2008 for x64-based Systems Service Pack 2,Windows Server 2008 for x64-based Systems Service Pack 2 (Server Core installation),Windows Server 2008 R2 for x64-based Systems Service Pack 1,Windows Server 2008 R2 for x64-based Systems Service Pack 1 (Server Core installation),Windows Server 2012,Windows Server 2012 (Server Core installation),Windows Server 2012 R2,Windows Server 2012 R2 (Server Core installation)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.bleepingcomputer.com/news/security/windows-bitlocker-zero-day-gives-access-to-protected-drives-poc-released/
- https://www.gm7.org/archives/102669
- https://www.51cto.com/article/807194.html
- https://win11.ithome.com/archiver/827/482.htm
- https://cve.imfht.com/detail/CVE-2025-54912
- https://cve.imfht.com/detail/CVE-2025-48818
- https://www.tomshardware.com/tech-industry/cyber-security/microsoft-bitlocker-protected-drives-can-now-be-opened-with-just-some-files-on-a-usb-stick-yellowkey-zero-day-exploit-demonstrates-an-apparent-backdoor
- https://cybernews.com/security/researcher-releases-bitlocker-bypass-and-privilege-escalation-exploit/
- https://www.sentinelone.com/vulnerability-database/cve-2025-21210/
- https://techcommunity.microsoft.com/blog/microsoft-security-blog/bitunlocker-leveraging-windows-recovery-to-extract-bitlocker-secrets/4442806
- https://gbhackers.com/windows-bitlocker-0-day-vulnerability/
- https://www.hkepc.com/25744/Microsoft_BitLocker_%E9%A9%9A%E7%8F%BE%E9%9B%B6%E6%97%A5%E6%BC%8F%E6%B4%9E_%E4%B8%80%E6%94%AF_USB_%E9%9A%A8%E8%BA%AB%E7%A2%9F___%E5%8D%B3%E5%8F%AF%E7%B9%9E%E9%81%8E%E5%8A%A0%E5%AF%86%E5%AD%98%E5%8F%96%E8%B3%87%E6%96%99
- https://www.notebookcheck-cn.com/YellowKey-Windows-PC-Microsoft-BitLocker.1296502.0.html
