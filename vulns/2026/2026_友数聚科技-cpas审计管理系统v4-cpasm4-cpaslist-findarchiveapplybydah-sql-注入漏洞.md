---
title: 友数聚科技-CPAS审计管理系统V4 /cpasm4/cpasList/findArchiveApplyByDah SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: ''
product: 友数聚科技CPAS审计管理系统V4
published: '2026-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vi6yVdneUYqD4JLKdXfpBFmMYu5xvMSZI6hD6lJvTjC-KQNzdwXwj0RSein5MC2DuF9iSqyxP1t5Z11MFGh3TIZc_90DoBVelHCX_B-eqHFJXuPdvOd4LF456poW3Ru-Rk4MHLzlYRVTyTkptj6CpmFiBec_3GY
references:
- https://gobysec.net/updates#
---

# 友数聚科技-CPAS审计管理系统V4 /cpasm4/cpasList/findArchiveApplyByDah SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vi6yVdneUYqD4JLKdXfpBFmMYu5xvMSZI6hD6lJvTjC-KQNzdwXwj0RSein5MC2DuF9iSqyxP1t5Z11MFGh3TIZc_90DoBVelHCX_B-eqHFJXuPdvOd4LF456poW3Ru-Rk4MHLzlYRVTyTkptj6CpmFiBec_3GY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：友数聚科技CPAS审计管理系统V4
- **收录日期**：2026-07-24
- **PoC 状态**：Not yet public

## 描述

友数聚科技-CPAS审计管理系统V4是北京友数聚科技有限公司推出的一款面向审计行业的综合管理平台，该系统集成了审计项目管理、审计数据分析、底稿编制、审计报告生成等核心功能模块，广泛应用于会计师事务所、审计机关等机构的审计业务管理场景。/cpasm4/cpasList/findArchiveApplyByDah接口未对dah参数进行充分过滤，攻击者可注入SQL代码，通过时间盲注方式逐位猜测数据，成功利用可导致数据库信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
