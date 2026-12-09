---
title: Splunk 存在路径遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: splunk
product: Splunk
published: '2024-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zx9rBoFHo6edNdBPjg3abZ5vsknZsDV6R7cizelRYZOMpMOEEqcoQJjwgBJ4hAYbyXrTjve7XyrjEQ
references:
- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11646
---

# Splunk 存在路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zx9rBoFHo6edNdBPjg3abZ5vsknZsDV6R7cizelRYZOMpMOEEqcoQJjwgBJ4hAYbyXrTjve7XyrjEQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：Splunk
- **收录日期**：2024-07-06
- **PoC 状态**：Not yet public

## 描述

Splunk是美国Splunk公司的一套数据收集分析软件。该软件主要用于收集、索引和分析及其所产生的数据，包括所有IT系统和基础结构（物理、虚拟机和云）生成的数据。Splunk 存在路径遍历漏洞，攻击者利用该漏洞可以访问存储在web根文件夹之外的文件和目录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://poc.shuziguanxing.com/#/publicIssueInfo#issueId=11646
