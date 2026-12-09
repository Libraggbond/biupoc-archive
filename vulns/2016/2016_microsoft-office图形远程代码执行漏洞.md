---
title: Microsoft Office图形远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Microsoft Office
published: '2016-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9QfW0V37BkBac_2AZK8_RS9WOVNUk0nLqtnexv_uRXnTCsudJ_7QLZfiz2FJW7FLKop5CJ87e_BIk5X6KZWQ-TqMbNw9-RMtGg
references:
- https://support.microsoft.com/zh-cn/topic/ms10-105-microsoft-office-%E5%9B%BE%E5%BD%A2%E7%AD%9B%E9%80%89%E5%99%A8%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-9ae8a4c9-0b37-eb8d-a1b6-0b02336d8283
- https://support.microsoft.com/zh-cn/topic/ms15-035-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://support.microsoft.com/en-us/topic/ms10-105-vulnerability-in-microsoft-office-graphics-filters-could-allow-remote-code-execution-9ae8a4c9-0b37-eb8d-a1b6-0b02336d8283
- https://www.h3c.com/cn/d_201012/705895_30003_0.htm
- https://www.tenablecloud.cn/plugins/nessus/85877
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://cloud.tencent.com/developer/article/2592966
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://www.tecsecurity.io/advisories/cve-2022-38049/
---

# Microsoft Office图形远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9QfW0V37BkBac_2AZK8_RS9WOVNUk0nLqtnexv_uRXnTCsudJ_7QLZfiz2FJW7FLKop5CJ87e_BIk5X6KZWQ-TqMbNw9-RMtGg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Office
- **收录日期**：2016-05-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Office是美国微软（Microsoft）公司开发的一款办公软件套件产品。常用组件有Word、Excel、Access、Powerpoint、FrontPage等。 Microsoft Office中的Windows字体库中存在远程执行代码漏洞，该漏洞源于程序未正确地处理经特殊设计的嵌入字体。远程攻击者可利用该漏洞控制受影响系统。以下版本受到影响：Microsoft Office 2010 SP2，Word 2010 SP2，Word Automation Services on SharePoint Server 2010 SP2，Office Web Apps 2010 SP2。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/ms10-105-microsoft-office-%E5%9B%BE%E5%BD%A2%E7%AD%9B%E9%80%89%E5%99%A8%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-9ae8a4c9-0b37-eb8d-a1b6-0b02336d8283
- https://support.microsoft.com/zh-cn/topic/ms15-035-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://support.microsoft.com/en-us/topic/ms10-105-vulnerability-in-microsoft-office-graphics-filters-could-allow-remote-code-execution-9ae8a4c9-0b37-eb8d-a1b6-0b02336d8283
- https://www.h3c.com/cn/d_201012/705895_30003_0.htm
- https://www.tenablecloud.cn/plugins/nessus/85877
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://cloud.tencent.com/developer/article/2592966
- https://research.checkpoint.com/2025/drawn-to-danger-windows-graphics-vulnerabilities-lead-to-remote-code-execution-and-memory-exposure/
- https://www.tecsecurity.io/advisories/cve-2022-38049/
