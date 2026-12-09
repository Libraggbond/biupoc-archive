---
title: 弥特全流程追溯系统 /api/org/enterpriseaccountnoauth/geticp SQL 注入漏洞
cve: ''
severity: 严重
type: HW-2023,SQL注入,HW-2025
vendor: ''
product: 弥特全流程追溯系统
published: '2025-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Epi3veCc79M1iGxHvXSuURNbzRA6EOQcg_2dcxIT97reteyBSROzqjASr9oYfech4DKBmpxC8PBfCxSUMeP36NB79WbNFi2QoIXxHrEOvtlNQfb9I7-qR8sT-hx8vVYIjbFVzrVAsAmM_JOvcS0j
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%BC%A5%E7%89%B9%E7%A7%91%E6%8A%80%E5%85%A8%E6%B5%81%E7%A8%8B%E8%BF%BD%E6%BA%AF%E7%B3%BB%E7%BB%9F/%E5%BC%A5%E7%89%B9%E7%A7%91%E6%8A%80%E5%85%A8%E6%B5%81%E7%A8%8B%E8%BF%BD%E6%BA%AF%E7%B3%BB%E7%BB%9Fgeticp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://ddpoc.com/DVB-2024-7825.html
- https://nosec.org/m/share/5904.html
- http://16hangbo.com/jsrz/956.html
- https://cn-sec.com/archives/4296689.html
---

# 弥特全流程追溯系统 /api/org/enterpriseaccountnoauth/geticp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Epi3veCc79M1iGxHvXSuURNbzRA6EOQcg_2dcxIT97reteyBSROzqjASr9oYfech4DKBmpxC8PBfCxSUMeP36NB79WbNFi2QoIXxHrEOvtlNQfb9I7-qR8sT-hx8vVYIjbFVzrVAsAmM_JOvcS0j) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：HW-2023,SQL注入,HW-2025
- **影响产品**：弥特全流程追溯系统
- **收录日期**：2025-07-24
- **PoC 状态**：Not yet public

## 描述

弥特产品质量追溯系统是结合一物一码技术的产品信息流监控管系统，通过大数据分析提升管理机制。漏洞危害：可通过漏洞获取系统数据库管理权限，读取系统后台密码，获取系统后台数据，因其为产品追溯系统，可通过系统批量修改或添加，虚构产品数据等信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%BC%A5%E7%89%B9%E7%A7%91%E6%8A%80%E5%85%A8%E6%B5%81%E7%A8%8B%E8%BF%BD%E6%BA%AF%E7%B3%BB%E7%BB%9F/%E5%BC%A5%E7%89%B9%E7%A7%91%E6%8A%80%E5%85%A8%E6%B5%81%E7%A8%8B%E8%BF%BD%E6%BA%AF%E7%B3%BB%E7%BB%9Fgeticp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://ddpoc.com/DVB-2024-7825.html
- https://nosec.org/m/share/5904.html
- http://16hangbo.com/jsrz/956.html
- https://cn-sec.com/archives/4296689.html
