---
title: EnGenius /usbinteract.cgi 路径存在远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: EnGenius
published: '2025-02-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5ckesVJ2NNGZSfhQjyYMdZVivIpYvBg4bHzCgNC0BS3Ck4ENUPZwQxBpcz1XnL54KhwHhMQcYt6dHuV6ekmb9ifnJN0Fxgcnp3ZTDmsnD_C-FQk
references:
- https://cn-sec.com/archives/3997314.html
- https://cn-sec.com/archives/3994398.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-34035
- https://github.com/advisories/GHSA-xv32-fpqh-v67r
- https://www.exploit-db.com/exploits/42114
- https://blog.csdn.net/m0_50125527/article/details/150600373
- https://vulncheck.com/advisories/engenius-enshare-iot-gigabit-cloud-service
- https://ismalicious.com/cve/CVE-2025-34035
---

# EnGenius /usbinteract.cgi 路径存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5ckesVJ2NNGZSfhQjyYMdZVivIpYvBg4bHzCgNC0BS3Ck4ENUPZwQxBpcz1XnL54KhwHhMQcYt6dHuV6ekmb9ifnJN0Fxgcnp3ZTDmsnD_C-FQk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：EnGenius
- **收录日期**：2025-02-25
- **PoC 状态**：Not yet public

## 描述

EnGenius是一块内含多个模块的智能路由器，可以将iOS设备或者Android设备上的视频，音乐和其他文件传输到路由器连接的USB硬盘驱动器，可以扩展摄像头等安防设备。该漏洞主要是EnShare的usbinteract.cgi文件path参数过滤不严，造成了EnShare受到未经身份验证的命令注入漏洞的攻击。攻击者可以通过usbinteract.cgi脚本解析的'路径'GET/ POST参数作为root用户注入和执行任意代码

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3997314.html
- https://cn-sec.com/archives/3994398.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-34035
- https://github.com/advisories/GHSA-xv32-fpqh-v67r
- https://www.exploit-db.com/exploits/42114
- https://blog.csdn.net/m0_50125527/article/details/150600373
- https://vulncheck.com/advisories/engenius-enshare-iot-gigabit-cloud-service
- https://ismalicious.com/cve/CVE-2025-34035
