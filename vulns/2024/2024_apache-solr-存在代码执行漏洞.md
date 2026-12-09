---
title: Apache Solr 存在代码执行漏洞
cve: ''
severity: 高危
type: 代码执行
vendor: apache
product: Apache Solr
published: '2024-02-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Z3F8rWc2WupyRUpCWFng6ZOtnuc3GkYreZ5x8w16kRVqqDv3GlEqr4Mcp2tCRXMcqyaHi2vosevtFayCSBLD
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=10503
---

# Apache Solr 存在代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z3F8rWc2WupyRUpCWFng6ZOtnuc3GkYreZ5x8w16kRVqqDv3GlEqr4Mcp2tCRXMcqyaHi2vosevtFayCSBLD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：代码执行
- **影响产品**：Apache Solr
- **收录日期**：2024-02-23
- **PoC 状态**：Not yet public

## 描述

Apache Solr是美国阿帕奇（Apache）基金会的一款基于Lucene（一款全文搜索引擎）的搜索服务器。该产品支持层面搜索、垂直搜索、高亮显示搜索结果等。Apache Solr 6.0.0版本至8.11.2版本、9.0.0版本至9.4.1之前版本存在代码问题漏洞，该漏洞源于对动态管理代码资源的控制不当，无限制上传具有危险类型的文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=10503
