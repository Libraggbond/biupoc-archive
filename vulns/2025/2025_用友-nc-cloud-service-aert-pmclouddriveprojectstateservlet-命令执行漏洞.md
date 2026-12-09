---
title: 用友 NC Cloud /service/~aert/PMCloudDriveProjectStateServlet 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行,AI
vendor: 用友
product: 用友NC Cloud
published: '2025-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Aoodzsel2Yw1LY9V0_EukXICR_6nPnhoNhMwCJ5sPCcHlPOOxesARTCPuPFqq26bR7JfK4TlF76SOGY5qY4UXr9F9SZsKXfm2-oVixEe2Nu9EBHoe87saPyKyr6XmJdLrh0hiLl-eQ
references:
- https://www.cnblogs.com/spmonkey/p/18013576
- https://www.ddpoc.com/DVB-2024-6388.html
- https://stack.chaitin.com/poc/detail/4609
- https://cn-sec.com/archives/2488843.html
- https://blog.csdn.net/qq_34780861/article/details/137417817
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
---

# 用友 NC Cloud /service/~aert/PMCloudDriveProjectStateServlet 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Aoodzsel2Yw1LY9V0_EukXICR_6nPnhoNhMwCJ5sPCcHlPOOxesARTCPuPFqq26bR7JfK4TlF76SOGY5qY4UXr9F9SZsKXfm2-oVixEe2Nu9EBHoe87saPyKyr6XmJdLrh0hiLl-eQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行,AI
- **影响产品**：用友NC Cloud
- **收录日期**：2025-05-23
- **PoC 状态**：Not yet public

## 描述

用友 NC Cloud 是一种商业级的企业资源规划云平台，为企业提供全面的管理解决方案。该漏洞存在于 PMCloudDriveProjectStateServlet.class 接口中，攻击者可以通过 JNDI 注入在服务端执行任意命令，获取服务器权限，可能导致服务器被完全控制、敏感数据泄露以及业务中断等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/spmonkey/p/18013576
- https://www.ddpoc.com/DVB-2024-6388.html
- https://stack.chaitin.com/poc/detail/4609
- https://cn-sec.com/archives/2488843.html
- https://blog.csdn.net/qq_34780861/article/details/137417817
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
