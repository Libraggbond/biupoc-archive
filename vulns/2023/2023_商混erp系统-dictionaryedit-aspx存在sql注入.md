---
title: 商混ERP系统 DictionaryEdit.aspx存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 商混ERP系统
published: '2023-09-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OvVZbSXXMeEnxe4zk4VWuudrdhkJqWQLk_nSQHNddaoZ0hsqG62S4b3xeVn72_JhfejDXc4DGMVonX5rwZplyf1LkncSJsvIJSsr8o4
references:
- https://www.ddpoc.com/DVB-2023-5131.html
---

# 商混ERP系统 DictionaryEdit.aspx存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OvVZbSXXMeEnxe4zk4VWuudrdhkJqWQLk_nSQHNddaoZ0hsqG62S4b3xeVn72_JhfejDXc4DGMVonX5rwZplyf1LkncSJsvIJSsr8o4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：商混ERP系统
- **收录日期**：2023-09-13
- **PoC 状态**：Not yet public

## 描述

杭州荷花软件有限公司开发的商混ERP系统。这套系统主要是处理建筑公司或者各项工程的搅拌站管理，内部含有销售模块、生产管理模块、实验室模块、人员管理等，该公司的商品混凝土ERP系统DictionaryEdit.aspx处dict_key参数存在SQL注入漏洞，攻击者可通过该漏洞获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5131.html
