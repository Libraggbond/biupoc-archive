---
title: 用友NC-Cloud IUpdateService xml外部实体注入漏洞
cve: ''
severity: 高危
type: XML注入
vendor: 用友
product: 用友NC
published: '2024-02-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/45Umo1oipEBeSGXVD6MUXluPZ5R_zkGeysjESFsFOWX4SrNJ4R4zDE7t1sdkm4GAsRgLYbdNxf7p8U3UHV_ZvGbPabRWpCWobtAUPTb5--Zm8t_M
references:
- https://www.ddpoc.com/DVB-2024-6202.html
---

# 用友NC-Cloud IUpdateService xml外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/45Umo1oipEBeSGXVD6MUXluPZ5R_zkGeysjESFsFOWX4SrNJ4R4zDE7t1sdkm4GAsRgLYbdNxf7p8U3UHV_ZvGbPabRWpCWobtAUPTb5--Zm8t_M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML注入
- **影响产品**：用友NC
- **收录日期**：2024-02-23
- **PoC 状态**：Not yet public

## 描述

用友NC-Cloud，大型企业数字化平台， 聚焦数字化管理、数字化经营、数字化商业，帮助大型企业实现人、财、物、客的全面数字化，从而驱动业务创新与管理变革，与企业管理者一起重新定义未来的高度。该系统/uapws/service/nc.uap.oba.update.IUpdateService接口存在XXE漏洞，攻击者可以在xml中构造恶意命令，会导致服务器被远控。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6202.html
