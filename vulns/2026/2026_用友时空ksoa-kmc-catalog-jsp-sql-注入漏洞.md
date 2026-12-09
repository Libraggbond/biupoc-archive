---
title: 用友时空KSOA /kmc/catalog.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友时空KSOA
published: '2026-06-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z_NKLFeZrGtfm0qWtzLZTSt9uZy01yn3S6jVyf9490sSfxoEO4Ztuhckf04iijZb3BJ3Oil4J_f9y8Avz18sitIpp2Mm540QlhUUha8
references:
- https://cn-sec.com/archives/2141384.html
- https://cn-sec.com/archives/4732204.html
- https://cn-sec.com/archives/3026069.html
- https://cn-sec.com/archives/2743528.html
- https://cn-sec.com/archives/2927187.html
- https://cn-sec.com/archives/2530195.html
- https://cn-sec.com/archives/4401679.html
- https://cn-sec.com/archives/2064419.html
- https://cn-sec.com/archives/2608431.html
- https://cn-sec.com/archives/3005447.html
- https://cn-sec.com/archives/1963137.html
- https://cn-sec.com/archives/2004342.html
- https://cn-sec.com/archives/4798171.html
- https://cn-sec.com/archives/2949737.html
- https://github.com/master-abc/cve/issues/1
- https://cn-sec.com/archives/2064515.html
- https://security.zone.ci/secarticles/wx/497701.html
- https://github.com/Y1-K1NG/poc_exp/tree/main/20240327%E6%9F%90%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%20imagefield%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZPYG.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://it.idocdown.com/app/articles/blogs/detail/11499
---

# 用友时空KSOA /kmc/catalog.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z_NKLFeZrGtfm0qWtzLZTSt9uZy01yn3S6jVyf9490sSfxoEO4Ztuhckf04iijZb3BJ3Oil4J_f9y8Avz18sitIpp2Mm540QlhUUha8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友时空KSOA
- **收录日期**：2026-06-12
- **PoC 状态**：Not yet public

## 描述

用友时空KSOA（Yonyou KSOA）是用友网络科技股份有限公司推出的面向大型商贸流通企业的供应链管理平台，是零售连锁、分销、电商等行业的首选管理平台。该产品采用多层架构设计，涵盖采购管理、销售管理、库存管理、财务管理、客户关系管理等核心业务模块，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于零售、分销、电商、连锁等国民经济重点行业。用友时空KSOA /kmc/catalog.jsp 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2141384.html
- https://cn-sec.com/archives/4732204.html
- https://cn-sec.com/archives/3026069.html
- https://cn-sec.com/archives/2743528.html
- https://cn-sec.com/archives/2927187.html
- https://cn-sec.com/archives/2530195.html
- https://cn-sec.com/archives/4401679.html
- https://cn-sec.com/archives/2064419.html
- https://cn-sec.com/archives/2608431.html
- https://cn-sec.com/archives/3005447.html
- https://cn-sec.com/archives/1963137.html
- https://cn-sec.com/archives/2004342.html
- https://cn-sec.com/archives/4798171.html
- https://cn-sec.com/archives/2949737.html
- https://github.com/master-abc/cve/issues/1
- https://cn-sec.com/archives/2064515.html
- https://security.zone.ci/secarticles/wx/497701.html
- https://github.com/Y1-K1NG/poc_exp/tree/main/20240327%E6%9F%90%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%20imagefield%E6%8E%A5%E5%8F%A3SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
- https://github.com/admin772/POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZPYG.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://it.idocdown.com/app/articles/blogs/detail/11499
