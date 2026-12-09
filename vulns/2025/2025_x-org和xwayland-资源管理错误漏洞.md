---
title: X.Org和Xwayland 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: X.Org,Xwayland
published: '2025-02-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KhuGlMdovkLXQhwqS5PoJOkzRHaSbta-LeH_9Fxfz0gGTQ-grecDY8OAtCqM5gctppTfsQxN5aaKKHm7C7Hd9dfARro
references:
- https://lists.x.org/archives/xorg-announce/2025-October/003635.html
- https://lists.x.org/archives/xorg-announce/2025-June/003608.html
- https://lists.x.org/archives/xorg-announce/2026-April/003677.html
- https://finance.biggo.com.tw/news/202511040138_X11-Wayland-Security-Debate
- https://www.gamingonlinux.com/2026/04/x-org-x-server-and-xwayland-security-advisory-released-for-multiple-issues/
- https://9to5linux.com/xorg-server-21-1-22-and-xwayland-24-1-10-released-with-multiple-security-fixes
- https://app.opencve.io/cve/?vendor=x.org&product=xwayland
- https://linuxsecurity.com/news/security-vulnerabilities/critical-flaws-x-org-xwayland
---

# X.Org和Xwayland 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KhuGlMdovkLXQhwqS5PoJOkzRHaSbta-LeH_9Fxfz0gGTQ-grecDY8OAtCqM5gctppTfsQxN5aaKKHm7C7Hd9dfARro) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：X.Org,Xwayland
- **收录日期**：2025-02-28
- **PoC 状态**：Not yet public

## 描述

X.Org是X.Org基金会的一个开放源代码的自由软件。Xwayland是Xwayland开源的一个通信协议，规定了显示服务器与其客户机之间的通信方式。 X.Org和Xwayland存在资源管理错误漏洞，该漏洞源于更改警报时逐个评估更改掩码值，可能导致释放后重用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://lists.x.org/archives/xorg-announce/2025-October/003635.html
- https://lists.x.org/archives/xorg-announce/2025-June/003608.html
- https://lists.x.org/archives/xorg-announce/2026-April/003677.html
- https://finance.biggo.com.tw/news/202511040138_X11-Wayland-Security-Debate
- https://www.gamingonlinux.com/2026/04/x-org-x-server-and-xwayland-security-advisory-released-for-multiple-issues/
- https://9to5linux.com/xorg-server-21-1-22-and-xwayland-24-1-10-released-with-multiple-security-fixes
- https://app.opencve.io/cve/?vendor=x.org&product=xwayland
- https://linuxsecurity.com/news/security-vulnerabilities/critical-flaws-x-org-xwayland
