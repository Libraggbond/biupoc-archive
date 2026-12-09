---
title: 中科聚网一体化运营平台 /resources/files/ue/catchByUrl 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 中科聚网一体化运营平台
published: '2024-05-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7JEnPcJgQMmGZalHNHl2to4eIDBHiu7vuv-G5YJOFXBPnWZSW6mZJ9kAD-gHd-UP_-zrZ9yayd_IVOKQY9xaFRPeEdmCngAWpUnABL8a5mXA6tsupKl41euSbujgU9wnLcn-cib1hwkvHDlkcrw
references:
- https://gobysec.net/updates#Zhongke
---

# 中科聚网一体化运营平台 /resources/files/ue/catchByUrl 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7JEnPcJgQMmGZalHNHl2to4eIDBHiu7vuv-G5YJOFXBPnWZSW6mZJ9kAD-gHd-UP_-zrZ9yayd_IVOKQY9xaFRPeEdmCngAWpUnABL8a5mXA6tsupKl41euSbujgU9wnLcn-cib1hwkvHDlkcrw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：中科聚网一体化运营平台
- **收录日期**：2024-05-12
- **PoC 状态**：Not yet public

## 描述

中科聚网一体化运营平台是一种综合性的软件平台，旨在帮助企业实现运营管理的集中化、自动化和协同化。该平台通常提供一系列功能模块和工具，用于支持企业在销售、营销、客户关系管理、供应链管理、人力资源管理等方面的运营活动。中科聚网一体化运营平台catchByUrl、ue/word、radioupload等接口存在文件上传漏洞，未经身份验证的攻击者可利用此漏洞上传后门文件，执行任意指令，从而获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Zhongke
