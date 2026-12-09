---
title: 宏景eHR trainplan_tree存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 宏景
product: 宏景eHR
published: '2024-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2UWjHg8nSOfd65dwtWYbruhD38BPJGQDZmWdZq1cfmIBo2U1iNf11ZBjOAQ9GC5o3QOnuHYkYq-pUJXoTLP_so43Lru81x4T
references:
- https://www.ddpoc.com/DVB-2024-5957.html
---

# 宏景eHR trainplan_tree存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2UWjHg8nSOfd65dwtWYbruhD38BPJGQDZmWdZq1cfmIBo2U1iNf11ZBjOAQ9GC5o3QOnuHYkYq-pUJXoTLP_so43Lru81x4T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：宏景eHR
- **收录日期**：2024-01-11
- **PoC 状态**：Not yet public

## 描述

宏景ehr基于先进的HAP平台,提供强大的个性化配置平台工具,按照人力角色及场景,以组织、岗位、人员信息及人事业务为基础,为组织提供大数据分析辅助决策。宏景eHR存在SQL注入，攻击者可利用此漏洞获取数据库内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-5957.html
