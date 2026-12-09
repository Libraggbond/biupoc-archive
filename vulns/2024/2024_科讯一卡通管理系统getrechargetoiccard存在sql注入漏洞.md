---
title: 科讯一卡通管理系统getRechargeToICCard存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 科讯一卡通管理系统
published: '2024-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5QOG-zOZSQJARAeG1zZvQgtiZlUns_rMlQhKN0QtfRcoreAtOErLL5So9hZRAA4oaIHoXMf6WLyVVT_ynxuyOhVoG0oM_ZNG7Mo0CTGQjeldnSDjtcj2nNxMDADIvQ
references:
- https://www.ddpoc.com/DVB-2024-7582.html
---

# 科讯一卡通管理系统getRechargeToICCard存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5QOG-zOZSQJARAeG1zZvQgtiZlUns_rMlQhKN0QtfRcoreAtOErLL5So9hZRAA4oaIHoXMf6WLyVVT_ynxuyOhVoG0oM_ZNG7Mo0CTGQjeldnSDjtcj2nNxMDADIvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：科讯一卡通管理系统
- **收录日期**：2024-07-20
- **PoC 状态**：Not yet public

## 描述

随着信息化技术的不断发展和普及，传统的校园卡已经无法满足学生和学校的需求。学生需要更加便捷、快速的服务，学校需要更加高效、智能的管理方式。因此，智慧校园一卡通系统应运而生。校园一卡通”可广泛用于门禁、图书馆登记、网络教室上机、签到、就餐、消费、圈存等，利用先进的信息技术，逐步实现学校的数字化、网络化、虚拟化和智能化，大力推进教育信息化，加快实现素质教育和教育跨越式发展的战略目标，最终实现“一卡在手，走遍校园”。科讯一卡通管理系统get_kq_tj_today存在SQL注入漏洞，攻击者可通过该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7582.html
