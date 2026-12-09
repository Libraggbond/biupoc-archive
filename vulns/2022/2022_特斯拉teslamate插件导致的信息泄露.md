---
title: 特斯拉TeslaMate插件导致的信息泄露
cve: ''
severity: 中危
type: 信息泄漏
vendor: teslamate_project
product: TeslaMate
published: '2022-02-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uzSs_VsblmqVUw_3T1sOBCJZ9VO-YBRiOZHOuswvfezwvWg1A2EkF0zKlJye_BNyXai8hmWG_tFgh1BS7I7LD6E9x9yt7V_6
references:
- https://www.ddpoc.com/DVB-2022-3311.html
---

# 特斯拉TeslaMate插件导致的信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uzSs_VsblmqVUw_3T1sOBCJZ9VO-YBRiOZHOuswvfezwvWg1A2EkF0zKlJye_BNyXai8hmWG_tFgh1BS7I7LD6E9x9yt7V_6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：TeslaMate
- **收录日期**：2022-02-11
- **PoC 状态**：Not yet public

## 描述

TeslaMate是一款开源特斯拉车联网插件，拥有行程历史详情,行程记录等功能。1.25.1版本之前存在信息泄露，未授权的攻击者可查看4000端口获取当前车辆停放位置以及车辆状态。或查看3000端口由Grafana组件渲染的数据。进一步可获取特斯拉的token利用API远程操作车辆

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3311.html
