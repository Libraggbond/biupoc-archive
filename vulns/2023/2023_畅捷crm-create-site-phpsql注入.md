---
title: 畅捷CRM create_site.phpSQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 畅捷CRM
published: '2023-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OSbIf2YK4Fl38HCoSaPxJlFJM42VRsvmBUtw-f11r5GobuUoD6FsZ7tIrPF38GICp7Iih62YKd6yC8I
references:
- https://www.ddpoc.com/DVB-2023-4493.html
---

# 畅捷CRM create_site.phpSQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OSbIf2YK4Fl38HCoSaPxJlFJM42VRsvmBUtw-f11r5GobuUoD6FsZ7tIrPF38GICp7Iih62YKd6yC8I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：畅捷CRM
- **收录日期**：2023-06-15
- **PoC 状态**：Not yet public

## 描述

用友畅捷通CRM是面向小企业全力打造的简单、实用的客户关系管理应用。帮助企业用好自己的客户资源、管好商机跟进过程、引导好业务员跟单行为，促进团队销售能力的提升；通过查询和分析，识别企业的价值客户，融合电话、短信、邮件等工具，实现精准营销；帮助企业实现客户智慧经营。用友畅捷CRMcreate_site.php处存在SQL时间盲注，未对后台功能做有效的身份认证与用户的输入进行安全过滤，导致在权限绕过可直接访问后台存在SQL注入漏洞的缺陷路径。攻击者可以利用该漏洞获取网站后台数据库敏感信息，进一步利用可接管服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4493.html
