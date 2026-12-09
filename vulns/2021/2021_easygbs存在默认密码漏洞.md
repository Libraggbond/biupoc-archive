---
title: EasyGBS存在默认密码漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: EasyGBS
published: '2021-05-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mLMdvJ45V_O3er-XG9oWHgBWThJKfq8p_HpcFeWsVwcQxKLZjZhJFfZavEt6azptUDhTWom_Vfkqjw
references:
- https://www.ddpoc.com/DVB-2021-2488.html
---

# EasyGBS存在默认密码漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mLMdvJ45V_O3er-XG9oWHgBWThJKfq8p_HpcFeWsVwcQxKLZjZhJFfZavEt6azptUDhTWom_Vfkqjw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：EasyGBS
- **收录日期**：2021-05-27
- **PoC 状态**：Not yet public

## 描述

EasyGBS流媒体服务器提供流转发服务,负责将GB28181设备/平台推送的PS流转成ES流,然后提供RTSP、RTMP、FLV、HLS多种格式进行分发,实现web浏览器、手机浏览器、微信、PC客户端等各种终端无插件播放。该系统旧版本默认账号为admin/admin,新版本默认账号为easygbs/easygbs,攻击者可以通过弱口令登录到系统后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2488.html
