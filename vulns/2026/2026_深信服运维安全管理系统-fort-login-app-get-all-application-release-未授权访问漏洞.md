---
title: 深信服运维安全管理系统 /fort;login/app/get_all_application_release 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: 深信服
product: 深信服运维安全管理系统
published: '2026-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r2NBfFPWgs2OnySL9P5hodAU4dF5qyYTKcBnE4dDYOeKSisJzdMQgHtAVjLOOxOJbAL5yuAzgWc8H-PCQlZeeCJxxaKJYL1VBzhzUOKRyf26N8jb0oRvUw90Uv1G9XOhdCV24i_LrXpa8RDDrWwU35Y3zU40AQMDdeTc9GXi
references:
- https://www.cnblogs.com/AutumnLonging/p/19553439
- https://zhuanlan.zhihu.com/p/16431373845
- https://www.cnblogs.com/AutumnLonging/p/archive/2026/01/30
- https://www.sentinelone.com/vulnerability-database/cve-2026-1325/
---

# 深信服运维安全管理系统 /fort;login/app/get_all_application_release 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r2NBfFPWgs2OnySL9P5hodAU4dF5qyYTKcBnE4dDYOeKSisJzdMQgHtAVjLOOxOJbAL5yuAzgWc8H-PCQlZeeCJxxaKJYL1VBzhzUOKRyf26N8jb0oRvUw90Uv1G9XOhdCV24i_LrXpa8RDDrWwU35Y3zU40AQMDdeTc9GXi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：深信服运维安全管理系统
- **收录日期**：2026-02-06
- **PoC 状态**：Not yet public

## 描述

深信服运维安全管理系统的/fort;login/app/get_all_application_release接口存在敏感信息泄露漏洞。攻击者可通过发送恶意的GET请求，无需授权即可访问该接口，获取包括跳板机IP、管理员账号、密码哈希、远程桌面端口等在内的核心敏感信息，对目标系统的内网安全造成严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/AutumnLonging/p/19553439
- https://zhuanlan.zhihu.com/p/16431373845
- https://www.cnblogs.com/AutumnLonging/p/archive/2026/01/30
- https://www.sentinelone.com/vulnerability-database/cve-2026-1325/
