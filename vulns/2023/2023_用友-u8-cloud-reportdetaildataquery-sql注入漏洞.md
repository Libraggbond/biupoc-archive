---
title: 用友 U8 Cloud ReportDetailDataQuery SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2023-12-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5RtsrHNgobiZ5MoiEuXEon4PHFXcEvMS4tOE3RG42fdKO5V-Rbc7wgmQ5mnlqwAwgshxjSOCFXJ79qMbTzEK-dPuOKpWk0r447r1fvU0
references:
- https://github.com/luck-ying/Library-POC/blob/master/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8C-ReportDetailDataQuery-SQL%E6%B3%A8%E5%85%A5.py
- https://blog.csdn.net/qq_42067124/article/details/135274708
- https://cn-sec.com/archives/2344042.html
- https://cn-sec.com/archives/2380528.html
- https://download.csdn.net/blog/column/12593339/136447443
- https://cn-sec.com/archives/2471000.html
---

# 用友 U8 Cloud ReportDetailDataQuery SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5RtsrHNgobiZ5MoiEuXEon4PHFXcEvMS4tOE3RG42fdKO5V-Rbc7wgmQ5mnlqwAwgshxjSOCFXJ79qMbTzEK-dPuOKpWk0r447r1fvU0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2023-12-27
- **PoC 状态**：Not yet public

## 描述

U8cloud系统ReportDetailDataQuery接口存在SQL注入漏洞,攻击者未经授权可以访问数据库中的数据，从而盗取用户数据，造成用户信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/luck-ying/Library-POC/blob/master/%E7%94%A8%E5%8F%8B/%E7%94%A8%E5%8F%8BU8C-ReportDetailDataQuery-SQL%E6%B3%A8%E5%85%A5.py
- https://blog.csdn.net/qq_42067124/article/details/135274708
- https://cn-sec.com/archives/2344042.html
- https://cn-sec.com/archives/2380528.html
- https://download.csdn.net/blog/column/12593339/136447443
- https://cn-sec.com/archives/2471000.html
