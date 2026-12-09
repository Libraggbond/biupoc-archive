---
title: 金和OA C6 jQueryUploadify.ashx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2024-08-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D6Q4P0CaNcFcojB83E7RUL-yPIRSxgkX38G_UjRc_7HC7fwa0usIxv_pKshFtCBfHTtl0XUU76-pL7i5GGHyC8JXlGCb9qLKPQ-DRpmgEvT7
references:
- https://cn-sec.com/archives/3125745.html
- https://ddpoc.com/DVB-2024-8102.html
- https://cn-sec.com/archives/3119304.html
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/Co5mos/nuclei-tps/blob/main/README.md
- https://blog.csdn.net/qq_41904294/article/month/2024/08/01
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://gitea.com/Run0nceEx/POC
---

# 金和OA C6 jQueryUploadify.ashx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D6Q4P0CaNcFcojB83E7RUL-yPIRSxgkX38G_UjRc_7HC7fwa0usIxv_pKshFtCBfHTtl0XUU76-pL7i5GGHyC8JXlGCb9qLKPQ-DRpmgEvT7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2024-08-30
- **PoC 状态**：Not yet public

## 描述

金和OA协同办公管理系统C6软件共有20多个应用模块，160多个应用子模块，涉及的企业管理业务包括协同办公管理、人力资源管理、项目管理、客户关系管理、企业目标管理、费用管理等多个业务范围，从功能型的协同办公平台上升到管理型协同管理平台，并不断的更新完善，全面支撑企业发展。金和OAC6 存在SQL注入漏洞，攻击者可以通过该漏洞获取服务器信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3125745.html
- https://ddpoc.com/DVB-2024-8102.html
- https://cn-sec.com/archives/3119304.html
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/Co5mos/nuclei-tps/blob/main/README.md
- https://blog.csdn.net/qq_41904294/article/month/2024/08/01
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://gitea.com/Run0nceEx/POC
