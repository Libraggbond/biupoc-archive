---
title: 秒优科技-供应链管理系统 /zh/login/doAction SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,AI
vendor: ''
product: 秒优科技
published: '2025-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AUxw4mx4j1uAUq-26_MyUOPGNdwCBQSeg0RRwIbzi-ZZUnRukuUui4IVpgcnMQkD-mxz9sroHDEfYRcbz0zc8uHiwY8uPKU5ROKmAGDLycmvVPBGNFFZ051Msu0YNXXP8Q
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80-%E4%BE%9B%E5%BA%94%E9%93%BE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdoAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3560026.html
- https://cn-sec.com/archives/3520099.html
- https://www.ddpoc.com/DVB-2024-8612.html
- https://github.com/Nriver/wy876-POC
- https://blog.csdn.net/qq_41904294/category_12845133.html
---

# 秒优科技-供应链管理系统 /zh/login/doAction SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AUxw4mx4j1uAUq-26_MyUOPGNdwCBQSeg0RRwIbzi-ZZUnRukuUui4IVpgcnMQkD-mxz9sroHDEfYRcbz0zc8uHiwY8uPKU5ROKmAGDLycmvVPBGNFFZ051Msu0YNXXP8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,AI
- **影响产品**：秒优科技
- **收录日期**：2025-05-23
- **PoC 状态**：Not yet public

## 描述

秒优科技提供的供应链管理系统，即秒优SCM服装供应链管理系统，是一款专为服装电商企业设计的全方位解决方案。是集款式研发、订单管理、物料管理、生产管理、工艺管理、收发货管理、账单管理、报表管理于一体的服装电商供应链管理解决方案。它涵盖了从企划到开发打样、商品、物料等各个环节，实现了从原材料到成片交付的全流程数字化管理，助力服装电商企业实现小单品质快反。由于秒优科技供应链管理系统 login/doAction 接口未对用户传入的参数进行合理的校验和过滤，导致传入的参数直接携带到数据库执行，导致SQL注入漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80/%E7%A7%92%E4%BC%98%E7%A7%91%E6%8A%80-%E4%BE%9B%E5%BA%94%E9%93%BE%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdoAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3560026.html
- https://cn-sec.com/archives/3520099.html
- https://www.ddpoc.com/DVB-2024-8612.html
- https://github.com/Nriver/wy876-POC
- https://blog.csdn.net/qq_41904294/category_12845133.html
