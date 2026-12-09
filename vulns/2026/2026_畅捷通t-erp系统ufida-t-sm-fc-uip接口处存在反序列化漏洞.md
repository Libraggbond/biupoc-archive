---
title: 畅捷通T+ERP系统Ufida.T.SM.FC.UIP接口处存在反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: 用友
product: ''
published: '2026-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/x2pnEZ_m1q96iL7Bawcu6XgNrdJWi0mPJZ_RxDIX3SnyfTQcdRb6F59p_1Gfb-dWYph1HYVudxl0CknG-GuNi5oSunsQf0ByHx7tv8pVUZz0wJatO9dQUDqLrZonI-ARWA
references:
- https://www.ddpoc.com/DVB-2026-11578.html
---

# 畅捷通T+ERP系统Ufida.T.SM.FC.UIP接口处存在反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x2pnEZ_m1q96iL7Bawcu6XgNrdJWi0mPJZ_RxDIX3SnyfTQcdRb6F59p_1Gfb-dWYph1HYVudxl0CknG-GuNi5oSunsQf0ByHx7tv8pVUZz0wJatO9dQUDqLrZonI-ARWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **收录日期**：2026-08-11
- **PoC 状态**：Not yet public

## 描述

部分 Web 接口在处理客户端请求时，对请求体中的 JSON 数据执行反序列化操作，且存在以下缺陷： 1. 全局会话校验缺陷：Global.asax中的会话校验逻辑未覆盖 /tplus/ajaxpro/*.ashx 接口，导致大量业务接口可被未认证访问； 2.反序列化类型不受限：反序列化过程中，请求体中的类型标识字段（__type）被用于实例化任意 .NET类型，系统未对可实例化的类型做白名单限制，也未禁用危险类型（如 ObjectDataProvider、Process、ProcessStartInfo）； 3.属性 getter 触发链：当目标方法签名含 object 类型参数时，反序列化阶段会访问反序列化对象的属性 getter，ObjectDataProvider的 Data 属性 getter 会调用其所配置的方法（Process.Start），从而执行攻击者指定的任意系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11578.html
