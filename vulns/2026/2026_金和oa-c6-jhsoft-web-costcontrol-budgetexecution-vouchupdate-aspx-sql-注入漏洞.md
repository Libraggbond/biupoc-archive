---
title: 金和OA /c6/JHSoft.Web.CostControl/BudgetExecution/VouchUpdate.aspx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 金和
product: 金和OA
published: '2026-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MFBhoemxm8DGc4ZcdxkeZyLRuh7UccCfIvp2U2D92MUxLINTLlG1gi24R0bOo5W5zn4eQIsC-8hSMTHiqrU2yXA3oYrEVFaJX0rj2epr7xST6dfqBtqdao8IQXk9ZTmeCujXi9GA-Jh0UoOTzBY
references:
- https://mrxn.net/jswz/jhsoft-Budget_TravelFeeItem-sqli.html
- https://cn-sec.com/archives/4842622.html
- https://mrxn.net/jswz/jhsoft-AjaxForBudgetDecompose-sqli.html
- https://cn-sec.com/archives/3107595.html
- https://zone.ci/secarticles/wx/476871.html
- https://zone.ci/secarticles/wx/475264.html
- https://mp.weixin.qq.com/s/7DuolL50JXhmro4SKY0oFg
- https://cn-sec.com/archives/3091498.html
- https://cn-sec.com/archives/5121489.html
- https://zone.ci/secarticles/wx/480065.html
---

# 金和OA /c6/JHSoft.Web.CostControl/BudgetExecution/VouchUpdate.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MFBhoemxm8DGc4ZcdxkeZyLRuh7UccCfIvp2U2D92MUxLINTLlG1gi24R0bOo5W5zn4eQIsC-8hSMTHiqrU2yXA3oYrEVFaJX0rj2epr7xST6dfqBtqdao8IQXk9ZTmeCujXi9GA-Jh0UoOTzBY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：金和OA
- **收录日期**：2026-08-14
- **PoC 状态**：Not yet public

## 描述

金和OA（Jinher OA）是金和网络股份有限公司推出的协同办公管理软件，提供协同办公、流程审批、知识管理、行政办公等核心功能模块，广泛应用于政府机关和企事业单位的日常办公管理。金和OA /c6/JHSoft.Web.CostControl/BudgetExecution/VouchUpdate.aspx 接口存在SQL注入漏洞，攻击者可利用该漏洞获取数据库敏感信息，甚至可能进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-Budget_TravelFeeItem-sqli.html
- https://cn-sec.com/archives/4842622.html
- https://mrxn.net/jswz/jhsoft-AjaxForBudgetDecompose-sqli.html
- https://cn-sec.com/archives/3107595.html
- https://zone.ci/secarticles/wx/476871.html
- https://zone.ci/secarticles/wx/475264.html
- https://mp.weixin.qq.com/s/7DuolL50JXhmro4SKY0oFg
- https://cn-sec.com/archives/3091498.html
- https://cn-sec.com/archives/5121489.html
- https://zone.ci/secarticles/wx/480065.html
