---
title: 华天动力-OA8000 MyHttpServlet 文件 reportFile 参数文件上传漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 华天动力
product: 华天动力OA8000
published: '2023-07-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wOEW_dU6hJ_dmsUKyPSt9th_pPjGp26H9P24YLkeFHHVa0H4UPfmE9GvS6eMMaawIvCQX8CFbFBihVbtG7wMmPjo7KV3tcwh9YONFac-3zd4ur7imUnZV7wrhcXjZIfqalJR
references:
- https://gobysec.net/updates#Huatian-OA8000
---

# 华天动力-OA8000 MyHttpServlet 文件 reportFile 参数文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wOEW_dU6hJ_dmsUKyPSt9th_pPjGp26H9P24YLkeFHHVa0H4UPfmE9GvS6eMMaawIvCQX8CFbFBihVbtG7wMmPjo7KV3tcwh9YONFac-3zd4ur7imUnZV7wrhcXjZIfqalJR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：华天动力OA8000
- **收录日期**：2023-07-06
- **PoC 状态**：Not yet public

## 描述

华天动力OA是一款将先进的管理思想、 管理模式和软件技术、网络技术相结合，为用户提供了低成本、 高效能的协同办公和管理平台。华天动力OA MyHttpServlet 存在任意文件上传漏洞，攻击者可上传恶意的raq文件并执行raq文件中的任意sql语句，获取用户账号密码等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Huatian-OA8000
