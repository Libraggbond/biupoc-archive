---
title: LiveGBS /apidoc/ 未授权访问漏洞
cve: ''
severity: 中危
type: 信息泄露,未授权访问
vendor: ''
product: LiveGBS
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QqxqQTUsCo_e5D7kiimsVGTtBcXO8XhGOkGY3dgepGOPREWy7a7rII4LUg8bUXTTUE8Adeqk1q5_eO02aNl2YrI
references:
- https://www.ddpoc.com/poc/DVB-2023-4042.html
- https://cn-sec.com/archives/3861924.html
- https://cn-sec.com/archives/3094016.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2023-78383
- https://github.com/adysec/POC/blob/main/wpoc/LiveGBS/LiveGBS%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E9%87%8D%E7%BD%AE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/livegbs
---

# LiveGBS /apidoc/ 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QqxqQTUsCo_e5D7kiimsVGTtBcXO8XhGOkGY3dgepGOPREWy7a7rII4LUg8bUXTTUE8Adeqk1q5_eO02aNl2YrI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露,未授权访问
- **影响产品**：LiveGBS
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

LiveGBS是一款基于GB28181协议的安防监控软件，专为集中统一管理和观看所有摄像头、硬盘录像机等设备而设计。它支持GB28181注册接入，可向上级联第三方国标平台，提供可视化的WEB页面管理，使用户能够轻松实现设备的远程监控和管理。LiveGBS具备多项强大功能，包括云台控制、设备录像检索与回放、语音对讲、用户管理等。同时，它支持多种协议流输出，实现浏览器无插件直播，让用户能够随时随地通过Web端查看监控画面。通过LiveGBS的apidoc接口可以实现任意用户添加等恶意操作，获取系统相关设备，配置信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/poc/DVB-2023-4042.html
- https://cn-sec.com/archives/3861924.html
- https://cn-sec.com/archives/3094016.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2023-78383
- https://github.com/adysec/POC/blob/main/wpoc/LiveGBS/LiveGBS%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E9%87%8D%E7%BD%AE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/tag/livegbs
