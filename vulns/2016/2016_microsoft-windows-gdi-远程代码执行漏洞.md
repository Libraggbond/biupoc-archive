---
title: Microsoft Windows GDI+ 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: microsoft
product: Windows
published: '2016-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xnNusGxPyxl82Mui5L5XMCDV3b_RUbOJwDFE0AmLoWzXX81s6SD0r-TAnQSrGlmzAzRHauzdFuLBYdgqoiz4dYIWEqPUW30Y2BA
references:
- https://support.microsoft.com/zh-cn/topic/kb954593-ms08-052-gdi-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-cb4ab714-40ce-e940-1797-582c99cdc2cd
- https://www.h3c.com/cn/d_200910/652504_30003_0.htm
- https://www.tenablecloud.cn/plugins/nessus/67211
- https://zone.ci/aliyun/ali_nvd/99058.html
- https://support.microsoft.com/en-us/topic/kb954593-ms08-052-vulnerabilities-in-gdi-could-allow-remote-code-execution-cb4ab714-40ce-e940-1797-582c99cdc2cd
- https://support.microsoft.com/en-us/topic/kb957488-ms09-062-vulnerabilities-in-gdi-could-allow-remote-code-execution-0f38ce4e-b4d2-4d15-f826-feb99b9d68d7
- https://nvd.nist.gov/vuln/detail/CVE-2025-53766
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-53766
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-60724
---

# Microsoft Windows GDI+ 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xnNusGxPyxl82Mui5L5XMCDV3b_RUbOJwDFE0AmLoWzXX81s6SD0r-TAnQSrGlmzAzRHauzdFuLBYdgqoiz4dYIWEqPUW30Y2BA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Windows
- **收录日期**：2016-10-14
- **PoC 状态**：Not yet public

## 描述

Microsoft GDI+（Graphics Device Interface，图形设备接口）是美国微软（Microsoft）公司的Windows XP和Windows Server 2003操作系统的子系统，也是.NET框架的重要组成部分，它负责在屏幕和打印机上绘制图形图像和显示信息。 Microsoft Windows中的GDI存在远程执行代码漏洞，该漏洞源于程序没有正确处理嵌入式字体。远程攻击者可利用漏洞控制受影响的系统。以下产品和版本受到影响:Microsoft Windows Vista SP2，Windows Server 2008 SP2和R2 SP1，Windows 7 SP1，Windows 8.1，Windows Server 2012 Gold和R2，Windows RT 8.1，Windows 10 Gold，1511，1607，Office 2007 SP3，Office 2010 SP2，Word Viewer，Skype for Business 2016，Lync 2013 SP1，Lync 2010，Lync 2010 Attendee，Live Meeting 2007 Console。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/kb954593-ms08-052-gdi-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-cb4ab714-40ce-e940-1797-582c99cdc2cd
- https://www.h3c.com/cn/d_200910/652504_30003_0.htm
- https://www.tenablecloud.cn/plugins/nessus/67211
- https://zone.ci/aliyun/ali_nvd/99058.html
- https://support.microsoft.com/en-us/topic/kb954593-ms08-052-vulnerabilities-in-gdi-could-allow-remote-code-execution-cb4ab714-40ce-e940-1797-582c99cdc2cd
- https://support.microsoft.com/en-us/topic/kb957488-ms09-062-vulnerabilities-in-gdi-could-allow-remote-code-execution-0f38ce4e-b4d2-4d15-f826-feb99b9d68d7
- https://nvd.nist.gov/vuln/detail/CVE-2025-53766
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-53766
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-60724
