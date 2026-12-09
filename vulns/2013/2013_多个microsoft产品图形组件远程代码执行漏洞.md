---
title: 多个Microsoft产品图形组件远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft
published: '2013-11-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E12FUlPdTzQ4KZYQykYmAxElxmsSG8LrquVRcJF5PYHHLLjPrFm0EaiC-jMnuhCAaWBcWFNsQ3D5lKxDOwt0OmlvvKBajNTPbx1o9CE4b7OJjsau
references:
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://support.microsoft.com/zh-cn/topic/ms15-035-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://www.ksyun.com/cms/notice/139.html
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-1153
- https://msrc.microsoft.com/update-guide/en-US/vulnerability/CVE-2020-17040
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-30388
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2025-30388
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://www.zscaler.com/blogs/security-research/cve-2025-50165-critical-flaw-windows-graphics-component
- https://support.microsoft.com/en-us/topic/microsoft-security-advisory-vulnerability-in-microsoft-graphics-component-could-allow-remote-code-execution-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-097
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2017-0108/
---

# 多个Microsoft产品图形组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E12FUlPdTzQ4KZYQykYmAxElxmsSG8LrquVRcJF5PYHHLLjPrFm0EaiC-jMnuhCAaWBcWFNsQ3D5lKxDOwt0OmlvvKBajNTPbx1o9CE4b7OJjsau) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft
- **收录日期**：2013-11-06
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows、Office、Office Compatibility Pack SP3和Lync都是美国微软（Microsoft）公司的产品。Windows是一系列操作系统。Office是一款办公软件套件。Office Compatibility Pack SP3是一款Office兼容包。Lync（前称Microsoft Office Communicator）是一套企业整合沟通平台。 Microsoft Windows, Microsoft Office和Microsoft Lync所包含的图形组件(GDI+)存在远程代码执行漏洞。远程攻击者可通过构造特制的TIFF图像利用该漏洞执行任意代码。以下产品及版本受到影响：Microsoft Windows Vista SP2和Server 2008 SP2；Office 2003 SP3，2007 SP3，2010 SP1和SP2；Office Compatibility Pack SP3；Lync 2010, 2010 Attendee，2013；Basic 2013。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://support.microsoft.com/zh-cn/topic/ms15-035-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://www.ksyun.com/cms/notice/139.html
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2020-1153
- https://msrc.microsoft.com/update-guide/en-US/vulnerability/CVE-2020-17040
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-30388
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2025-30388
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://www.zscaler.com/blogs/security-research/cve-2025-50165-critical-flaw-windows-graphics-component
- https://support.microsoft.com/en-us/topic/microsoft-security-advisory-vulnerability-in-microsoft-graphics-component-could-allow-remote-code-execution-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-097
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2017-0108/
