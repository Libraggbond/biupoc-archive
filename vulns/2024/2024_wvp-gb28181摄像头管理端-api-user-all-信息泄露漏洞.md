---
title: WVP-GB28181摄像头管理端 /api/user/all 信息泄露漏洞
cve: ''
severity: 低危
type: 信息泄露
vendor: ''
product: WVP-GB28181摄像头管理端
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WiogrwEx2aZUo0aS_L-mlh5nKMTs4BTMta4kFLUhkkOlXv4h_cmStez1cJRhxMkUUGkXtjq8-ZqbE6jTEvxI2j2JDZSlLdkiGUS_fW9ca8Ar7gE0aMReDVs
references:
- https://gobysec.net/updates#WVP-GB28181
---

# WVP-GB28181摄像头管理端 /api/user/all 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WiogrwEx2aZUo0aS_L-mlh5nKMTs4BTMta4kFLUhkkOlXv4h_cmStez1cJRhxMkUUGkXtjq8-ZqbE6jTEvxI2j2JDZSlLdkiGUS_fW9ca8Ar7gE0aMReDVs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄露
- **影响产品**：WVP-GB28181摄像头管理端
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

WEB VIDEO PLATFORM是一个基于GB28181-2016标准实现的开箱即用的网络视频平台，负责实现核心信令与设备管理后台部分，支持NAT穿透，支持海康、大华、宇视等品牌的IPC、NVR接入。支持国标级联，支持将不带国标功能的摄像机/直播流/直播推流转发到其他国标平台。其接口/api/user/all存在敏感信息泄露，攻击者可获取到管理员账号/md5密码，从而控制系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#WVP-GB28181
