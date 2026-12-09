---
title: 秒优科技-供应链管理系统 /Content/page/attachmentImg.aspx 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: 秒优科技
published: '2026-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0a7Fk-fAMA_d5C4uMmgbqpZn89d8S6FXvkM9VULjxHEQbFtW8gaOVRBMVaCzdXFkR-ybYH_2mALBKM8GardC6a9LsVq2xzQFLqSecLQdrcST2XFil3OhTXC3mPVoOgGDvsUCcMT9k1Lyt204X3tQ2y4
references:
- https://www.ddpoc.com/DVB-2026-11147.html
---

# 秒优科技-供应链管理系统 /Content/page/attachmentImg.aspx 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0a7Fk-fAMA_d5C4uMmgbqpZn89d8S6FXvkM9VULjxHEQbFtW8gaOVRBMVaCzdXFkR-ybYH_2mALBKM8GardC6a9LsVq2xzQFLqSecLQdrcST2XFil3OhTXC3mPVoOgGDvsUCcMT9k1Lyt204X3tQ2y4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：秒优科技
- **收录日期**：2026-04-30
- **PoC 状态**：Not yet public

## 描述

秒优科技-供应链管理系统是一款面向制造业的供应链管理平台，提供采购管理、库存管理、销售管理、质量管理、供应商管理、合同管理等核心功能，帮助企业实现供应链全流程数字化管理。该系统支持多组织架构、多币种、多语言，广泛应用于制造、零售、分销等行业。云供应链管理系统的 /Content/page/attachmentImg.aspx 接口存在信息泄露漏洞，攻击者可通过imgName参数构造路径穿越序列（../），读取服务器上的配置文件，泄露数据库连接字符串、内网地址、API密钥等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11147.html
