---
title: JieLink+ 智能终端操作平台 /project/IPPool/DeleteIpPool SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: ''
product: JieLink+智能终端操作平台
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4Ln7MtkNOx-qSEHg7aIUjs0JLnyhzkag-xgdGn3OYFiavsISv-QT7W6omf2onyyI2bOJ5ecriWMH9uQS4VCov0L4cJgkbPiNza5T1T7CQUpm9bC2RlplDrH12Sb9Uf_k4gflL-Q5LcA
references:
- https://www.secevery.com/toBugInfo?id=1913125198498676738
- https://cn-sec.com/archives/4223838.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JieLink/JieLink+%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/jielink
- https://www.ddpoc.com/DVB-2022-3571.html
- https://starmap.dbappsecurity.com.cn/info/6410
---

# JieLink+ 智能终端操作平台 /project/IPPool/DeleteIpPool SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Ln7MtkNOx-qSEHg7aIUjs0JLnyhzkag-xgdGn3OYFiavsISv-QT7W6omf2onyyI2bOJ5ecriWMH9uQS4VCov0L4cJgkbPiNza5T1T7CQUpm9bC2RlplDrH12Sb9Uf_k4gflL-Q5LcA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：JieLink+智能终端操作平台
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

JieLink+智能终端操作平台的IP地址池管理模块存在SQL注入漏洞，具体路径为/project/IPPool/DeleteIpPool。该漏洞由于未对用户输入的参数进行充分过滤和转义，攻击者可通过构造恶意请求参数，将恶意SQL语句注入到数据库查询中，从而绕过正常逻辑执行非法数据库操作。此漏洞允许攻击者在未授权情况下直接操作数据库，可能导致数据泄露、篡改或删除。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1913125198498676738
- https://cn-sec.com/archives/4223838.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JieLink/JieLink+%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/jielink
- https://www.ddpoc.com/DVB-2022-3571.html
- https://starmap.dbappsecurity.com.cn/info/6410
