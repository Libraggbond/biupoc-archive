---
title: JEEWMS graphReportController.do 存在SQL注入
cve: ''
severity: 中危
type: SQL注入
vendor: jeewms
product: JeeWMS
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dCiKij9FBFmymPqfemUKkda4GFg4bfZ-_Qgu37Jnuwedwv7yIHGv7P_AiUqpjYXUGXQULdkXzyDS-TW3j2lSt_uKdUzkwbA1
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FgraphReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-0392
- https://ddpoc.com/DVB-2025-8818.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-0392
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFK93
- https://cn-sec.com/archives/3789945.html
- https://vuldb.com/vuln/291126
- https://axsec.blog.csdn.net/article/details/145478571
---

# JEEWMS graphReportController.do 存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dCiKij9FBFmymPqfemUKkda4GFg4bfZ-_Qgu37Jnuwedwv7yIHGv7P_AiUqpjYXUGXQULdkXzyDS-TW3j2lSt_uKdUzkwbA1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：JeeWMS
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

JeeWMS是一款免费开源的仓库管理系统，支持3PL和厂内物流，涵盖订单管理，仓储管理，计费管理，现场作业，RFID，AGV等功能。厦门市灵鹿谷科技有限公司JEEWMSgraphReportController.do存在SQL注入漏洞，导致攻击者可以获取系统主机权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FgraphReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-0392
- https://ddpoc.com/DVB-2025-8818.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-0392
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFK93
- https://cn-sec.com/archives/3789945.html
- https://vuldb.com/vuln/291126
- https://axsec.blog.csdn.net/article/details/145478571
