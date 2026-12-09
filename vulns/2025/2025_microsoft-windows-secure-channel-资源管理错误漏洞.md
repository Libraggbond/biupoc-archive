---
title: Microsoft Windows Secure Channel 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: microsoft
product: Windows
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xhVEHvl8B2t8k2fqc8S70uJbLWaI_pjrRphSDGau5NYrWb8PH6NscQWo0WX2S7UtC36u8dBTfXRwle6I8u2rjj42VI4ijm93QuD_3p2KkZOi0KIL
references:
- https://www.secrss.com/articles/77496
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-26649
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-27492
- https://www.cnvd.org.cn/patchInfo/show/353206
- https://nic.gxmzu.edu.cn/info/1548/66792.htm
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/secure-channel-problems-detected
- https://www.hvust.edu.cn/news/newsDetail/18388
- https://www.secrss.com/articles/66173
---

# Microsoft Windows Secure Channel 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xhVEHvl8B2t8k2fqc8S70uJbLWaI_pjrRphSDGau5NYrWb8PH6NscQWo0WX2S7UtC36u8dBTfXRwle6I8u2rjj42VI4ijm93QuD_3p2KkZOi0KIL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Windows
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows Secure Channel是美国微软（Microsoft）公司的一种安全支持提供程序 (SSP)，包含一组安全协议，可通过加密提供身份验证和安全、私密的通信。 Microsoft Windows Secure Channel存在资源管理错误漏洞。攻击者利用该漏洞可以提升权限。以下产品和版本受到影响：Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/77496
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-26649
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-27492
- https://www.cnvd.org.cn/patchInfo/show/353206
- https://nic.gxmzu.edu.cn/info/1548/66792.htm
- https://learn.microsoft.com/en-us/troubleshoot/windows-server/windows-security/secure-channel-problems-detected
- https://www.hvust.edu.cn/news/newsDetail/18388
- https://www.secrss.com/articles/66173
