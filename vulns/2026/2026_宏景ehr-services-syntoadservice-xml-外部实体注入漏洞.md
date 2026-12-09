---
title: 宏景eHR /services/SynToADService XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 宏景
product: 宏景eHR
published: '2026-06-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A8GXzXVVon75VZR-Bo_kNecryCIrsgmgvlCZTvrRUlX4GXTkEZTwJscbL-ztP_WsDjvUrhMRMwjvDiAOFVTfO01z7wsOpywamLs4BVhRl4OuCsIUe_0
references:
- https://gobysec.net/updates#
---

# 宏景eHR /services/SynToADService XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A8GXzXVVon75VZR-Bo_kNecryCIrsgmgvlCZTvrRUlX4GXTkEZTwJscbL-ztP_WsDjvUrhMRMwjvDiAOFVTfO01z7wsOpywamLs4BVhRl4OuCsIUe_0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：宏景eHR
- **收录日期**：2026-06-18
- **PoC 状态**：Not yet public

## 描述

宏景eHR是北京宏景世纪软件有限公司推出的一款面向大中型企业的人力资源信息管理系统，提供组织管理、人事管理、薪酬管理、考勤管理、绩效管理等核心功能模块，支持多组织架构、多维度人力资源管理，广泛应用于政府机关、企事业单位的人力资源数字化管理场景。宏景eHR /services/SynToADService 接口存在XML外部实体注入漏洞，攻击者可利用该漏洞读取服务器敏感文件或发起内网扫描。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
