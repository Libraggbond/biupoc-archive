---
title: 金蝶EAS /ormrpc/services/BSHService 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: 金蝶
product: 金蝶EAS
published: '2026-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g4nf1_vfHmArd3hUpLQS-qIqHlYNoTmr7dwFW_VWrByih8tUHf2l1QlnpQgwZnmGZFRWAXR-feztrgTT2mieSAr64tYuJr_ClEpuvEEG
references:
- https://gobysec.net/updates#
---

# 金蝶EAS /ormrpc/services/BSHService 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g4nf1_vfHmArd3hUpLQS-qIqHlYNoTmr7dwFW_VWrByih8tUHf2l1QlnpQgwZnmGZFRWAXR-feztrgTT2mieSAr64tYuJr_ClEpuvEEG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：金蝶EAS
- **收录日期**：2026-07-24
- **PoC 状态**：Not yet public

## 描述

金蝶EAS（Kingdee Enterprise Application Suite）是用友网络科技有限公司推出的企业级ERP管理平台，是大型企业数字化转型的首选平台。该产品采用多层架构设计，涵盖财务管理、供应链管理、人力资源管理、资产管理等核心业务模块，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于制造、能源、交通、金融等国民经济重点行业。金蝶EAS /ormrpc/services/BSHService 接口存在代码执行漏洞，攻击者可通过该接口执行任意Java代码和系统命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
