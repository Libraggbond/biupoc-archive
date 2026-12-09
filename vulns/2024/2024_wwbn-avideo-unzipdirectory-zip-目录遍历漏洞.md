---
title: WWBN AVideo unzipDirectory ZIP 目录遍历漏洞
cve: ''
severity: 高危
type: Dir-traversal
vendor: ''
product: WWBN
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uG6qZJiuUqxn80oGTM2Nfm_-QihbjoZ07v5cvPgjcKeKEgRVNt0m-_q60eIJgx8_vbiQswHALO4UDl1nCHP-l8t2EfjVHrjVh0w
references:
- https://github.com/advisories/GHSA-hf7w-vjx3-6xj6
- https://www.talosintelligence.com/vulnerability_reports/TALOS-2022-1547
- https://security.snyk.io/vuln/SNYK-PHP-WWBNAVIDEO-15990146
- https://advisories.checkpoint.com/defense/advisories/public/2024/cpai-2022-1582.html
- https://security.snyk.io/vuln/SNYK-PHP-WWBNAVIDEO-15758933
---

# WWBN AVideo unzipDirectory ZIP 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uG6qZJiuUqxn80oGTM2Nfm_-QihbjoZ07v5cvPgjcKeKEgRVNt0m-_q60eIJgx8_vbiQswHALO4UDl1nCHP-l8t2EfjVHrjVh0w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dir-traversal
- **影响产品**：WWBN
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

WWBN AVideo中存在目录遍历漏洞。该漏洞是由于在unzipDirectory函数中提取zip文件时输入验证不正确造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/advisories/GHSA-hf7w-vjx3-6xj6
- https://www.talosintelligence.com/vulnerability_reports/TALOS-2022-1547
- https://security.snyk.io/vuln/SNYK-PHP-WWBNAVIDEO-15990146
- https://advisories.checkpoint.com/defense/advisories/public/2024/cpai-2022-1582.html
- https://security.snyk.io/vuln/SNYK-PHP-WWBNAVIDEO-15758933
