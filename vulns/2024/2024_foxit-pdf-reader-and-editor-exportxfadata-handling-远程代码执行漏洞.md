---
title: Foxit PDF Reader and Editor exportXFAData Handling 远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: Reader
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l603a9O7TTAwmTojQKXMht8iEHrt5q4rnKMXUagNwfYVZ64KotMZaEZtJ-pRQeI1sHeBDDlwGdHe1hfYSXHoIc6FnQkPQ000vQiQv-f3UAAYo9LwK2fUJtgh5BvgU8VxUQMAWg
references:
- https://it.shutcm.edu.cn/2023/0529/c5772a153201/page.htm
- https://blog.nsfocus.net/foxit-pdf-readercve-2023-27363/
- https://www.secrss.com/articles/54645
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Foxit-PDF-Reader-%E5%8F%8A-Editor-%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-27363.md
- https://www.tarlogic.com/blog/cve-2023-27363-foxit-reader/
- https://www.4hou.com/posts/V25O
- https://github.com/advisories/GHSA-phwf-pmc2-5cx4
- https://www.zerodayinitiative.com/advisories/ZDI-23-491/
- https://nvd.nist.gov/vuln/detail/cve-2023-27363
---

# Foxit PDF Reader and Editor exportXFAData Handling 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l603a9O7TTAwmTojQKXMht8iEHrt5q4rnKMXUagNwfYVZ64KotMZaEZtJ-pRQeI1sHeBDDlwGdHe1hfYSXHoIc6FnQkPQ000vQiQv-f3UAAYo9LwK2fUJtgh5BvgU8VxUQMAWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Reader
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

Foxit PDF Reader and Editor中存在远程执行代码漏洞。该漏洞是由于对exportXFAData方法处理不当造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://it.shutcm.edu.cn/2023/0529/c5772a153201/page.htm
- https://blog.nsfocus.net/foxit-pdf-readercve-2023-27363/
- https://www.secrss.com/articles/54645
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Foxit-PDF-Reader-%E5%8F%8A-Editor-%E4%BB%BB%E6%84%8F%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-27363.md
- https://www.tarlogic.com/blog/cve-2023-27363-foxit-reader/
- https://www.4hou.com/posts/V25O
- https://github.com/advisories/GHSA-phwf-pmc2-5cx4
- https://www.zerodayinitiative.com/advisories/ZDI-23-491/
- https://nvd.nist.gov/vuln/detail/cve-2023-27363
