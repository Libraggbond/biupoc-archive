---
title: Calibre cmd list 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: calibre-ebook
product: Calibre
published: '2024-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1aJWrXm5ZUWQmbob8PT2Lis_-OHwSuP1yAGvNAy-NoEzYP9153pcvRPptX0GMT-QfVN8BiHeGcq83340UPjA54ON8BY
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Calibre/Calibre%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2024-6782).md
- https://starlabs.sg/advisories/24/24-6782/
- https://s4e.io/tools/calibre-remote-code-execution-cve-2024-6782
- https://vulners.com/nuclei/NUCLEI:CVE-2024-6782
- https://mdr.skyeye.qianxin.com/forum/share/4635
- https://github.com/gh-ost00/Calibre-Vulnerability
- https://research.averlon.ai/vulnerability-intelligence/cve/CVE-2024-6782
---

# Calibre cmd list 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1aJWrXm5ZUWQmbob8PT2Lis_-OHwSuP1yAGvNAy-NoEzYP9153pcvRPptX0GMT-QfVN8BiHeGcq83340UPjA54ON8BY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Calibre
- **收录日期**：2024-08-20
- **PoC 状态**：Not yet public

## 描述

Calibre存在远程代码执行漏洞，该漏洞是由于/cmd/list接口对用户的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Calibre/Calibre%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2024-6782).md
- https://starlabs.sg/advisories/24/24-6782/
- https://s4e.io/tools/calibre-remote-code-execution-cve-2024-6782
- https://vulners.com/nuclei/NUCLEI:CVE-2024-6782
- https://mdr.skyeye.qianxin.com/forum/share/4635
- https://github.com/gh-ost00/Calibre-Vulnerability
- https://research.averlon.ai/vulnerability-intelligence/cve/CVE-2024-6782
