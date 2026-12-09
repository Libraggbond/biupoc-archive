---
title: 索贝内容管理系统 /sobey-mchEditor/mch/statistics 多个SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 索贝
product: 索贝内容管理系统
published: '2025-08-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/krLEitSna0ouexb2M-rjdmYMj33qXFa3cksbpby78CA0Hid9D4vfa99Rpv-z_-OBvnZn4llqimL2R966GGFP5_e4EXrUXEwrG7CPiaukrzjAITRc_-3nlLEqbBc0vxFCTcMenEQ97zQKsA
references:
- https://mrxn.net/jswz/sobey-statistics-wxarticleList-sqli.html
- https://ddpoc.com/DVB-2025-9937.html
- https://cn-sec.com/archives/4417927.html
- https://mrxn.net/jswz/sobey-statistics-countJztMonthsDetailArticle-sqli.html
- https://nosec.org/m/share/5906.html
- https://mrxn.net/jswz/sobey-Jzt-statistics-countJztArticleGroupByChannel2-sqli.html
---

# 索贝内容管理系统 /sobey-mchEditor/mch/statistics 多个SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/krLEitSna0ouexb2M-rjdmYMj33qXFa3cksbpby78CA0Hid9D4vfa99Rpv-z_-OBvnZn4llqimL2R966GGFP5_e4EXrUXEwrG7CPiaukrzjAITRc_-3nlLEqbBc0vxFCTcMenEQ97zQKsA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：索贝内容管理系统
- **收录日期**：2025-08-18
- **PoC 状态**：Not yet public

## 描述

索贝融媒体系统的 /sobey-mchEditor/mch/statistics接口下多个方法如wxarticleList、wxarticleTotalList、queryMultiArgListCreateNname、countWxarticleByChannel、articleList、articleListTotal、articleListId、articlePaymentList、countArticleByUser、queryArgList、countArticleBysubColumn、countArticleByBaobiaoUser、getCustomFieldByCodes均存在多个SQL注入漏洞。攻击者可通过构造恶意SQL语句注入到该接口的多个参数中，进而实现任意SQL语句执行，可能导致数据库敏感信息泄露、数据篡改，甚至在部分情况下进一步获取系统控制权限。影响范围包括数据库的完整性、保密性及可用性，严重时可能危及整个系统安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/sobey-statistics-wxarticleList-sqli.html
- https://ddpoc.com/DVB-2025-9937.html
- https://cn-sec.com/archives/4417927.html
- https://mrxn.net/jswz/sobey-statistics-countJztMonthsDetailArticle-sqli.html
- https://nosec.org/m/share/5906.html
- https://mrxn.net/jswz/sobey-Jzt-statistics-countJztArticleGroupByChannel2-sqli.html
