---
title: 用友 NC actionhandlerservlet 反序列化漏洞复现
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2024-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iHQwC0GnhIsxP_Hff5FxeHgr0nP9zAwHwx-OrtlEQ4j3p4koNVoM1v4seG5iA0ocERctbsB0EDmbc_2mzefLxQoOLiS7CMO3cdBeaLzZvTQpvw
references:
- https://www.ddpoc.com/DVB-2024-6906.html
---

# 用友 NC actionhandlerservlet 反序列化漏洞复现

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iHQwC0GnhIsxP_Hff5FxeHgr0nP9zAwHwx-OrtlEQ4j3p4koNVoM1v4seG5iA0ocERctbsB0EDmbc_2mzefLxQoOLiS7CMO3cdBeaLzZvTQpvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2024-04-25
- **PoC 状态**：Not yet public

## 描述

用友NC是用友NC产品的全新系列、是面向集团企业的世界级高端管理软件，NC基于8000家集团企业客户的实力，使其在同类产品市场占有率已经达到亚太第一，面向大型企业集团和成长中的集团企业的信息化需求，用友NC6的产品定位于大型企业管理与电子商务平台。用友NC actionhandlerservlet处存在反序列化漏洞，攻击者通过漏洞可以获取网站权限，导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6906.html
