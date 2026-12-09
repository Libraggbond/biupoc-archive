---
title: phpMyFAQ /api/captcha SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: phpmyfaq
product: phpMyFAQ
published: '2026-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8T9XLEuWZmVcxDrNy79LohmcKvKZxi7Db1gApQ1rxY7M-qVKMVPC-aEUq3v6Fqm1gPbkK4ZNMqZkA0yyE10x
references:
- https://www.phpmyfaq.de/security/advisory-2026-04-28
- https://advisories.gitlab.com/composer/phpmyfaq/phpmyfaq/GHSA-289f-fq7w-6q2w/
- https://osv.dev/vulnerability/GHSA-289f-fq7w-6q2w
- https://github.com/advisories/GHSA-289f-fq7w-6q2w
- https://security.snyk.io/vuln/SNYK-PHP-THORSTENPHPMYFAQ-16624461
- https://feed.craftedsignal.io/briefs/2024-01-phpmyfaq-sql-injection/
- https://research.averlon.ai/vulnerability-intelligence/cve/GHSA-289f-fq7w-6q2w
- https://security.snyk.io/vuln/SNYK-PHP-PHPMYFAQPHPMYFAQ-16624460
- https://www.endorlabs.com/vulnerability/ghsa-289f-fq7w-6q2w
---

# phpMyFAQ /api/captcha SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8T9XLEuWZmVcxDrNy79LohmcKvKZxi7Db1gApQ1rxY7M-qVKMVPC-aEUq3v6Fqm1gPbkK4ZNMqZkA0yyE10x) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：phpMyFAQ
- **收录日期**：2026-05-15
- **PoC 状态**：Not yet public

## 描述

phpMyFAQ是一款开源的FAQ（常见问题解答）管理系统，基于PHP开发，提供多语言支持、分类管理、搜索功能、用户权限管理等特性，广泛应用于企业知识库、技术支持、在线帮助中心等场景。phpMyFAQ支持多种数据库（MySQL、PostgreSQL、SQLite等），提供灵活的模板系统和丰富的插件生态。phpMyFAQ的 /api/captcha 接口存在SQL注入漏洞，攻击者可通过User-Agent请求头注入恶意的SQL语句，利用UPDATEXML函数进行基于错误的SQL注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.phpmyfaq.de/security/advisory-2026-04-28
- https://advisories.gitlab.com/composer/phpmyfaq/phpmyfaq/GHSA-289f-fq7w-6q2w/
- https://osv.dev/vulnerability/GHSA-289f-fq7w-6q2w
- https://github.com/advisories/GHSA-289f-fq7w-6q2w
- https://security.snyk.io/vuln/SNYK-PHP-THORSTENPHPMYFAQ-16624461
- https://feed.craftedsignal.io/briefs/2024-01-phpmyfaq-sql-injection/
- https://research.averlon.ai/vulnerability-intelligence/cve/GHSA-289f-fq7w-6q2w
- https://security.snyk.io/vuln/SNYK-PHP-PHPMYFAQPHPMYFAQ-16624460
- https://www.endorlabs.com/vulnerability/ghsa-289f-fq7w-6q2w
