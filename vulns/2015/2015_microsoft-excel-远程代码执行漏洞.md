---
title: Microsoft Excel 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Excel
published: '2015-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wuCxzCgzAcCEvR7TClCwA2gIFC48TLWZsVHkY4O5g-sviKl3OpGTCJoZC2qhzg5stkt34v8hXP2VoqHWf-4ZtM8HYg
references:
- https://www.h3c.com/cn/d_201807/1092981_30003_0.htm
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=170
- https://www.secrss.com/articles/3332
- https://www.gsdzj.gov.cn/info/1033/12224.htm
- https://avd.aliyun.com/detail?id=AVD-2022-29109
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39511
- https://nvd.nist.gov/vuln/detail/cve-2019-1111
- https://www.sentinelone.com/vulnerability-database/cve-2022-21841/
- https://blog.talosintelligence.com/two-remote-code-execution-vulnerabilities-disclosed-in-microsoft-excel/
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-62201
- https://www.exploit-db.com/exploits/52343
- https://ikhaleelkhan.medium.com/microsoft-excel-ltsc-2024-vulnerability-leads-to-remote-code-execution-rce-what-you-need-to-4f3271964aed
---

# Microsoft Excel 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wuCxzCgzAcCEvR7TClCwA2gIFC48TLWZsVHkY4O5g-sviKl3OpGTCJoZC2qhzg5stkt34v8hXP2VoqHWf-4ZtM8HYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Excel
- **收录日期**：2015-02-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Excel是美国微软（Microsoft）公司Office套件中的一款电子表格处理软件。 由于Microsoft Excel在分析经特殊设计的Office文件时没有正确处理内存对象，导致Excel中存在一个远程代码执行漏洞。此漏洞可能会允许攻击者执行任意代码，从而损坏系统内存。以下产品和版本受到影响：Microsoft Excel 2007 SP3；Excel 2010 SP2；Excel 2013 Gold，SP1，RT；Excel Viewer；Office 2010 SP2；Office Compatibility Pack SP3。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.h3c.com/cn/d_201807/1092981_30003_0.htm
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=170
- https://www.secrss.com/articles/3332
- https://www.gsdzj.gov.cn/info/1033/12224.htm
- https://avd.aliyun.com/detail?id=AVD-2022-29109
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-39511
- https://nvd.nist.gov/vuln/detail/cve-2019-1111
- https://www.sentinelone.com/vulnerability-database/cve-2022-21841/
- https://blog.talosintelligence.com/two-remote-code-execution-vulnerabilities-disclosed-in-microsoft-excel/
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-62201
- https://www.exploit-db.com/exploits/52343
- https://ikhaleelkhan.medium.com/microsoft-excel-ltsc-2024-vulnerability-leads-to-remote-code-execution-rce-what-you-need-to-4f3271964aed
