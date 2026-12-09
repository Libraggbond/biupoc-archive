---
title: Django 至 1.10.28/2.2.10/3.0.3 tolerance sql 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: djangoproject
product: Django
published: '2020-03-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Pptb9tDWuyMrOtxEgvo9SPoYD8ih8bcTMD5BtDAgV9XSfdpb_hm5QVUyp4aWBefxrylqpeAJ-_ejeXjqeU_8gorexniRKDQqoDTfwXLmTF3cgA
references:
- https://stack.chaitin.com/vuldb/detail/3099907e-31d9-487f-9f62-a4506acac391
---

# Django 至 1.10.28/2.2.10/3.0.3 tolerance sql 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Pptb9tDWuyMrOtxEgvo9SPoYD8ih8bcTMD5BtDAgV9XSfdpb_hm5QVUyp4aWBefxrylqpeAJ-_ejeXjqeU_8gorexniRKDQqoDTfwXLmTF3cgA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Django
- **收录日期**：2020-03-05
- **PoC 状态**：Not yet public

## 描述

如果在GIS函数中使用不受信任的数据作为容差参数并在Oracle上进行聚合，则1.11.29之前的Django 1.11、2.2.11之前的2.2和3.0.4之前的3.0允许SQL注入。通过对GIS功能和Oracle上的聚合传递适当的容度，有可能打破转义并注入恶意SQL。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3099907e-31d9-487f-9f62-a4506acac391
