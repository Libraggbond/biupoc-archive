---
title: OrangeHRM 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: OrangeHRM
published: '2022-05-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AE3hkJkfz_zj0lM0MRTc_4ITFUh8zl2GV1DPsQqlU02VK5uWlc-V-ixiAXyDPBZwja9qn4G5bQ
references: []
---

# OrangeHRM 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AE3hkJkfz_zj0lM0MRTc_4ITFUh8zl2GV1DPsQqlU02VK5uWlc-V-ixiAXyDPBZwja9qn4G5bQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：OrangeHRM
- **收录日期**：2022-05-25
- **PoC 状态**：Not yet public

## 描述

Orangehrm是美国Orangehrm公司的一套人力资源管理系统（HRM）。该系统支持人事信息管理、休假管理、考勤管理和招聘管理等功能。 OrangeHRM v4.10.1版本存在安全漏洞，该漏洞源于 addNewPost 组件中存储跨站点脚本 (XSS) 漏洞。攻击者利用该漏洞通过特制的 POST 请求执行任意 Web 脚本或 HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
