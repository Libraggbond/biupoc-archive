---
title: 璐华HRM /ajaxpro/RuvarHRM.Web.Common.get_account_by_tree.RuvarHRM.Web.Common.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2023,HW-2025
vendor: ''
product: 璐华HRM
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U8e4KZQyW8wwgjMqHS2giOOn_x6g0M5Yy6q7XW5C6txcv5fhD82S_c9mbkIRrEZbMmL0UnDQ80aZqkOStY71DjS00UKR2nd0PYX1eQQTfKy9cm_94E4VFTSuiDRaXS8QoR6cN5odmi_Sf0Y
references:
- https://cn-sec.com/archives/4643677.html
- https://www.gm7.org/archives/32778
---

# 璐华HRM /ajaxpro/RuvarHRM.Web.Common.get_account_by_tree.RuvarHRM.Web.Common.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U8e4KZQyW8wwgjMqHS2giOOn_x6g0M5Yy6q7XW5C6txcv5fhD82S_c9mbkIRrEZbMmL0UnDQ80aZqkOStY71DjS00UKR2nd0PYX1eQQTfKy9cm_94E4VFTSuiDRaXS8QoR6cN5odmi_Sf0Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2023,HW-2025
- **影响产品**：璐华HRM
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

RuvarHRM 采用基于 IE 浏览器的 B/S 构造，以人员管理、考勤管理、薪资管理、招聘管理、培训管理、协议管理、社保福利、缋效考核、报表中心为关键功能模块，是企业领导、HR 经理和员工全员参与的，可多层次管理的集团版eHR 系统使用RuvarHRM的系统,在/ajaxpro/RuvarHRM.Web.Common.get_account_by_tree,RuvarHRM.Web.Common.文件的strIF参数,存在sql注入注漏洞,攻击者通过此漏洞可以获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息），若在高权限的情况还可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4643677.html
- https://www.gm7.org/archives/32778
