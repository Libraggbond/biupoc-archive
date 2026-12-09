---
title: 智慧芽-知识产权信息管理系统 /innoe-passport/sso/get_token_by_account 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: 智慧芽
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZPVl01zlEsP42IJyS4py28sh96pIWmA9lsDbSHL4SeB91xDDonNff1Pq0pXoEutf043mx7SVI4JzaMGF_krdAv1Nutsse6FU5XfaQ2dEH7VW-3ozV_zw3wHSD6DUzw9yqcLIxn_7bOnrqWHBUu99tUB_WfYC-YfMt6e5mvVD_6tWxg
references:
- https://www.gm7.org/archives/77851
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0165405
---

# 智慧芽-知识产权信息管理系统 /innoe-passport/sso/get_token_by_account 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZPVl01zlEsP42IJyS4py28sh96pIWmA9lsDbSHL4SeB91xDDonNff1Pq0pXoEutf043mx7SVI4JzaMGF_krdAv1Nutsse6FU5XfaQ2dEH7VW-3ozV_zw3wHSD6DUzw9yqcLIxn_7bOnrqWHBUu99tUB_WfYC-YfMt6e5mvVD_6tWxg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：智慧芽
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

智慧芽-知识产权信息管理系统是一款用于管理知识产权信息的系统。该系统的 /innoe-passport/sso/get_token_by_account 接口存在未授权访问漏洞，攻击者可以通过直接访问该接口并指定account参数，无需任何认证即可获取用户的token，可能导致系统被未授权访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/77851
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0165405
