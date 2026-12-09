---
title: 心理云CT系统 /DataSyncManage/DataSync/GetGridJson 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: 心理云CT系统
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hgsFI9kH2iGmlkEIaJbWPdWp9j4tY5JdJOjwAKMcAkqmKz4Qdv2za1a7i7qlNwUGAaN2ryRdEZ-9N9GoeMYSHMO7YlnpMy_FWx0kHVH_lW9vT0z-ZUxMYTXWgm4m
references:
- https://ddpoc.com/DVB-2026-11189.html
---

# 心理云CT系统 /DataSyncManage/DataSync/GetGridJson 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hgsFI9kH2iGmlkEIaJbWPdWp9j4tY5JdJOjwAKMcAkqmKz4Qdv2za1a7i7qlNwUGAaN2ryRdEZ-9N9GoeMYSHMO7YlnpMy_FWx0kHVH_lW9vT0z-ZUxMYTXWgm4m) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：心理云CT系统
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

心理云CT系统是一款专业的心理健康评估与管理系统，提供心理测评、档案管理、数据分析等功能，广泛应用于医疗机构、心理咨询中心、学校等场景，用于辅助心理工作者进行心理评估和干预。该系统 /DataSyncManage/DataSync/GetGridJson 接口存在信息泄露漏洞，未授权访问可获取数据库连接信息，包含数据库地址、端口、用户名、密码及SQL语句，攻击者可利用此信息进一步入侵数据库。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-11189.html
