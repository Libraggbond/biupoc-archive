---
title: 泛微 E-office json_common.php tfs SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 泛微
product: 泛微E-office
published: '2023-09-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZtJLBQKfSsnU45BTn0AEbGPW0umAHxK1YPTf6s4ii65TmYyD854AhCU07ZVzSINZ2TXvIZXJmgjA14y9h6A3C_lBKu7o4sdymdwHDkxg8Q
references:
- https://gobysec.net/updates#Weaver
---

# 泛微 E-office json_common.php tfs SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZtJLBQKfSsnU45BTn0AEbGPW0umAHxK1YPTf6s4ii65TmYyD854AhCU07ZVzSINZ2TXvIZXJmgjA14y9h6A3C_lBKu7o4sdymdwHDkxg8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：泛微E-office
- **收录日期**：2023-09-22
- **PoC 状态**：Not yet public

## 描述

泛微 e-office 是泛微公司面向中小型组织推出的 OA 产品。泛微 e-office 在向 /building/json_common.php POST 发送 tfs 参数时存在 SQL 注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Weaver
