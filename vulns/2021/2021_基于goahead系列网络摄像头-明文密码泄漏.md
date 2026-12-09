---
title: 基于GoAhead系列网络摄像头-明文密码泄漏
cve: ''
severity: 高危
type: 信息泄漏
vendor: ''
product: Go Ahead
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oW-qtZ7853LoAJc7AskQ2IcYCiVGR7Io-CfWSQC65nHdVLKb2_H9gtBZ3qvMNfRQZnGsr23phfc6oxuLBHTqQx0uktW8PnBxmGmTADEA5C0
references:
- https://www.ddpoc.com/DVB-2021-257.html
---

# 基于GoAhead系列网络摄像头-明文密码泄漏

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oW-qtZ7853LoAJc7AskQ2IcYCiVGR7Io-CfWSQC65nHdVLKb2_H9gtBZ3qvMNfRQZnGsr23phfc6oxuLBHTqQx0uktW8PnBxmGmTADEA5C0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：Go Ahead
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】GoAhead 【漏洞描述】GoAhead是最受欢迎的嵌入式Web服务器，它被部署在数亿台设备中，是各种嵌入式设备与应用的理想选择。基于GoAhead系列网络摄像头明文密码泄漏，攻击者只需通过简单的http请求即可查看设备所有用户名和密码，获取后台权限，查看监控内容，控制整个设备。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-257.html
