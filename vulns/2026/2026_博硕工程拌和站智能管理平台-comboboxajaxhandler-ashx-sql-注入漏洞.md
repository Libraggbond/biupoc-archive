---
title: 博硕工程拌和站智能管理平台 /ComboBoxAjaxHandler.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 博硕工程拌和站智能管理平台
published: '2026-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B08Z-3akiELo9AnyMr6S5aUu_w6fs3q687lQxywTBAUUNGFYZKfbgw7gtJiuirmabAySBpIt0k4wUkbZMffWnYSGvHM767SF2rP0A62H2Yv0LCXHzfILRzaLBfucDRokx6RoUXcLJ27vdM1Bhw
references:
- https://www.bosure.cn/show-396.html
- https://www.bosure.cn/show-171.html
- https://www.bosure.cn/show-172.html
- https://www.gm7.org/archives/42737
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-57343
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AD%9A%E7%9B%9F%E4%BA%91-AjaxMethod.ashx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 博硕工程拌和站智能管理平台 /ComboBoxAjaxHandler.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B08Z-3akiELo9AnyMr6S5aUu_w6fs3q687lQxywTBAUUNGFYZKfbgw7gtJiuirmabAySBpIt0k4wUkbZMffWnYSGvHM767SF2rP0A62H2Yv0LCXHzfILRzaLBfucDRokx6RoUXcLJ27vdM1Bhw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：博硕工程拌和站智能管理平台
- **收录日期**：2026-05-09
- **PoC 状态**：Not yet public

## 描述

博硕工程拌和站智能管理平台是一款面向工程建设领域的智能化管理系统，由博硕科技开发，主要用于混凝土拌和站的数字化管理与监控。该平台集成了生产管理、材料管理、设备管理、质量控制、数据统计等核心功能模块，支持配合比设计、生产调度、材料进出库管理、质量检测分析等业务流程，广泛应用于公路建设、市政工程、水利工程、房屋建筑等基础设施建设领域。博硕工程拌和站智能管理平台 /Service/CdspWebService/ComboBoxAjaxHandler.ashx 接口存在SQL注入漏洞，攻击者可通过key参数构造恶意SQL语句，利用CAST函数进行报错注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.bosure.cn/show-396.html
- https://www.bosure.cn/show-171.html
- https://www.bosure.cn/show-172.html
- https://www.gm7.org/archives/42737
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-57343
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AD%9A%E7%9B%9F%E4%BA%91-AjaxMethod.ashx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
