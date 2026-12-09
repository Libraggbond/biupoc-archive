---
title: 天锐绿盘云文档安全管理平台findConfigForPage存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 天锐绿盾
product: 天锐绿盘云文档安全管理平台
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WegsDHVBn5_2GKtvxGG3xcq7_qrcQpKc85j43jt8xQLjHgLdrpPK-fb56CrE_xt6Ex6GZ1Vc2tnT89PPA_awHCm2pYczEkha8PfMkh_4xP4nH6SaNfszUYe4k9iOj1vzhcyP6yw-Xm0
references:
- https://www.ddpoc.com/DVB-2025-9887.html
- https://github.com/leyiang12138/-POC-
- https://www.gm7.org/archives/32778
- https://www.gm7.org/archives/58036
---

# 天锐绿盘云文档安全管理平台findConfigForPage存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WegsDHVBn5_2GKtvxGG3xcq7_qrcQpKc85j43jt8xQLjHgLdrpPK-fb56CrE_xt6Ex6GZ1Vc2tnT89PPA_awHCm2pYczEkha8PfMkh_4xP4nH6SaNfszUYe4k9iOj1vzhcyP6yw-Xm0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：天锐绿盘云文档安全管理平台
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

天锐绿盘云文档安全管理平台中的 findConfigForPage接口存在SQL注入漏洞，该漏洞允许攻击者通过构造恶意的SQL查询参数，直接操控数据库查询语句，从而获取未授权的数据、修改数据库内容或执行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9887.html
- https://github.com/leyiang12138/-POC-
- https://www.gm7.org/archives/32778
- https://www.gm7.org/archives/58036
