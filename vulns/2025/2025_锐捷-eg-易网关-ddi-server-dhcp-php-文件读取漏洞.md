---
title: 锐捷 EG 易网关 /ddi/server/dhcp.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 锐捷
product: 锐捷EG易网关
published: '2025-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AqHx6c_hYyre_WI2hg97qPrTvMZIIZ42CRlu8PjXAP23CAr4hebWOWq8WvvnmPMsHoGtuQDQV9YfVaIVMIC6wBd3ZI43rvvOLF0eOlmwlo3gtWxqVew
references:
- https://mrxn.net/jswz/ruijieweb-dhcp-fileread.html
- https://www.wlaqsys.com/archives/11562
- https://www.gm7.org/archives/12846
- https://www.h3c.com/cn/d_202505/2491368_30003_0.htm
- https://mrxn.net/jswz/ruijieweb-dns-fileread.html
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20EG%E6%98%93%E7%BD%91%E5%85%B3%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-17383
---

# 锐捷 EG 易网关 /ddi/server/dhcp.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AqHx6c_hYyre_WI2hg97qPrTvMZIIZ42CRlu8PjXAP23CAr4hebWOWq8WvvnmPMsHoGtuQDQV9YfVaIVMIC6wBd3ZI43rvvOLF0eOlmwlo3gtWxqVew) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：锐捷EG易网关
- **收录日期**：2025-05-16
- **PoC 状态**：Not yet public

## 描述

锐捷EG易网关是一款综合网关，由锐捷网络完全自主研发。它集成了先进的软硬件体系架构，配备了DPI深入分析引擎、行为分析/管理引擎，可以在保证网络出口高效转发的条件下，提供专业的流控功能、出色的URL过滤以及本地化的日志存储/审计服务。攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-dhcp-fileread.html
- https://www.wlaqsys.com/archives/11562
- https://www.gm7.org/archives/12846
- https://www.h3c.com/cn/d_202505/2491368_30003_0.htm
- https://mrxn.net/jswz/ruijieweb-dns-fileread.html
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20EG%E6%98%93%E7%BD%91%E5%85%B3%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-17383
