---
title: 海康威视综合安防管理平台 /image 文件上传漏洞
cve: ''
severity: 严重
type: HW-2024,文件上传
vendor: 海康威视
product: 海康威视
published: '2024-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OvtnCq-ZS1fRuahYJO-9rWab270H5rvkLkZuzvv2r2ALxGGA48eplSAXXjleHLnplo8RBfyQmnjTWpA-sS3HpN4B49GO_qlQdEDDSh13Eh-jBJ32zq7pFfM
references: []
---

# 海康威视综合安防管理平台 /image 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OvtnCq-ZS1fRuahYJO-9rWab270H5rvkLkZuzvv2r2ALxGGA48eplSAXXjleHLnplo8RBfyQmnjTWpA-sS3HpN4B49GO_qlQdEDDSh13Eh-jBJ32zq7pFfM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：HW-2024,文件上传
- **影响产品**：海康威视
- **收录日期**：2024-08-05
- **PoC 状态**：Not yet public

## 描述

HIKVISION iSecure Center综合安防管理平台是一套“集成化”、“智能化”的平台，通过接入视频监控、一卡通、停车场、报警检测等系统的设备，获取边缘节点数据，实现安防信息化集成与联动，以电子地图为载体，融合各系统能力实现丰富的智能应用。海康威视isecure center 综合安防管理平台 运行管理中心由于代码缺陷未对文件进行合法有效的效验，导致攻击者可以利用此漏洞上传任意文件，包括但不限于webshell，获取主机交互式shell。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
