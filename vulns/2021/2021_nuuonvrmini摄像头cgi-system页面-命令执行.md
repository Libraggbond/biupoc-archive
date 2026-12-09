---
title: NUUONVRMini摄像头cgi_system页面-命令执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: NUUONVRMini摄像头
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/h2lJaWKwakpwvgP-_5Tx8fBhqwu7XomSi6YlUwTwKYwY5gLWpw5_Z9vmFDvLCl9_a5CGE2NXiSRP_3jIxxdegMms_KvxxMMLpVuQsw
references:
- https://www.ddpoc.com/DVB-2021-435.html
---

# NUUONVRMini摄像头cgi_system页面-命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h2lJaWKwakpwvgP-_5Tx8fBhqwu7XomSi6YlUwTwKYwY5gLWpw5_Z9vmFDvLCl9_a5CGE2NXiSRP_3jIxxdegMms_KvxxMMLpVuQsw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：NUUONVRMini摄像头
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】NUUO NVRMini摄像头【涉及版本】NVRMini设备的3.7和3.8版本【漏洞描述】NUUONVRMini摄像头是视频监控行业的巨头，旗下设备已在全球部署，广泛用于零售，交通，教育等。NVRMini设备的3.7和3.8版本存在缓冲区溢出漏洞，当触发该漏洞后，允许攻击者以不正确的输入访问摄像头的web服务器。然后攻击者可以在会话管理历程中触发堆栈溢出，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-435.html
