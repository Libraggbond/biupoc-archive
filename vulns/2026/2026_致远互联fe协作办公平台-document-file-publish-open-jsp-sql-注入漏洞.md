---
title: 致远互联FE协作办公平台 /document/file_publish_open.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 致远
product: 致远互联
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S8kKOJZMAXdnvVychHBjgs-_Qm_4pW2ly1XgdB2kLZmmDrg4Y56VaI7VchM_dGLJJ1bLt0_8TAQhIfklO5qO9bR2Vm9Ms6Mf1pcv29D4Obrv_XT7XvENyyyvWvYljYLraecViemjDmejSLMe
references:
- https://qkl.seebug.org/vuldb/ssvid-92722
- https://github.com/DSO-Lab/pocscan
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-075210
- https://cn-sec.com/archives/26545.html
---

# 致远互联FE协作办公平台 /document/file_publish_open.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S8kKOJZMAXdnvVychHBjgs-_Qm_4pW2ly1XgdB2kLZmmDrg4Y56VaI7VchM_dGLJJ1bLt0_8TAQhIfklO5qO9bR2Vm9Ms6Mf1pcv29D4Obrv_XT7XvENyyyvWvYljYLraecViemjDmejSLMe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：致远互联
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

致远互联FE协作办公平台是北京致远互联软件股份有限公司推出的一款面向政府及企业用户的协同办公管理平台，集成了公文管理、流程审批、信息发布、知识管理等核心功能模块，支持多层级组织架构和复杂业务流程，广泛应用于政府机关、事业单位及大型企业的日常办公和业务管理场景。致远互联FE协作办公平台 /document/file_publish_open.jsp 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-92722
- https://github.com/DSO-Lab/pocscan
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-075210
- https://cn-sec.com/archives/26545.html
