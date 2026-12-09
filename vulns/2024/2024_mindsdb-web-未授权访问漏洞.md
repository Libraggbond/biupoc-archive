---
title: MindsDB Web 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: mindsdb
product: MindsDB
published: '2024-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EvQM8CnqWNEFBSzDeqQ1jQCkw-OjO_JpgG6O8AEZfmtcIPwfCMkcb1oxuHeZLDAFaNyjR172L2wbCb4i
references:
- https://zhuanlan.zhihu.com/p/1994848190197932648
- https://zone.ci/aliyun/ali_nonvd/248250.html
- https://www.secevery.com/toBugInfo?id=1864518782242570241
- https://avd.aliyun.com/high-risk/list?page=30
- https://nosec.org/m/index/keykind/hole.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-68472
- https://github.com/mindsdb/mindsdb/security/advisories/GHSA-qqhf-pm3j-96g7
- https://www.bluerock.io/post/cve-2025-68472-mindsdb-file-upload-path-traversal
---

# MindsDB Web 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EvQM8CnqWNEFBSzDeqQ1jQCkw-OjO_JpgG6O8AEZfmtcIPwfCMkcb1oxuHeZLDAFaNyjR172L2wbCb4i) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：MindsDB
- **收录日期**：2024-12-05
- **PoC 状态**：Not yet public

## 描述

MindsDB利用AI-table的概念将机器学习引入现有的SQL数据库。AI表将机器学习模型集成为数据库中的虚拟表，创建预测，并可以使用简单的SQL语句进行查询。若未经授权，则攻击者可构造恶意请求执行SQL语句，执行敏感操作，造成信息泄漏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/1994848190197932648
- https://zone.ci/aliyun/ali_nonvd/248250.html
- https://www.secevery.com/toBugInfo?id=1864518782242570241
- https://avd.aliyun.com/high-risk/list?page=30
- https://nosec.org/m/index/keykind/hole.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-68472
- https://github.com/mindsdb/mindsdb/security/advisories/GHSA-qqhf-pm3j-96g7
- https://www.bluerock.io/post/cve-2025-68472-mindsdb-file-upload-path-traversal
