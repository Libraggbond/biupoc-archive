---
title: ArcGIS 存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: ArcGIS
published: '2024-11-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NtjubGsABBMQEGYJZ1AxBZwOFZW8IKIF4DUAdoQf4oqZ7DcMxrdrcRL1MfZnwcS_o6SutrHe5aJhWDnGIWV4ig
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/ArcGIS/ArcGIS%E5%9C%B0%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_46381222/article/details/144050391
- https://avd.aliyun.com/detail?id=AVD-2021-896807
- https://cn-sec.com/archives/3438383.html
- https://www.cnblogs.com/heroius/p/17901398.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16381
- https://ddpoc.com/DVB-2024-8409.html
- https://cn-sec.com/archives/tag/arcgis
---

# ArcGIS 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NtjubGsABBMQEGYJZ1AxBZwOFZW8IKIF4DUAdoQf4oqZ7DcMxrdrcRL1MfZnwcS_o6SutrHe5aJhWDnGIWV4ig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：ArcGIS
- **收录日期**：2024-11-04
- **PoC 状态**：Not yet public

## 描述

ArcGIS是一个集成了众多高级地理信息系统(GIS)应用的软件，它包含了一套带有用户界面组件的Windows桌面应用。可以实现从简单到复杂的地理信息系统(GIS)任务，如制图、地理分析、数据编辑、数据管理、可视化和空间处理等。ArcGIS存在任意文件读取漏洞，攻击者可获取数据库敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/ArcGIS/ArcGIS%E5%9C%B0%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9F%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_46381222/article/details/144050391
- https://avd.aliyun.com/detail?id=AVD-2021-896807
- https://cn-sec.com/archives/3438383.html
- https://www.cnblogs.com/heroius/p/17901398.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-16381
- https://ddpoc.com/DVB-2024-8409.html
- https://cn-sec.com/archives/tag/arcgis
