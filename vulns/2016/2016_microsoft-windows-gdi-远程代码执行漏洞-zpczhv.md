---
title: Microsoft Windows GDI 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2016-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zpczhVeElkiNKeqAvBxyXnpQP0CVR6NNI1PxU0bTYXKTx55JmT5ciC8DuYGwvb6z71ktUwJHljiZtECe0pD9ZyoS_WN1lqVnAA
references:
- https://support.microsoft.com/zh-cn/topic/kb954593-ms08-052-gdi-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-cb4ab714-40ce-e940-1797-582c99cdc2cd
- https://support.microsoft.com/en-us/topic/kb954593-ms08-052-vulnerabilities-in-gdi-could-allow-remote-code-execution-cb4ab714-40ce-e940-1797-582c99cdc2cd
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://nvd.nist.gov/vuln/detail/CVE-2025-53766
- https://www.infosecurity-magazine.com/news/gdi-flaws-enable-rce-windows/
- https://support.microsoft.com/en-us/topic/ms07-017-vulnerability-in-gdi-could-allow-remote-code-execution-1ad49ac7-6576-cd1f-9f60-b415ca066bb2
- https://www.tenable.com/plugins/nessus/42118
- https://threatprotect.qualys.com/2020/04/28/remote-code-execution-vulnerability-in-gdicve-2020-0883/
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-53766
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2018-8397/
---

# Microsoft Windows GDI 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zpczhVeElkiNKeqAvBxyXnpQP0CVR6NNI1PxU0bTYXKTx55JmT5ciC8DuYGwvb6z71ktUwJHljiZtECe0pD9ZyoS_WN1lqVnAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2016-10-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Graphics Device Interface（GDI）是其中的一个图形设备接口组件。 Microsoft Windows中的GDI组件存在远程代码执行漏洞，该漏洞源于程序没有正确处理内存中的对象。远程攻击者可借助特制的网站利用漏洞控制受影响的系统。以下产品和版本受到影响：Microsoft Windows Vista SP2，Windows Server 2008 SP2和R2 SP1，Windows 7 SP1，Windows 8.1，Windows Server 2012 Gold和R2，Windows RT 8.1，Windows 10 Gold，1511，1607。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/kb954593-ms08-052-gdi-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-cb4ab714-40ce-e940-1797-582c99cdc2cd
- https://support.microsoft.com/en-us/topic/kb954593-ms08-052-vulnerabilities-in-gdi-could-allow-remote-code-execution-cb4ab714-40ce-e940-1797-582c99cdc2cd
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://nvd.nist.gov/vuln/detail/CVE-2025-53766
- https://www.infosecurity-magazine.com/news/gdi-flaws-enable-rce-windows/
- https://support.microsoft.com/en-us/topic/ms07-017-vulnerability-in-gdi-could-allow-remote-code-execution-1ad49ac7-6576-cd1f-9f60-b415ca066bb2
- https://www.tenable.com/plugins/nessus/42118
- https://threatprotect.qualys.com/2020/04/28/remote-code-execution-vulnerability-in-gdicve-2020-0883/
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-53766
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2018-8397/
