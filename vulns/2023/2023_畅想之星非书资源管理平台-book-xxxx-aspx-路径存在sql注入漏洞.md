---
title: 畅想之星非书资源管理平台 /book_xxxx.aspx 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 畅想之星非书资源管理平台
published: '2023-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o5WXRMq_GG9U6HXyf3WIwPMQT2I92vqhR_p3PZKW1Eu18REHoaaLbA5mwqx18FWH-2f1wLnViK_xVCCcbKs23UcLlXb2Z4mPxj-3KNBQgfwXzbIk2bPsd-OGmNVpsztQiRYfO8Bl7DvPAFo
references:
- https://stack.chaitin.com/vuldb/detail/8f78d2ca-5126-413e-872f-dc9b4562aa7f
---

# 畅想之星非书资源管理平台 /book_xxxx.aspx 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o5WXRMq_GG9U6HXyf3WIwPMQT2I92vqhR_p3PZKW1Eu18REHoaaLbA5mwqx18FWH-2f1wLnViK_xVCCcbKs23UcLlXb2Z4mPxj-3KNBQgfwXzbIk2bPsd-OGmNVpsztQiRYfO8Bl7DvPAFo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：畅想之星非书资源管理平台
- **收录日期**：2023-03-21
- **PoC 状态**：Not yet public

## 描述

畅想之星非书资源管理平台数字图书馆book_xxxx.aspx文件RUID参数存在sql注入，可造成数据泄露，甚至服务器被入侵。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8f78d2ca-5126-413e-872f-dc9b4562aa7f
