---
title: 用友U8cloud so.saleorder.takeback 存在 SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8cloud
published: '2026-03-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-Azr8eF86e0jh0w6PkN8q9IEVoqkbybJoXDQ8ThTDyN_egy_hJvCq8d1bFjmGvveqVv8WqjjckoenLr8z_wQrpRyQO980NpYlLmBPtT9lsNNHiMH9tU
references:
- https://www.ddpoc.com/DVB-2026-10947.html
- https://bdziyi.com/66683/
- https://zone.ci/secarticles/wx/522974.html
- https://www.gm7.org/archives/90829
- https://ddpoc.com/DVB-2024-8142.html
---

# 用友U8cloud so.saleorder.takeback 存在 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-Azr8eF86e0jh0w6PkN8q9IEVoqkbybJoXDQ8ThTDyN_egy_hJvCq8d1bFjmGvveqVv8WqjjckoenLr8z_wQrpRyQO980NpYlLmBPtT9lsNNHiMH9tU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8cloud
- **收录日期**：2026-03-12
- **PoC 状态**：Not yet public

## 描述

用友U8cloud是一款面向成长型企业的云ERP管理软件。其开放接口 /u8cloud/openapi/so.saleorder.takeback在接收和处理用户输入的keys参数时，未对输入内容进行充分的过滤和校验，导致攻击者能够构造恶意的SQL语句并注入到数据库查询中。成功利用此漏洞的攻击者可以执行非授权的数据库操作，从而窃取、篡改或删除存储在数据库中的业务敏感信息，对企业的核心数据资产构成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10947.html
- https://bdziyi.com/66683/
- https://zone.ci/secarticles/wx/522974.html
- https://www.gm7.org/archives/90829
- https://ddpoc.com/DVB-2024-8142.html
