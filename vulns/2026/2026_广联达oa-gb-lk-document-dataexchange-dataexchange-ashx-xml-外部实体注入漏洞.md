---
title: 广联达OA /GB/LK/Document/DataExchange/DataExchange.ashx XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 广联达
product: 广联达OA
published: '2026-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PNcEstv_RyWUoFegDcBlw5GbOg3zrjr8NCKlox7sxR_2GhuS8R1Z4Q5nMRHJtzbzACYW0NpYfA-DS1wtZ6y0OBIfilxOpkM5lhE6iD57I5hQ0MBeGNIliCBezKBes2i23FS0mWWqbw
references:
- https://gobysec.net/updates#
---

# 广联达OA /GB/LK/Document/DataExchange/DataExchange.ashx XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PNcEstv_RyWUoFegDcBlw5GbOg3zrjr8NCKlox7sxR_2GhuS8R1Z4Q5nMRHJtzbzACYW0NpYfA-DS1wtZ6y0OBIfilxOpkM5lhE6iD57I5hQ0MBeGNIliCBezKBes2i23FS0mWWqbw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：广联达OA
- **收录日期**：2026-06-25
- **PoC 状态**：Not yet public

## 描述

广联达OA（Glodon OA）是广联达科技股份有限公司面向建筑行业推出的企业级协同办公平台，主要应用于建筑施工、地产开发、设计咨询等企业的业务流程管理、项目协作、文档管理等核心办公场景。该产品 /GB/LK/Document/DataExchange/DataExchange.ashx 接口存在XML外部实体注入漏洞，攻击者可通过构造恶意XML文档读取服务器敏感文件或发起内网探测。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
