---
title: 中成科信票务管理平台 ReturnTicketPlance.ashx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 中成科信票务管理平台
published: '2024-12-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1_L4MHIzMHCn7cSHGMHPBzVf3DVj7icfbP16gUPws90MiLoSZDkL4j4dNikizrtuT1Igae0mfrDMhJxlEUtwYsIZEIrPZz1G_QiMSIVjdI04h-lD092LgCiEzcmas-wDYA
references:
- https://www.ddpoc.com/DVB-2024-8542.html
- https://blog.csdn.net/qq_44905116/article/details/142091934
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FTicketManager.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7097.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSeatMapHandler.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145543385
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/2739173.html
- https://www.ddpoc.com/DVB-2024-7918.html
---

# 中成科信票务管理平台 ReturnTicketPlance.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1_L4MHIzMHCn7cSHGMHPBzVf3DVj7icfbP16gUPws90MiLoSZDkL4j4dNikizrtuT1Igae0mfrDMhJxlEUtwYsIZEIrPZz1G_QiMSIVjdI04h-lD092LgCiEzcmas-wDYA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：中成科信票务管理平台
- **收录日期**：2024-12-03
- **PoC 状态**：Not yet public

## 描述

中成科信是一家为中国智慧旅游产业提供“智慧旅游信息化建设和全域旅游运营服务”的综合性、一体化的高科技服务企业。中成科信票务管理平台ReturnTicketPlance.ashx 存在SQL注入漏洞，攻击者可利用该漏洞获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-8542.html
- https://blog.csdn.net/qq_44905116/article/details/142091934
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FTicketManager.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-7097.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%AD%E6%88%90%E7%A7%91%E4%BF%A1%E7%A5%A8%E5%8A%A1%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FSeatMapHandler.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/m0_62828084/article/details/145543385
- https://github.com/Nriver/wy876-POC
- https://cn-sec.com/archives/2739173.html
- https://www.ddpoc.com/DVB-2024-7918.html
