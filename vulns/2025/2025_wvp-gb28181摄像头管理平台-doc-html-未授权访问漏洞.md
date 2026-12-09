---
title: WVP-GB28181摄像头管理平台 /doc.html 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问,信息泄露
vendor: ''
product: 摄像头管理平台
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g2O9Cm3GaZbl-tUpM9SwQbX966nkqpCUGhtpkBdS7keeDpA8DOETcU6VjagXs2T_oiUjx8pI-NKROzQRlQvMdwLfNAS6aWiH-iiWre1hSD9z10a9kvUQVnXyvg
references:
- https://blog.csdn.net/qq_37113223/article/details/139609279
- https://www.ddpoc.com/DVB-2024-7080.html
- https://cn-sec.com/archives/3320579.html
- https://www.cnblogs.com/spmonkey/p/17517986.html
- https://cn-sec.com/archives/2746171.html
- https://ddpoc.com/DVB-2024-7627.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WVP%E8%A7%86%E9%A2%91%E5%B9%B3%E5%8F%B0/WVP%E8%A7%86%E9%A2%91%E5%B9%B3%E5%8F%B0(%E5%9B%BD%E6%A0%8728181)%E6%9C%AA%E6%8E%88%E6%9D%83SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2987536.html
- https://blog.51cto.com/u_15252276/5786605
- https://www.cnblogs.com/hhddd-1024/p/17283848.html
---

# WVP-GB28181摄像头管理平台 /doc.html 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g2O9Cm3GaZbl-tUpM9SwQbX966nkqpCUGhtpkBdS7keeDpA8DOETcU6VjagXs2T_oiUjx8pI-NKROzQRlQvMdwLfNAS6aWiH-iiWre1hSD9z10a9kvUQVnXyvg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问,信息泄露
- **影响产品**：摄像头管理平台
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

GB28181是中国国家标准中关于IP视频监控设备的标准之一。它规定了视频监控设备之间的通信协议和数据格式，以便实现设备之间的互联互通。GB28181摄像头管理平台则是用于管理和监控这些符合GB28181标准的摄像头设备的软件平台，GB28181摄像头管理平台在安防领域具有广泛的应用，可以用于监控各种场所，如公共交通、城市道路、企业园区等，提高了监控系统的整体效率和管理水平。GB28181摄像头管理平台WVP视频平台存在接口文档未授权漏洞,恶意攻击者可以通过此漏洞获取到接口数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_37113223/article/details/139609279
- https://www.ddpoc.com/DVB-2024-7080.html
- https://cn-sec.com/archives/3320579.html
- https://www.cnblogs.com/spmonkey/p/17517986.html
- https://cn-sec.com/archives/2746171.html
- https://ddpoc.com/DVB-2024-7627.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/WVP%E8%A7%86%E9%A2%91%E5%B9%B3%E5%8F%B0/WVP%E8%A7%86%E9%A2%91%E5%B9%B3%E5%8F%B0(%E5%9B%BD%E6%A0%8728181)%E6%9C%AA%E6%8E%88%E6%9D%83SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2987536.html
- https://blog.51cto.com/u_15252276/5786605
- https://www.cnblogs.com/hhddd-1024/p/17283848.html
