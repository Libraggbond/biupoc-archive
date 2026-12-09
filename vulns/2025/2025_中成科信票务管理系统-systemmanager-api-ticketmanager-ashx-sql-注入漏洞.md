---
title: 中成科信票务管理系统 /SystemManager/Api/TicketManager.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 中成科信票务管理系统
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/01krdC5wb-gH6RaeTLZFWRZeZEm6AnKrjrZ_oJbTocL-z_bYiOKECfnEkgPOEKpxHniCYox9PROy9TuKhjCe6W_sQLIfuO0xQn5d2UJC_FsH0QGvgrLoS2H-nxl5gImT4mCV1RBCJ4VK1URF
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FTicketManager.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145543385
- https://cn-sec.com/archives/3065345.html
- https://www.ddpoc.com/DVB-2024-7918.html
- https://cn-sec.com/archives/3073460.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSeatMapHandler.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 中成科信票务管理系统 /SystemManager/Api/TicketManager.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/01krdC5wb-gH6RaeTLZFWRZeZEm6AnKrjrZ_oJbTocL-z_bYiOKECfnEkgPOEKpxHniCYox9PROy9TuKhjCe6W_sQLIfuO0xQn5d2UJC_FsH0QGvgrLoS2H-nxl5gImT4mCV1RBCJ4VK1URF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：中成科信票务管理系统
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

中成科信票务管理系统存在SQL注入漏洞。攻击者可以通过向/SystemManager/Api/TicketManager.ashx接口发送特制的SQL语句，利用该漏洞执行任意SQL查询，可能导致数据库信息泄露、数据篡改等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FTicketManager.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145543385
- https://cn-sec.com/archives/3065345.html
- https://www.ddpoc.com/DVB-2024-7918.html
- https://cn-sec.com/archives/3073460.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSeatMapHandler.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
