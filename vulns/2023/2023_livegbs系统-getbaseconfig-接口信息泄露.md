---
title: LiveGBS系统 getbaseconfig 接口信息泄露
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: LiveGBS
published: '2023-04-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2jF6K3jrk0ItxNfxupFJVZKKPtszDKdQw7YJF0Estiv1KuU4Rn_oB2J_OEx33Z5FHLwm1Caa43hk28q_F3fPq248McpsbydC2g
references:
- https://www.ddpoc.com/DVB-2023-4037.html
---

# LiveGBS系统 getbaseconfig 接口信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2jF6K3jrk0ItxNfxupFJVZKKPtszDKdQw7YJF0Estiv1KuU4Rn_oB2J_OEx33Z5FHLwm1Caa43hk28q_F3fPq248McpsbydC2g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：LiveGBS
- **收录日期**：2023-04-21
- **PoC 状态**：Not yet public

## 描述

LiveGBS就是一个安防行业通过GB28181协议接入各个厂家安防摄像头、硬盘录像机、视频平台等设备,转成互联网直播,同时输出HLS、RTMP、HTTP-FLV、RTSP四种直播流,适合各种终端直接播放。该系统存在敏感信息泄漏，攻击者可利用此获取到密码等隐私信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4037.html
