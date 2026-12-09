---
title: Microsoft Windows 代码注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yE3_TZwqiep-bUcx2L6YZn2R1MkgagWFIh8ihzkMuwbIMyEcgJly7jk4jPBVSgq3B_RmTiglaRvHy9JjlRdV
references:
- https://ti.qianxin.com/blog/articles/cve-2022-30190:%20microsoft-windows-wupport-diagnostic-tool%20(msdt)-remote-code-execution-vulnerability-exploit-analysis/
- https://net.njau.edu.cn/info/1039/4105.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-12559
- https://www.anquanke.com/post/id/273944
- https://www.ahjzu.edu.cn/xwzx/2020/1110/c8993a152970/page.htm
- https://stack.chaitin.com/vuldb/detail/797d2da9-2de6-4f8b-8b9f-a7b9da0819cb
- https://cve.imfht.com/detail/CVE-2021-33777
- https://www.gm7.org/archives/42412
- https://cve.imfht.com/detail/CVE-2021-33752
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-59750
- https://nvd.nist.gov/vuln/detail/CVE-2014-6352
- https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/
---

# Microsoft Windows 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yE3_TZwqiep-bUcx2L6YZn2R1MkgagWFIh8ihzkMuwbIMyEcgJly7jk4jPBVSgq3B_RmTiglaRvHy9JjlRdV) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司的一套个人设备使用的操作系统。 Microsoft Windows Search Component存在代码注入漏洞。攻击者利用该漏洞可以提升权限。以下产品和版本受到影响：Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows 10 Version 21H2 for 32-bit Systems,Windows 10 Version 21H2 for ARM64-based Systems,Windows 10 Version 21H2 for x64-based Systems,Windows 11 Version 22H2 for ARM64-based Systems,Windows 11 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for x64-based Systems,Windows 10 Version 22H2 for ARM64-based Systems,Windows 10 Version 22H2 for 32-bit Systems,Windows Server 2025 (Server Core installation),Windows 11 Version 23H2 for ARM64-based Systems,Windows 11 Version 23H2 for x64-based Systems,Windows Server 2022, 23H2 Edition (Server Core installation),Windows 11 Version 24H2 for ARM64-based Systems,Windows 11 Version 24H2 for x64-based Systems,Windows Server 2025,Windows 10 Version 1809 for 32-bit Systems,Windows 10 Version 1809 for x64-based Systems。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ti.qianxin.com/blog/articles/cve-2022-30190:%20microsoft-windows-wupport-diagnostic-tool%20(msdt)-remote-code-execution-vulnerability-exploit-analysis/
- https://net.njau.edu.cn/info/1039/4105.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-12559
- https://www.anquanke.com/post/id/273944
- https://www.ahjzu.edu.cn/xwzx/2020/1110/c8993a152970/page.htm
- https://stack.chaitin.com/vuldb/detail/797d2da9-2de6-4f8b-8b9f-a7b9da0819cb
- https://cve.imfht.com/detail/CVE-2021-33777
- https://www.gm7.org/archives/42412
- https://cve.imfht.com/detail/CVE-2021-33752
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-59750
- https://nvd.nist.gov/vuln/detail/CVE-2014-6352
- https://www.microsoft.com/en-us/security/blog/2025/02/06/code-injection-attacks-using-publicly-disclosed-asp-net-machine-keys/
