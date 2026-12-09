---
title: 禅道项目管理系统 /zentao/user-login.html SQL 注入漏洞（CNVD-2022-42853）
cve: ''
severity: 严重
type: SQL注入,两高一弱
vendor: 禅道
product: 禅道项目管理系统
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9Xf8gKiHJoMBZ0U_NYB9acQ15VyqdGP6arHf5QSEs8F3aGJ__IRj9Wh8HYoW4f_DMV13azOOsuE44wi_nTVW3WUKkDNx6fHko7a0FDNjDzRZzbnizJixuJqkBHB1_bHGxx-gwfYUKMC9mbTLO7uARNQ
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%A6%85%E9%81%93-v16.5-%E5%89%8D%E5%8F%B0-SQL-%E6%B3%A8%E5%85%A5-CNVD-2022-42853.md
- https://www.cnblogs.com/mr-ryan/p/17769620.html
- https://cloud.tencent.com/developer/article/2203163
- https://www.cnblogs.com/spmonkey/p/16611303.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cnvd/2022/CNVD-2022-42853.yaml
- https://www.vulncheck.com/advisories/zentao-biz-max-and-open-source-edition-sqli-via-user-login
- https://nvd.nist.gov/vuln/detail/CVE-2022-4984
- https://github.com/ce-automne/CNVD-2022-42853
- https://www.cnblogs.com/XuyeZi/p/16552842.html
- https://www.zentao.net/download/zentaopms16.5.beta1-80598.html
- https://s4e.io/tools/zentao-cms-sql-injection-cnvd-2022-42853
- https://github.com/z92g/ZentaoSqli/blob/master/CNVD-2022-42853.go
---

# 禅道项目管理系统 /zentao/user-login.html SQL 注入漏洞（CNVD-2022-42853）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9Xf8gKiHJoMBZ0U_NYB9acQ15VyqdGP6arHf5QSEs8F3aGJ__IRj9Wh8HYoW4f_DMV13azOOsuE44wi_nTVW3WUKkDNx6fHko7a0FDNjDzRZzbnizJixuJqkBHB1_bHGxx-gwfYUKMC9mbTLO7uARNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：禅道项目管理系统
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

禅道项目管理系统是一款开源的项目管理工具。该漏洞存在于 account 参数中，攻击者可以通过构造恶意的 SQL 查询语句，利用该漏洞获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%A6%85%E9%81%93-v16.5-%E5%89%8D%E5%8F%B0-SQL-%E6%B3%A8%E5%85%A5-CNVD-2022-42853.md
- https://www.cnblogs.com/mr-ryan/p/17769620.html
- https://cloud.tencent.com/developer/article/2203163
- https://www.cnblogs.com/spmonkey/p/16611303.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cnvd/2022/CNVD-2022-42853.yaml
- https://www.vulncheck.com/advisories/zentao-biz-max-and-open-source-edition-sqli-via-user-login
- https://nvd.nist.gov/vuln/detail/CVE-2022-4984
- https://github.com/ce-automne/CNVD-2022-42853
- https://www.cnblogs.com/XuyeZi/p/16552842.html
- https://www.zentao.net/download/zentaopms16.5.beta1-80598.html
- https://s4e.io/tools/zentao-cms-sql-injection-cnvd-2022-42853
- https://github.com/z92g/ZentaoSqli/blob/master/CNVD-2022-42853.go
