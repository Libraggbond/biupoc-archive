---
title: JEEWMS cgReportController.do 存在SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: jeewms
product: JeeWMS
published: '2025-02-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HBpS02b49dElEWvuRIEnfAPamq8soyEMUVpRXWF6Fw6jEN6v6qyllx81VYNOm0gXE2B3eKMxBL7OYbD-x1n6kiFFn-5W
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK
- https://avd.aliyun.com/detail?id=AVD-2024-11251
- https://ddpoc.com/DVB-2025-8800.html
- https://cve.imfht.com/detail/CVE-2024-11251
- https://vuldb.com/?id.284687
- https://blog.csdn.net/qq_41904294/article/details/145477926
- https://blog.csdn.net/jd_cx/article/details/148209331
---

# JEEWMS cgReportController.do 存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HBpS02b49dElEWvuRIEnfAPamq8soyEMUVpRXWF6Fw6jEN6v6qyllx81VYNOm0gXE2B3eKMxBL7OYbD-x1n6kiFFn-5W) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：JeeWMS
- **收录日期**：2025-02-18
- **PoC 状态**：Not yet public

## 描述

JeeWMS是一款免费开源的仓库管理系统，支持3PL和厂内物流，涵盖订单管理，仓储管理，计费管理，现场作业，RFID，AGV等功能。本文介绍了系统的简介，功能，安装，截图和链接，适合仓储企业和开发者参考。厦门市灵鹿谷科技有限公司JEEWMScgReportController.do 存在SQL注入漏洞，导致攻击者可以获取系统主机权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK
- https://avd.aliyun.com/detail?id=AVD-2024-11251
- https://ddpoc.com/DVB-2025-8800.html
- https://cve.imfht.com/detail/CVE-2024-11251
- https://vuldb.com/?id.284687
- https://blog.csdn.net/qq_41904294/article/details/145477926
- https://blog.csdn.net/jd_cx/article/details/148209331
