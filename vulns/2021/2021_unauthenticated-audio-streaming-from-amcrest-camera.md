---
title: Unauthenticated Audio Streaming from Amcrest Camera
cve: ''
severity: 低危
type: 信息泄漏
vendor: ''
product: Amcrest
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5JQt2XfyqLTy37fUoc4LK7QyGg4jMwEBFwRT5N9Zo7vANXlzZ8bGYkb8q8hw6tSnsGKWMUPPkVmpRcUHV7b0GbqLqU5v1wybq6SN
references:
- https://www.ddpoc.com/DVB-2021-1976.html
---

# Unauthenticated Audio Streaming from Amcrest Camera

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5JQt2XfyqLTy37fUoc4LK7QyGg4jMwEBFwRT5N9Zo7vANXlzZ8bGYkb8q8hw6tSnsGKWMUPPkVmpRcUHV7b0GbqLqU5v1wybq6SN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄漏
- **影响产品**：Amcrest
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Amcrest IP2M-841B 摄像机 【涉及版本】2.520.AC00.18.R版本 【漏洞描述】该摄像机存在授权问题漏洞，该漏洞在访问HTTP端点/视频通话时，程序没有要求进行身份验证。远程攻击者可利用该漏洞连接到该端点并监听摄像头所录制的音频。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1976.html
