---
title: AVTECH 监控产品-信息泄漏
cve: ''
severity: 高危
type: 信息泄漏
vendor: ''
product: AVTECH
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jHSllXboWye7NPf2-CaKUXhfKpNx2jRIHTKsejCRRoxzP_ufArRrk8EK8wVbUTQl36MxvA6HUNqGEOw
references:
- https://www.ddpoc.com/DVB-2021-35.html
---

# AVTECH 监控产品-信息泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jHSllXboWye7NPf2-CaKUXhfKpNx2jRIHTKsejCRRoxzP_ufArRrk8EK8wVbUTQl36MxvA6HUNqGEOw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：AVTECH
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】AVTECH 视频监控产品 【漏洞描述】 AVTECH视频监控产品的/cgi-bin/nobody目录下的CGI脚本文件运行权限设置不合理，导致可以在未认证的情况下直接运行，导致可以直接获取路由器的所有配置信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-35.html
