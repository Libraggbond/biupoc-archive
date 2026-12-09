---
title: 福建银达汇智信息 智慧综合管理平台DDiscountDevices.ashx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 福建银达汇智信息智慧综合管理平台
published: '2026-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/54eNHwEG_ELF2nn6sjNwHSm4pwXQI6g-IxdNS2rhTn6Cx2pGNf9fYcEvI4z8tyM8xUqHWHjOWY-musPPb4zGVG5VGo1cev_hWHyOKC9cy74KJMLQKxYKt-r41PE8jT03fII-XI9Q7iD_urZADcZIozpnn6zEZ7o
references:
- https://www.ddpoc.com/DVB-2026-10971.html
---

# 福建银达汇智信息 智慧综合管理平台DDiscountDevices.ashx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/54eNHwEG_ELF2nn6sjNwHSm4pwXQI6g-IxdNS2rhTn6Cx2pGNf9fYcEvI4z8tyM8xUqHWHjOWY-musPPb4zGVG5VGo1cev_hWHyOKC9cy74KJMLQKxYKt-r41PE8jT03fII-XI9Q7iD_urZADcZIozpnn6zEZ7o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：福建银达汇智信息智慧综合管理平台
- **收录日期**：2026-03-19
- **PoC 状态**：Not yet public

## 描述

福建银达汇智信息智慧综合管理平台的DDiscountDevices.ashx接口存在SQL注入漏洞。该漏洞由于未对用户输入参数进行严格过滤或预编译处理，攻击者可通过构造恶意SQL语句注入数据库查询，可能导致敏感数据泄露（如用户信息、系统配置）、数据库篡改或服务器权限被获取。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10971.html
