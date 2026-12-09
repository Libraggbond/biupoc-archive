---
title: 宇视科技视频监控 main-cgi 文件信息泄露漏洞
cve: ''
severity: 高危
type: 命令执行,信息泄露
vendor: ''
product: 宇视科技视频监控
published: '2023-09-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/s26ZZw76Z0k14h3yqXi7UnGR6MaGosrKu7eY2H9Z79w2WL5Hz9U4Bo99vF57M0w54aEDjrBTTZBfbMkRwYntTnadd6RvIC9EAEi0ADHlZZRwunjjtQ
references:
- https://gobysec.net/updates#Uniview
---

# 宇视科技视频监控 main-cgi 文件信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s26ZZw76Z0k14h3yqXi7UnGR6MaGosrKu7eY2H9Z79w2WL5Hz9U4Bo99vF57M0w54aEDjrBTTZBfbMkRwYntTnadd6RvIC9EAEi0ADHlZZRwunjjtQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行,信息泄露
- **影响产品**：宇视科技视频监控
- **收录日期**：2023-09-15
- **PoC 状态**：Not yet public

## 描述

宇视（Uniview）高清网络摄像机是一种高性能的网络摄像机，它可以通过网络进行视频传输和监控。该摄像机采用先进的视频技术，具有高清晰度、低照度、宽动态等特点，能够提供高质量的视频图像。宇视（Uniview）高清网络摄像机存在信息泄露漏洞，攻击者可以通过解密泄露信息获取管理员账号密码，登陆后台控制整个系统，最终导致系统处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Uniview
