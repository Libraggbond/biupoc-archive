---
title: 云视频管理系统selectMessage存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 云视频管理系统
published: '2026-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gn2zxWpjrc0IBq5FSBwIpPBxJhL22HbK1IrqnBgVfSUHBnNMDnipRvzCBwCRK4vEjH5N4KbSSGXtUrnLVGFfSsb2XB__S3Leh9KRhnctKVutog
references:
- https://www.ddpoc.com/DVB-2026-10716.html
---

# 云视频管理系统selectMessage存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gn2zxWpjrc0IBq5FSBwIpPBxJhL22HbK1IrqnBgVfSUHBnNMDnipRvzCBwCRK4vEjH5N4KbSSGXtUrnLVGFfSsb2XB__S3Leh9KRhnctKVutog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：云视频管理系统
- **收录日期**：2026-01-24
- **PoC 状态**：Not yet public

## 描述

北京雷石天地电子技术有限公司云视频管理系统中的selectMessage模块存在SQL注入漏洞，主要是因为系统在处理用户输入时缺乏充分的参数检查和过滤，攻击者可以构造恶意的SQL语句，注入到数据库查询中，从而获取敏感信息甚至进一步篡改数据库数据，对系统安全构成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10716.html
