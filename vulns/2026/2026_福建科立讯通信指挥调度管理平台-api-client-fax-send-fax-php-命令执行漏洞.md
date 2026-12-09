---
title: 福建科立讯通信指挥调度管理平台 /api/client/fax/send_fax.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 福建科立讯通信指挥调度管理平台
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CFp2u9tl96xgMT7wySjkscTcFZjBD4jmAYpPAGhsDqMg0K59rTcncjEdj_hAMYBy0AxFMiao9_D1ULerXd-siS0_cLqwoG7_n3jJXzSAG0RlerYXOK0UMa4ZbKIqbYxlEYUZOvod9WKDgs98Xd7GLClUPD2Omr4h
references:
- https://cn-sec.com/archives/3999173.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/m0_74402888/article/details/142290167
---

# 福建科立讯通信指挥调度管理平台 /api/client/fax/send_fax.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CFp2u9tl96xgMT7wySjkscTcFZjBD4jmAYpPAGhsDqMg0K59rTcncjEdj_hAMYBy0AxFMiao9_D1ULerXd-siS0_cLqwoG7_n3jJXzSAG0RlerYXOK0UMa4ZbKIqbYxlEYUZOvod9WKDgs98Xd7GLClUPD2Omr4h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：福建科立讯通信指挥调度管理平台
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

福建科立讯通信指挥调度管理平台是福建科立讯通信技术有限公司推出的一款专业指挥调度系统，广泛应用于公共安全、交通运输、应急救援等领域，提供语音调度、视频监控、GIS定位、消息推送等核心功能。该系统采用PHP+MySQL架构，支持多终端接入和分布式部署，具备高可靠性和高并发处理能力。福建科立讯通信指挥调度管理平台的 /api/client/fax/send_fax.php 接口存在命令执行漏洞，攻击者可通过 fax_name 参数构造恶意请求，利用反引号执行任意系统命令，将结果写入fax目录，通过后续GET请求获取命令执行结果，从而获取服务器权限，造成严重安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3999173.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/m0_74402888/article/details/142290167
