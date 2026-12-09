---
title: Microsoft 支持诊断工具（MSDT）远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: microsoft
product: Microsoft支持诊断工具
published: '2022-06-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VTrCZt2qVo79NpnVap9kCfPkXy-qbB7zTwWvoK2UthAWuiNp9BS40EGiELgYzuq5FEGnxaJx9LWvrJhL74Up0WoVDtAxOvU_J27dSp8aBlS54aUWHTMRa8g
references:
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2022-30190
- https://www.microsoft.com/en-us/msrc/blog/2022/05/guidance-for-cve-2022-30190-microsoft-support-diagnostic-tool-vulnerability
- https://ti.qianxin.com/blog/articles/cve-2022-30190:%20microsoft-windows-wupport-diagnostic-tool%20(msdt)-remote-code-execution-vulnerability-exploit-analysis/
- https://blog.nsfocus.net/microsoft-office-msdt-cve-2022-30190/
- https://nvd.nist.gov/vuln/detail/CVE-2022-30190
- https://cloud.tencent.com/developer/article/2041978
- https://www.fortinet.com/blog/threat-research/analysis-of-follina-zero-day
- https://www.huntress.com/threat-library/vulnerabilities/cve-2022-30190
---

# Microsoft 支持诊断工具（MSDT）远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VTrCZt2qVo79NpnVap9kCfPkXy-qbB7zTwWvoK2UthAWuiNp9BS40EGiELgYzuq5FEGnxaJx9LWvrJhL74Up0WoVDtAxOvU_J27dSp8aBlS54aUWHTMRa8g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft支持诊断工具
- **收录日期**：2022-06-04
- **PoC 状态**：Not yet public

## 描述

从 Word 等调用应用程序使用 URL 协议调用 MSDT 时存在远程执行代码漏洞。成功利用此漏洞的攻击者可以使用调用应用程序的权限运行任意代码。攻击者可以安装程序、查看、更改或删除数据，或者在用户权限允许的上下文中创建新帐户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2022-30190
- https://www.microsoft.com/en-us/msrc/blog/2022/05/guidance-for-cve-2022-30190-microsoft-support-diagnostic-tool-vulnerability
- https://ti.qianxin.com/blog/articles/cve-2022-30190:%20microsoft-windows-wupport-diagnostic-tool%20(msdt)-remote-code-execution-vulnerability-exploit-analysis/
- https://blog.nsfocus.net/microsoft-office-msdt-cve-2022-30190/
- https://nvd.nist.gov/vuln/detail/CVE-2022-30190
- https://cloud.tencent.com/developer/article/2041978
- https://www.fortinet.com/blog/threat-research/analysis-of-follina-zero-day
- https://www.huntress.com/threat-library/vulnerabilities/cve-2022-30190
