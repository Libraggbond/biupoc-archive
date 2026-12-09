---
title: 用友 NC /nc.itf.bd.crm.IInvclExportToCrmService 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 用友
product: 用友NC
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Sty2Spkx9uIasEuUPdjGdOLVCbp5XPY3hyPRm8IunWSYRLtXXuJVYFO-GjMiD3iysyF5PiJb-XmMGKoDCpnLetvqDKvPQYIqaKEm6ADrYVUbLZmBzn4i0oFTzARTnNk
references:
- https://cn-sec.com/archives/2841467.html
- https://www.ddpoc.com/DVB-2024-6619.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0197897
- https://qkl.seebug.org/vuldb/ssvid-93396
- https://zone.huoxian.cn/d/194-nc
---

# 用友 NC /nc.itf.bd.crm.IInvclExportToCrmService 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sty2Spkx9uIasEuUPdjGdOLVCbp5XPY3hyPRm8IunWSYRLtXXuJVYFO-GjMiD3iysyF5PiJb-XmMGKoDCpnLetvqDKvPQYIqaKEm6ADrYVUbLZmBzn4i0oFTzARTnNk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：用友NC
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

用友 NC 是用友网络科技股份有限公司开发的一款大型企业数字化平台。&nbsp;用友 NC /nc.itf.bd.crm.IInvclExportToCrmService 接口存在XML实体注入漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2841467.html
- https://www.ddpoc.com/DVB-2024-6619.html
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0197897
- https://qkl.seebug.org/vuldb/ssvid-93396
- https://zone.huoxian.cn/d/194-nc
