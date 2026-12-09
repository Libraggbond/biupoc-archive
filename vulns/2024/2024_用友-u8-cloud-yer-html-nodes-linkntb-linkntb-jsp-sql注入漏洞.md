---
title: 用友-U8-Cloud /yer/html/nodes/linkntb/linkntb.jsp SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yKFUGYlLBOIaVBJXAeXynETjr-gkHZ_mlm9K_lrIEneqlXXedr6Y95qmemq6FNPzVmtPcH-Q5bO_x23wYAsDF3qnRcWO6692Dml--l7sHI6tp9IZ92Y
references:
- https://gobysec.net/updates#yonyou-U8-Cloud
---

# 用友-U8-Cloud /yer/html/nodes/linkntb/linkntb.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yKFUGYlLBOIaVBJXAeXynETjr-gkHZ_mlm9K_lrIEneqlXXedr6Y95qmemq6FNPzVmtPcH-Q5bO_x23wYAsDF3qnRcWO6692Dml--l7sHI6tp9IZ92Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-06-07
- **PoC 状态**：Not yet public

## 描述

用友U8&nbsp;Cloud是用友公司推出的企业上云数字化平台，为成长型和创新型企业提供全面的云ERP解决方案。然而，该平台中存在一个安全漏洞，涉及linkntb接口对用户输入参数缺乏有效过滤，可能导致SQL注入攻击。攻击者可通过此漏洞未经授权地访问数据库，造成潜在的信息泄露风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#yonyou-U8-Cloud
